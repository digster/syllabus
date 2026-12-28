# /// script
# requires-python = ">=3.10"
# dependencies = ["torch", "scikit-learn"]
# ///
"""AI-03 M21 — small attacks, their transfer, and temperature scaling under shift.

Checks: PGD does at least as much damage as FGSM at every budget; the examples transfer
to a network of another design; and a temperature fitted on held-out data repairs
calibration there and stops being right once the images are corrupted.
"""
import sys

import torch
from sklearn.datasets import load_digits

torch.set_num_threads(1); D = load_digits(); perm = torch.randperm(1797, generator=torch.Generator().manual_seed(0)); X = torch.tensor(D.data).float()[perm] / 16; Y = torch.tensor(D.target)[perm]; tr, va, te = slice(0, 700), slice(700, 1100), slice(1100, None); ce = torch.nn.functional.cross_entropy
def fit(net, seed, steps=1500):
    torch.manual_seed(seed); [m.reset_parameters() for m in net if hasattr(m, "reset_parameters")]; o = torch.optim.Adam(net.parameters(), 2e-3)
    for _ in range(steps): i = torch.randint(700, (128,)); l = ce(net(X[tr][i] + 0.1 * torch.randn(128, 64)), Y[tr][i]); o.zero_grad(); l.backward(); o.step()
    return net.eval()
R, L = torch.nn.ReLU, torch.nn.Linear
A = fit(torch.nn.Sequential(L(64, 256), R(), L(256, 256), R(), L(256, 10)), 0); B = fit(torch.nn.Sequential(torch.nn.Unflatten(1, (1, 8, 8)), torch.nn.Conv2d(1, 32, 3, padding=1), R(), torch.nn.Conv2d(32, 32, 3, padding=1, stride=2), R(), torch.nn.Flatten(), L(512, 10)), 1)
def grad(x, y): x = x.clone().requires_grad_(); ce(A(x), y).backward(); return x.grad.sign()
def pgd(x, y, eps, k=20):
    z = x.clone()
    for _ in range(k): z = (x + (z + eps / 6 * grad(z, y) - x).clamp(-eps, eps)).clamp(0, 1)
    return z
acc = lambda n, x: (n(x).argmax(1) == Y[te]).float().mean().item(); x, y, T = X[te], Y[te], {}
for eps in (0.0, 0.05, 0.1, 0.2): f = (x + eps * grad(x, y)).clamp(0, 1); p = pgd(x, y, eps); T[eps] = (acc(A, f), acc(A, p), acc(B, p)); print(f"budget {eps:.2f}: accuracy {T[eps][0]:.0%} under FGSM, {T[eps][1]:.0%} under PGD; the other network on the PGD examples {T[eps][2]:.0%}")
def ece(z, y): c, h = z.softmax(1).max(1); r = (h == y).float(); b = (c * 15).long().clamp(max=14); return sum(((b == k).float().mean() * (r[b == k].mean() - c[b == k].mean()).abs()).item() for k in range(15) if (b == k).any())
with torch.no_grad():
    torch.manual_seed(0); big = lambda s, n: X[s] + n * torch.randn_like(X[s]); mild, hard = 0.35, 0.7       # evaluated on noisy digits so that there are mistakes to be calibrated about
    zv, zt, zs = A(big(va, mild)), A(big(te, mild)), A(big(te, hard)); t = min((torch.arange(5, 80) / 10).tolist(), key=lambda t: ce(zv / t, Y[va]).item()); best = min((torch.arange(5, 80) / 10).tolist(), key=lambda t: ce(zs / t, y).item())
e = [ece(zt, y), ece(zt / t, y), ece(zs, y), ece(zs / t, y)]; print(f"calibration error {e[0]:.3f} before and {e[1]:.3f} after scaling by {t:.1f}; on harder images {e[2]:.3f} and {e[3]:.3f}, where {best:.1f} would have been right")
ok = all(b <= a + 0.01 for a, b, _ in T.values()) and T[0.2][2] < T[0.0][2] - 0.1 and e[1] < 0.6 * e[0] and e[3] > 2 * e[1] and best > t

print("PASS" if ok else "FAIL")
sys.exit(not ok)
