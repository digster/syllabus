# /// script
# requires-python = ">=3.10"
# dependencies = ["torch"]
# ///
"""AI-05 M07 — the DDPM forward process two ways, and when structure appears in reverse.

Checks: iterating the noising chain and jumping with the closed form give the same mean
and variance within sampling error; and in the exact reverse process on the ring the
mode a sample ends in is settled within a narrow band of the way through.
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

torch.manual_seed(0); g = torch.Generator().manual_seed(0); T = 1000; beta = torch.linspace(1e-4, 0.02, T); bar = torch.cumprod(1 - beta, 0)
x0 = torch.tensor([2.0, 0.0]).expand(100_000, 2); x = x0.clone(); worst = 0
for t in range(T):
    x = (1 - beta[t]).sqrt() * x + beta[t].sqrt() * torch.randn_like(x)
    if t + 1 in (10, 100, 300, 1000):
        y = bar[t].sqrt() * x0 + (1 - bar[t]).sqrt() * torch.randn_like(x0); se = (2 * (1 - bar[t]) / len(x)).sqrt(); dm = ((x.mean(0) - y.mean(0)) / se).abs().max().item(); dv = ((x.var(0) - y.var(0)) / (2 * (1 - bar[t]) / len(x) ** 0.5)).abs().max().item(); worst = max(worst, dm, dv)
        print(f"step {t + 1:4}: mean {x.mean(0)[0]:.4f} by the chain, {y.mean(0)[0]:.4f} by the formula; variance {x.var(0)[0]:.4f} and {y.var(0)[0]:.4f}")
def eps(y, t):                                                  # exact noise prediction for the ring
    a = bar[t].sqrt(); v = 0.01 * bar[t] + 1 - bar[t]; d = a * CENTRES[None] - y[:, None]; w = (-(d ** 2).sum(2) / (2 * v)).softmax(1); return -(w[..., None] * d).sum(1) / v * (1 - bar[t]).sqrt()
y = torch.randn(2000, 2); guess = []
for t in reversed(range(T)):
    e = eps(y, t); guess.append(torch.cdist((y - (1 - bar[t]).sqrt() * e) / bar[t].sqrt(), CENTRES).argmin(1)); y = (y - beta[t] / (1 - bar[t]).sqrt() * e) / (1 - beta[t]).sqrt() + (beta[t].sqrt() * torch.randn_like(y) if t else 0)
final = torch.cdist(y, CENTRES).argmin(1); agree = torch.stack(guess) == final; settled = torch.tensor([T - int(agree[:, i].flip(0).long().cumprod(0).sum()) for i in range(2000)]).float() / T
q = settled.quantile(torch.tensor([0.1, 0.5, 0.9])).tolist(); print("final mode settled for good after this fraction of the reverse steps: 10% of samples by {:.2f}, half by {:.2f}, 90% by {:.2f}".format(*q)); print("modes reached", modes(y))
ok = worst < 4.5 and 0.4 < q[1] < 0.95

print("PASS" if ok else "FAIL")
sys.exit(not ok)
