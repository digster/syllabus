# /// script
# requires-python = ">=3.10"
# dependencies = ["torch"]
# ///
"""AI-05 M06 — a learned score, one noise level against several.

Checks: a score network trained at one small noise level is accurate near the data and
worse away from them, and chains that all start in one corner stay on the modes nearest
to it; five noise levels with annealing reach all eight. Started from wide noise the
single level finds every mode too, so the start is part of the demonstration.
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

def score(x, s):                                                # exact score of the ring blurred by noise of size s
    v = 0.1 ** 2 + s ** 2; d = CENTRES[None] - x[:, None]; w = (-(d ** 2).sum(2) / (2 * v)).softmax(1); return (w[..., None] * d).sum(1) / v
def fit(sigmas, seed=0):
    torch.manual_seed(seed); g = torch.Generator().manual_seed(seed); n = mlp(3, 2, 192); o = torch.optim.Adam(n.parameters(), 1e-3); S = torch.tensor(sigmas)
    for _ in range(4000):
        x = ring(256, g)[0]; s = S[torch.randint(len(S), (256,))][:, None]; e = torch.randn(256, 2); l = ((n(torch.cat([x + s * e, s.log()], 1)) + e) ** 2).mean(); o.zero_grad(); l.backward(); o.step()
    return lambda x, s: n(torch.cat([x, torch.full((len(x), 1), s).log()], 1)).detach() / s
def langevin(f, sigmas, steps):
    torch.manual_seed(1); x = torch.tensor([-5.0, -5.0]) + 0.5 * torch.randn(2000, 2)         # every chain starts in one corner
    for s in sigmas:
        a = 0.1 * s ** 2 + 2e-4
        for _ in range(steps // len(sigmas)): x = x + a * f(x, s) + (2 * a) ** 0.5 * torch.randn_like(x)
    return modes(x)
one, many = fit([0.15]), fit([3.0, 1.4, 0.7, 0.33, 0.15])
near, far = ring(1000, torch.Generator().manual_seed(2))[0], torch.randn(1000, 2) * 0.3
err = lambda f, x: (((f(x, 0.15) - score(x, 0.15)) ** 2).sum(1).mean() / (score(x, 0.15) ** 2).sum(1).mean()).item()
print(f"relative squared error of the one-level score: {err(one, near):.2f} on the data, {err(one, far):.2f} in the empty middle")
a, b = langevin(one, [0.15], 2000), langevin(many, [3.0, 1.4, 0.7, 0.33, 0.15], 2000)
print(f"all chains started in one corner. One level: {a[0]} modes, {a[1]:.0%} of samples near one; five levels annealed: {b[0]} modes, {b[1]:.0%}")
ok = err(one, far) > 2 * err(one, near) and b[0] == 8 and a[0] <= 4

print("PASS" if ok else "FAIL")
sys.exit(not ok)
