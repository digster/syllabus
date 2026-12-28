# /// script
# requires-python = ">=3.10"
# dependencies = ["torch"]
# ///
"""AI-05 M10 — are flow-matching paths straighter, and does that buy fewer steps?

Checks: against DDPM as published (linear schedule, noise prediction, uniform steps)
flow matching needs far fewer steps; against a diffusion path with a cosine schedule
the advantage is small and the learned flow-matching paths are not straighter, because
the average velocity over all data points towards the centre first. One round of
reflow, training on the model's own pairs, is what straightens them.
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

def fit(target, pairs=None, seed=0, steps=5000):
    torch.manual_seed(seed); g = torch.Generator().manual_seed(seed); n = mlp(3, 2, 192); o = torch.optim.Adam(n.parameters(), 1e-3)
    for _ in range(steps):
        if pairs: i = torch.randint(len(pairs[0]), (256,)); e, x = pairs[0][i], pairs[1][i]
        else: x, e = ring(256, g)[0], torch.randn(256, 2)
        t = torch.rand(256, 1) * 0.998 + 0.001; y, u = target(x, e, t); l = ((n(torch.cat([y, t], 1)) - u) ** 2).mean(); o.zero_grad(); l.backward(); o.step()
    return lambda y, t: n(torch.cat([y, torch.full((len(y), 1), t)], 1)).detach()
H = torch.pi / 2
flow = lambda x, e, t: ((1 - t) * e + t * x, x - e)
cosine = lambda x, e, t: ((H * t).sin() * x + (H * t).cos() * e, H * ((H * t).cos() * x - (H * t).sin() * e))
bar = lambda t: torch.exp(-(0.1 * (1 - t) + 9.95 * (1 - t) ** 2))                                                    # DDPM's linear schedule; noise at t = 0
ddpm = lambda x, e, t: (bar(t).sqrt() * x + (1 - bar(t)).sqrt() * e, e)
real = ring(3000, torch.Generator().manual_seed(9))[0]
def distance(x): return (2 * torch.cdist(x, real).mean() - torch.cdist(x, x).mean() - torch.cdist(real, real).mean()).item()
def euler(v, n, y): 
    path = [y]
    for i in range(n): y = y + v(y, i / n) / n; path.append(y)
    return torch.stack(path)
def ddim(eps, n, y):
    B = lambda t: bar(torch.tensor(float(t)))
    for i in range(n):
        a, b = B(max(i / n, 1e-3)), B((i + 1) / n); e = eps(y, max(i / n, 1e-3)); y = b.sqrt() * (y - (1 - a).sqrt() * e) / a.sqrt() + (1 - b).sqrt() * e
    return y
torch.manual_seed(5); noise = torch.randn(3000, 2); F, C, P = fit(flow), fit(cosine), fit(ddpm)
big = torch.randn(20_000, 2); again = fit(flow, (big, euler(F, 60, big)[-1])); D = {}
for n in (2, 4, 8, 16, 64):
    D[n] = [distance(euler(F, n, noise)[-1]), distance(euler(C, n, noise)[-1]), distance(ddim(P, n, noise)), distance(euler(again, n, noise)[-1])]
    print(f"{n:2} steps: flow matching {D[n][0]:.4f}, cosine diffusion {D[n][1]:.4f}, DDPM schedule {D[n][2]:.4f}, after one reflow {D[n][3]:.4f}   (energy distance to data)")
def bend(v): p = euler(v, 100, noise); return ((p[1:] - p[:-1]).norm(dim=2).sum(0) / (p[-1] - p[0]).norm(dim=1)).median().item()
B = [bend(v) for v in (F, C, again)]; print(f"path length over straight-line distance: flow matching {B[0]:.2f}, cosine diffusion {B[1]:.2f}, after reflow {B[2]:.2f}")
ok = D[8][0] < 0.5 * D[8][2] and B[2] < 1.05 < B[0] and D[2][3] < 0.5 * D[2][0]

print("PASS" if ok else "FAIL")
sys.exit(not ok)
