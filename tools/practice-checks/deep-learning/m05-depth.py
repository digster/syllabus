# /// script
# requires-python = ">=3.10"
# dependencies = ["torch"]
# ///
"""AI-03 M05 — a fifty-layer plain network, repaired twice.

Checks: at initialisation only He scaling keeps activations level through fifty ReLU
layers; the plain network barely trains; residual connections fix it with or without
normalisation; normalisation on its own does not, in this many steps.
"""
import sys

import torch

torch.set_num_threads(2); D, L = 96, 50
def build(residual, normed, init="he", seed=0):
    torch.manual_seed(seed); W = [torch.randn(D, D) * {"small": 0.01, "xavier": D ** -0.5, "he": (2 / D) ** 0.5}[init] for _ in range(L)]
    if residual: W = [w / L ** 0.5 for w in W]
    head = torch.randn(D, 10) * D ** -0.5; P = [p.requires_grad_() for p in W + [head]]
    def f(x, trace=None):
        for w in W:
            h = (torch.nn.functional.layer_norm(x, (D,)) if normed else x) @ w; x = x + h.relu() if residual else h.relu()
            if trace is not None: trace.append(x.std().item())
        return (torch.nn.functional.layer_norm(x, (D,)) if normed else x) @ head
    return f, P
g = torch.Generator().manual_seed(1); X = torch.randn(1500, D, generator=g); Y = (X @ torch.randn(D, 10, generator=g)).argmax(1)
for init in ("small", "xavier", "he"):
    t = []; build(False, False, init)[0](X[:256], t); print(f"{init:7} initialisation: activation spread at layer 1 {t[0]:.2g}, layer 50 {t[-1]:.2g}"); last = t
ok = 0.05 < last[-1] / last[0] < 20; acc = {}
for name, r, n in (("plain", 0, 0), ("residual", 1, 0), ("normalised", 0, 1), ("both", 1, 1)):
    f, P = build(r, n); o = torch.optim.Adam(P, 5e-4)
    for _ in range(200): i = torch.randint(0, 1500, (128,)); l = torch.nn.functional.cross_entropy(f(X[i]), Y[i]); o.zero_grad(); l.backward(); o.step()
    acc[name] = (f(X).argmax(1) == Y).float().mean().item(); print(f"{name:11} training accuracy after 200 steps {acc[name]:.2f}")
ok = ok and min(acc["both"], acc["residual"]) > 0.9 and max(acc["plain"], acc["normalised"]) < 0.5

print("PASS" if ok else "FAIL")
sys.exit(not ok)
