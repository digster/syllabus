# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "torch"]
# ///
"""MA-01 M17 — the compression phase that depends on the activation and the bins.

Checks: the binned estimate of I(X;T) for the last tanh layer rises and then falls
during training; with ReLU on the same data it does not fall; and for tanh, a
million bins make the fall mostly disappear, where a few thousand do not. Twelve binary inputs, as in the original.
"""
import sys

import numpy as np
import torch

torch.set_num_threads(1); g = np.random.default_rng(0)
X = np.array([[(i >> b) & 1 for b in range(12)] for i in range(4096)], float) * 2 - 1
w = g.normal(size=(12, 3)); f = np.tanh(X @ w).sum(1) + 0.5 * (X[:, 0] * X[:, 1] * X[:, 2]); y = (f > np.median(f)).astype(int)
X, y = torch.tensor(X, dtype=torch.float32), torch.tensor(y); tr = torch.tensor(g.permutation(4096)[:3277])
def information(T, bins, hi, lo):                               # X is uniform and T deterministic, so I(X;T) = H(binned T)
    q = np.clip(np.floor((T - lo) / (hi - lo) * bins), 0, bins - 1); c = np.unique(q, axis=0, return_counts=True)[1] / len(q)
    return -(c * np.log2(c)).sum()
def run(act, seed):
    torch.manual_seed(seed); sizes, L = [12, 10, 7, 5, 4, 3], []
    for a, b in zip(sizes, sizes[1:]): L += [torch.nn.Linear(a, b), act()]
    body, head = torch.nn.Sequential(*L), torch.nn.Linear(3, 2); opt = torch.optim.SGD([*body.parameters(), *head.parameters()], 0.05, momentum=0.9); H = []
    for e in range(400):
        for i in torch.randperm(len(tr)).split(256):
            j = tr[i]; loss = torch.nn.functional.cross_entropy(head(body(X[j])), y[j]); opt.zero_grad(); loss.backward(); opt.step()
        if e % 8 == 0:
            with torch.no_grad(): H.append(body(X).double().numpy())
    hi = max(h.max() for h in H); lo = min(h.min() for h in H)
    return [[information(h, b, hi, lo) for h in H] for b in (30, 3000, 10**6)]
fall = {}
for name, act in (("tanh", torch.nn.Tanh), ("ReLU", torch.nn.ReLU)):
    runs = [run(act, s) for s in range(3)]
    for k, bins in enumerate((30, 3000, 10**6)):
        fall[name, bins] = np.mean([max(r[k]) - r[k][-1] for r in runs]); print(f"{name}, {bins:,} bins: I(X;T) peaks at {np.mean([max(r[k]) for r in runs]):.2f} bits and ends {fall[name, bins]:.2f} below the peak")
ok = fall["tanh", 30] > 1 and fall["tanh", 30] > 2 * fall["ReLU", 30] and fall["tanh", 10**6] < 0.3 * fall["tanh", 30]

print("PASS" if ok else "FAIL")
sys.exit(not ok)
