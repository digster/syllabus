# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scikit-learn", "torch"]
# ///
"""AI-06 M11 — representational collapse on a laptop-sized problem.

Checks: with neither a stop-gradient nor a moving-average target the prediction loss
goes to zero, the best of any run, while the spread of the embedding falls by a factor
of ten and a probe on it gets worse. Effective rank hardly moves, because it ignores
scale: log both. VICReg's terms and SIGReg's test against a Gaussian prevent it. A
stand-in for the practice's I-JEPA: two halves of a digit image, small MLPs.
"""
import sys

import numpy as np
import torch
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression

torch.set_num_threads(2)
X, y = load_digits(return_X_y=True); X = torch.tensor(X / 16, dtype=torch.float32).view(-1, 8, 8)
ctx, tgt = X[:, :, :5].reshape(len(X), -1), X[:, :, 3:].reshape(len(X), -1); D = 32
mlp = lambda i, o: torch.nn.Sequential(torch.nn.Linear(i, 128), torch.nn.ReLU(), torch.nn.Linear(128, o))
def sigreg(z, k=64):
    """Epps-Pulley distance from a standard Gaussian along random directions."""
    u = torch.nn.functional.normalize(torch.randn(z.shape[1], k), dim=0); p, t = z @ u, torch.linspace(-3, 3, 17)
    c = p[..., None] * t
    return (((c.cos().mean(0) - (-t ** 2 / 2).exp()) ** 2 + c.sin().mean(0) ** 2) * (-t ** 2 / 2).exp()).mean() * len(z)
def run(mode, seed=0, normalised=True):
    norm = (lambda v: torch.nn.functional.layer_norm(v, (D,))) if normalised else (lambda v: v)        # I-JEPA normalises its targets
    torch.manual_seed(seed); f, g, q = mlp(40, D), mlp(40, D), mlp(D, D)
    ema = mlp(40, D); ema.load_state_dict(g.state_dict())
    par = [*f.parameters(), *q.parameters()] + ([] if mode == "EMA and stop-gradient" else [*g.parameters()]); opt = torch.optim.Adam(par, 1e-3)
    for _ in range(1500):
        i = torch.randint(0, len(X), (256,)); z = norm(f(ctx[i]))
        t = norm(ema(tgt[i])).detach() if mode == "EMA and stop-gradient" else norm(g(tgt[i])); loss = pred = ((q(z) - t) ** 2).mean()
        for v in (z, t):
            if mode == "VICReg terms": c = torch.cov(v.T); loss = loss + (1 - v.std(0)).relu().mean() + 0.1 * (c - torch.diag(c.diag())).pow(2).sum() / D
            if mode == "SIGReg": loss = loss + 0.1 * sigreg(v)
        opt.zero_grad(); loss.backward(); opt.step()
        if mode == "EMA and stop-gradient":
            with torch.no_grad():
                # the target follows the context encoder, which has the same shape
                for a, b in zip(ema.parameters(), f.parameters()): a.mul_(0.99).add_(b, alpha=0.01)
    with torch.no_grad(): Z = norm(f(ctx)).numpy()
    s = np.linalg.svd(Z - Z.mean(0), compute_uv=False); p = s / (s.sum() + 1e-12); rank = np.exp(-(p * np.log(p + 1e-12)).sum())
    probe = LogisticRegression(max_iter=500).fit(Z[:1200] / (Z.std() + 1e-9), y[:1200]).score(Z[1200:] / (Z.std() + 1e-9), y[1200:])
    return pred.item(), Z.std(0).mean(), rank, probe
res = {m: run(m) for m in ("EMA and stop-gradient", "neither", "VICReg terms", "SIGReg")}
res["neither, targets not normalised"] = run("neither", normalised=False)
for m, (l, s, r, a) in res.items(): print(f"{m:33} prediction loss {l:.5f}, embedding spread {s:.4f}, effective rank {r:.1f} of {D}, probe accuracy {a:.2f}")
n = res["neither"]
good = ("EMA and stop-gradient", "VICReg terms", "SIGReg")
ok = all(n[0] < 0.01 * res[k][0] and n[1] < 0.15 * res[k][1] and n[3] < res[k][3] - 0.05 for k in good)

print("PASS" if ok else "FAIL")
sys.exit(not ok)
