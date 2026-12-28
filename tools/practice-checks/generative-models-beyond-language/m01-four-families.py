# /// script
# requires-python = ">=3.10"
# dependencies = ["torch", "scikit-learn"]
# ///
"""AI-05 M01 — four model families on eight Gaussians in a ring.

Checks which failure each family shows here: the flow leaves samples stranded between
modes, because an invertible map cannot tear one blob into eight; the GAN drops modes
when its generator learns much faster than its discriminator, and otherwise covers them
untidily; the mixture with enough components and the autoregressive model do neither.
"""
import sys

import torch
from sklearn.mixture import GaussianMixture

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

g = torch.Generator().manual_seed(0); X = ring(8000, g)[0]; res = {}
res["mixture, 8 components"] = modes(torch.tensor(GaussianMixture(8, random_state=0, n_init=3).fit(X.numpy()).sample(4000)[0]).float())
res["mixture, 4 components"] = modes(torch.tensor(GaussianMixture(4, random_state=0, n_init=3).fit(X.numpy()).sample(4000)[0]).float())
torch.manual_seed(0); B = 64; tok = ((X + 3) / 6 * B).long().clamp(0, B - 1); first = torch.bincount(tok[:, 0], minlength=B).float(); second = mlp(B, B); o = torch.optim.Adam(second.parameters(), 3e-3)
hot = lambda i: torch.nn.functional.one_hot(i, B).float()
for _ in range(1500): i = torch.randint(8000, (512,)); l = torch.nn.functional.cross_entropy(second(hot(tok[i, 0])), tok[i, 1]); o.zero_grad(); l.backward(); o.step()
a = torch.multinomial(first, 4000, True); b = torch.multinomial(second(hot(a)).softmax(1), 1)[:, 0]; res["autoregressive"] = modes((torch.stack([a, b], 1) + torch.rand(4000, 2)) / B * 6 - 3)
torch.manual_seed(0); nets = torch.nn.ModuleList(mlp(1, 2, 64) for _ in range(8)); o = torch.optim.Adam(nets.parameters(), 2e-3)
def go(x, back=False):
    ld = 0
    for i, n in (reversed(list(enumerate(nets))) if back else enumerate(nets)):
        p, q = x[:, i % 2:i % 2 + 1], x[:, 1 - i % 2:2 - i % 2]; s, t = n(p).chunk(2, 1); s = s.tanh() * 2; q = (q - t) * (-s).exp() if back else q * s.exp() + t; ld = ld + s[:, 0]; x = torch.cat([p, q] if i % 2 == 0 else [q, p], 1)
    return x, ld
for _ in range(2500): z, ld = go(X[torch.randint(8000, (256,))]); l = (0.5 * (z ** 2).sum(1) - ld).mean(); o.zero_grad(); l.backward(); torch.nn.utils.clip_grad_norm_(nets.parameters(), 1.0); o.step()
res["coupling flow"] = modes(go(torch.randn(4000, 2), True)[0].detach())
bce = torch.nn.functional.binary_cross_entropy_with_logits; one, zero = torch.ones(128, 1), torch.zeros(128, 1)
def gan(lr_g, lr_d, seed, steps=1500):
    torch.manual_seed(seed); G, D = mlp(2, 2), mlp(2, 1); og, od = torch.optim.Adam(G.parameters(), lr_g, (0.5, 0.9)), torch.optim.Adam(D.parameters(), lr_d, (0.5, 0.9))
    for _ in range(steps): f = G(torch.randn(128, 2)); l = bce(D(X[torch.randint(8000, (128,))]), one) + bce(D(f.detach()), zero); od.zero_grad(); l.backward(); od.step(); l = bce(D(f), one); og.zero_grad(); l.backward(); og.step()
    return modes(G(torch.randn(4000, 2)).detach())
even, fast = [gan(1e-3, 1e-3, s) for s in range(3)], [gan(2e-3, 1e-4, s) for s in range(3)]
for k, (m, s) in res.items(): print(f"{k:22} {m} of 8 modes, {s:.0%} of samples near one")
for k, v in (("GAN, equal rates", even), ("GAN, fast generator", fast)): print(f"{k:22} modes covered in three runs {[m for m, _ in v]}, samples near one {[f'{s:.0%}' for _, s in v]}")
ok = res["mixture, 8 components"][1] > 0.95 and res["mixture, 4 components"][1] < 0.6 and res["autoregressive"][0] == 8 and res["autoregressive"][1] > 0.9 and res["coupling flow"][0] == 8 and res["coupling flow"][1] < 0.92 and min(m for m, _ in even) >= 6 and min(m for m, _ in fast) <= 3

print("PASS" if ok else "FAIL")
sys.exit(not ok)
