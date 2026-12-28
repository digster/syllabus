# /// script
# requires-python = ">=3.10"
# dependencies = ["torch"]
# ///
"""AI-05 M08 — Euler against Heun on one diffusion model, at equal cost.

Checks: measured as the distance from the exact solution of the same probability-flow
ODE, Heun loses to Euler when only a few network calls are allowed, because each of its
steps costs two, overtakes it at a few dozen, and is far ahead at a hundred; and the
ODE gives the same output for the same noise every time.
"""
import sys

import torch

torch.set_num_threads(1)
def ring(n, g, k=8):
    """Eight narrow Gaussians on a circle of radius 2."""
    c = torch.randint(0, k, (n,), generator=g); a = 2 * torch.pi * c / k
    return torch.stack([2 * a.cos(), 2 * a.sin()], 1) + 0.1 * torch.randn(n, 2, generator=g), c
CENTRES = torch.stack([2 * (2 * torch.pi * torch.arange(8) / 8).cos(), 2 * (2 * torch.pi * torch.arange(8) / 8).sin()], 1)
def modes(x, near=0.4):
    """How many of the eight modes hold at least 2% of the samples, and the share of samples near any mode."""
    d = torch.cdist(x, CENTRES); hit = d.min(1).values < near
    return int((torch.bincount(d.argmin(1)[hit], minlength=8) > 0.02 * len(x)).sum()), hit.float().mean().item()
def mlp(i, o, h=128): return torch.nn.Sequential(torch.nn.Linear(i, h), torch.nn.SiLU(), torch.nn.Linear(h, h), torch.nn.SiLU(), torch.nn.Linear(h, o))

torch.manual_seed(0); g = torch.Generator().manual_seed(0); net = mlp(3, 2, 192); opt = torch.optim.Adam(net.parameters(), 1e-3)
for _ in range(5000):                                           # noise prediction on a grid of noise levels, sigma from 0.02 to 10
    x = ring(256, g)[0]; s = torch.exp(torch.rand(256, 1) * 6.2 - 3.9); e = torch.randn(256, 2); l = ((net(torch.cat([(x + s * e) / (1 + s ** 2) ** 0.5, s.log()], 1)) - e) ** 2).mean(); opt.zero_grad(); l.backward(); opt.step()
def slope(y, s): return net(torch.cat([y / (1 + s ** 2) ** 0.5, torch.full((len(y), 1), s).log()], 1)).detach()      # dy/dsigma
def grid(n): return [(10 ** (1 / 7) + i / n * (0.02 ** (1 / 7) - 10 ** (1 / 7))) ** 7 for i in range(n + 1)]          # the usual spacing, denser near the data
def solve(calls, heun, seed=1):
    torch.manual_seed(seed); n = calls // 2 if heun else calls; S = grid(n); y = S[0] * torch.randn(1000, 2)
    for a, b in zip(S, S[1:]): k = slope(y, a); z = y + (b - a) * k; y = y + (b - a) * (k + slope(z, b)) / 2 if heun else z
    return y
exact = solve(2000, True); E = {c: [((solve(c, h) - exact) ** 2).sum(1).mean().sqrt().item() for h in (False, True)] for c in (4, 6, 10, 20, 40, 100)}
for c, (a, b) in E.items(): print(f"{c:3} network calls: error Euler {a:.3f}, Heun {b:.3f}")
again = (solve(20, True) - solve(20, True)).abs().max().item(); print(f"same noise twice: largest difference {again}")
ok = E[4][1] > E[4][0] and E[100][1] < 0.5 * E[100][0] and E[40][1] < E[40][0] and again == 0

print("PASS" if ok else "FAIL")
sys.exit(not ok)
