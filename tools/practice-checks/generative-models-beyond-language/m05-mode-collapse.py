# /// script
# requires-python = ">=3.10"
# dependencies = ["torch"]
# ///
"""AI-05 M05 — modes covered by a GAN and by WGAN-GP over training.

Checks: on eight Gaussians in a ring a plain GAN with an unbalanced learning rate
covers few of the modes, and WGAN-GP on the same networks covers most of them.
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

def train(kind, lr_g, lr_d, seed, steps=1500):
    torch.manual_seed(seed); g = torch.Generator().manual_seed(seed); G, D = mlp(2, 2), mlp(2, 1); og, od = torch.optim.Adam(G.parameters(), lr_g, (0.5, 0.9)), torch.optim.Adam(D.parameters(), lr_d, (0.5, 0.9)); log = []
    bce = torch.nn.functional.binary_cross_entropy_with_logits
    for t in range(steps):
        for _ in range(3 if kind == "wgan" else 1):
            x, z = ring(128, g)[0], G(torch.randn(128, 2)).detach()
            if kind == "wgan":
                e = torch.rand(128, 1); m = (e * x + (1 - e) * z).requires_grad_(); gr = torch.autograd.grad(D(m).sum(), m, create_graph=True)[0]; l = D(z).mean() - D(x).mean() + 1.0 * ((gr.norm(dim=1) - 1) ** 2).mean()
            else: l = bce(D(x), torch.ones(128, 1)) + bce(D(z), torch.zeros(128, 1))
            od.zero_grad(); l.backward(); od.step()
        s = D(G(torch.randn(128, 2))); l = -s.mean() if kind == "wgan" else bce(s, torch.ones(128, 1)); og.zero_grad(); l.backward(); og.step()
        if t % 300 == 299:
            with torch.no_grad(): log.append(modes(G(torch.randn(3000, 2)))[0])
    return log
out = {k: [train(*k, s) for s in range(3)] for k in (("gan", 2e-3, 1e-4), ("wgan", 5e-4, 1e-3))}
for k, v in out.items(): print(k[0], "modes covered every 300 steps, three seeds:", v)
a, b = (sum(r[-1] for r in v) / 3 for v in out.values()); ok = a <= 4 and b >= 6

print("PASS" if ok else "FAIL")
sys.exit(not ok)
