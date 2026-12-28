# /// script
# requires-python = ">=3.10"
# dependencies = ["torch"]
# ///
"""AI-05 M09 — classifier-free guidance swept on a two-dimensional model.

Checks: moderate guidance shrinks the spread within a class, and past a point it pushes
samples off the data, where their raw spread grows again. A diversity score that does
not look at the data would call that an improvement.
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

torch.manual_seed(0); g = torch.Generator().manual_seed(0); net = mlp(2 + 1 + 5, 2, 192); opt = torch.optim.Adam(net.parameters(), 1e-3)
def data(n):                                                    # four classes, each two neighbouring modes, so classes overlap in the middle
    x, c = ring(n, g); return x + 0.25 * torch.randn(n, 2, generator=g), c // 2
def v(y, t, c): return net(torch.cat([y, t, torch.nn.functional.one_hot(c, 5).float()], 1))
for _ in range(5000):
    x, c = data(256); c = torch.where(torch.rand(256) < 0.15, 4, c); t, e = torch.rand(256, 1), torch.randn(256, 2); l = ((v((1 - t) * e + t * x, t, c) - (x - e)) ** 2).mean(); opt.zero_grad(); l.backward(); opt.step()
X, C = data(20_000); probe = mlp(2, 4); o = torch.optim.Adam(probe.parameters(), 3e-3)
for _ in range(800): i = torch.randint(20_000, (512,)); l = torch.nn.functional.cross_entropy(probe(X[i]), C[i]); o.zero_grad(); l.backward(); o.step()
res = {}
with torch.no_grad():
    for w_ in (1, 1.5, 3, 6, 12, 20):
        torch.manual_seed(3); c = torch.arange(4).repeat_interleave(500); y, none = torch.randn(2000, 2), torch.full((2000,), 4)
        for i in range(50): t = torch.full((2000, 1), i / 50); u = v(y, t, none); y = y + (u + w_ * (v(y, t, c) - u)) / 50
        conf = probe(y).softmax(1)[torch.arange(2000), c].mean().item(); spread = torch.stack([y[c == k].std(0).norm() for k in range(4)]).mean().item(); off = (torch.cdist(y, X[:4000]).min(1).values > 0.15).float().mean().item(); res[w_] = (conf, spread, off)
        print(f"scale {w_:4}: agreement with the label {conf:.2f}, spread within a class {spread:.2f}, samples off the data {off:.0%}")
real = torch.stack([X[C == k].std(0).norm() for k in range(4)]).mean().item(); print(f"spread of the real classes {real:.2f}")
ok = res[1.5][1] < 0.95 * res[1][1] and res[12][1] > 1.5 * res[1][1] and res[1.5][2] < 0.05 and res[6][2] > 0.3

print("PASS" if ok else "FAIL")
sys.exit(not ok)
