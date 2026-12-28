# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "torch"]
# ///
"""AI-03 M18 — graph convolutions lose accuracy with depth, and only sum can count.

Checks: on a synthetic citation-style graph a GCN is best at two to four layers and
near chance at sixteen; on a neighbour-counting task a sum aggregator reaches almost
zero error while mean and max cannot.
"""
import sys

import numpy as np
import torch

torch.set_num_threads(1); torch.manual_seed(0); rng = np.random.default_rng(0)
N, K = 800, 5
y = rng.integers(0, K, N); same = y[:, None] == y[None]
A = np.triu(rng.random((N, N)) < np.where(same, 0.015, 0.0015), 1); A = torch.tensor(A | A.T, dtype=torch.float32)
X = torch.tensor(rng.normal(size=(K, 32))[y] * 0.35 + rng.normal(size=(N, 32)), dtype=torch.float32); Y = torch.tensor(y)
H = A + torch.eye(N); d = H.sum(1) ** -0.5; H = d[:, None] * H * d[None]
train = torch.zeros(N, dtype=bool); train[torch.randperm(N)[:150]] = True
def gcn(depth, seed):
    torch.manual_seed(seed); w = [32] + [32] * (depth - 1) + [K]
    L = torch.nn.ModuleList(torch.nn.Linear(a, b) for a, b in zip(w, w[1:])); opt = torch.optim.Adam(L.parameters(), 0.01, weight_decay=5e-4)
    def out(h):
        for i, l in enumerate(L): h = H @ l(h); h = h.relu() if i < depth - 1 else h
        return h
    for _ in range(150): opt.zero_grad(); torch.nn.functional.cross_entropy(out(X)[train], Y[train]).backward(); opt.step()
    return (out(X).argmax(1) == Y)[~train].float().mean().item()
acc = {depth: np.mean([gcn(depth, s) for s in range(3)]) for depth in (2, 4, 8, 16)}
print("test accuracy by depth:", {k: round(float(v), 2) for k, v in acc.items()}, "chance 0.20")
deg = A.sum(1, keepdim=True); ones = torch.ones(N, 1); err = {}
for name, h in {"sum": A @ ones, "mean": A @ ones / deg.clamp(min=1), "max": (A @ ones > 0).float()}.items():
    m = torch.nn.Sequential(torch.nn.Linear(1, 32), torch.nn.ReLU(), torch.nn.Linear(32, 1)); o = torch.optim.Adam(m.parameters(), 0.02)
    for _ in range(600): o.zero_grad(); l = ((m(h) - deg) ** 2).mean(); l.backward(); o.step()
    err[name] = l.item()
print("counting neighbours, squared error:", {k: round(v, 3) for k, v in err.items()}, f"variance of the target {deg.var().item():.2f}")
ok = max(acc[2], acc[4]) > 0.7 and acc[16] < 0.4 and err["sum"] < 0.2 and min(err["mean"], err["max"]) > 1

print("PASS" if ok else "FAIL")
sys.exit(not ok)
