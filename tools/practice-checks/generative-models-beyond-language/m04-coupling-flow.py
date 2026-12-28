# /// script
# requires-python = ">=3.10"
# dependencies = ["torch"]
# ///
"""AI-05 M04 — a coupling flow checked against autograd.

Checks: inversion is exact to rounding error; the log-determinant agrees with an
autograd Jacobian; and a flow whose determinant has the wrong sign inverts just as
well while reporting likelihoods that mean nothing.
"""
import sys

import torch

torch.set_default_dtype(torch.float64)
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

class Flow(torch.nn.Module):
    def __init__(self, sign=1.0):
        super().__init__(); self.sign, self.nets = sign, torch.nn.ModuleList(mlp(1, 2, 64) for _ in range(8))
    def forward(self, x):                                       # data to noise
        ld = 0
        for i, n in enumerate(self.nets):
            a, b = x[:, i % 2:i % 2 + 1], x[:, 1 - i % 2:2 - i % 2]; s, t = n(a).chunk(2, 1); s = s.tanh() * 2; b = b * s.exp() + t; ld = ld + self.sign * s[:, 0]
            x = torch.cat([a, b] if i % 2 == 0 else [b, a], 1)
        return x, ld
    def inverse(self, z):
        for i, n in reversed(list(enumerate(self.nets))):
            a, b = z[:, i % 2:i % 2 + 1], z[:, 1 - i % 2:2 - i % 2]; s, t = n(a).chunk(2, 1); s = s.tanh() * 2; b = (b - t) * (-s).exp()
            z = torch.cat([a, b] if i % 2 == 0 else [b, a], 1)
        return z
def nll(f, x): z, ld = f(x); return (0.5 * (z ** 2).sum(1) + torch.log(torch.tensor(2 * torch.pi)) - ld).mean()
g = torch.Generator().manual_seed(0); res = {}
for name, sign in (("correct", 1.0), ("wrong sign", -1.0)):
    torch.manual_seed(0); f = Flow(sign); o = torch.optim.Adam(f.parameters(), 2e-3)
    for _ in range(1200): x, _c = ring(256, g); l = nll(f, x); o.zero_grad(); l.backward(); torch.nn.utils.clip_grad_norm_(f.parameters(), 1.0); o.step()
    x = ring(200, g)[0]; z, ld = f(x); back = (f.inverse(z) - x).abs().max().item()
    J = torch.stack([torch.autograd.functional.jacobian(lambda v: f(v[None])[0][0], v) for v in x[:20]]); err = (torch.linalg.slogdet(J)[1] - ld[:20]).abs().max().item()
    m = modes(f.inverse(torch.randn(4000, 2, generator=g)).detach()); res[name] = (back, err); print(f"{name:11} round-trip error {back:.1e}, log-determinant error against autograd {err:.1e}, reported likelihood {-l.item():.2f} nats, samples near a mode {m[1]:.0%}")
ok = res["correct"][0] < 1e-8 and res["correct"][1] < 1e-8 and res["wrong sign"][0] < 1e-6 and res["wrong sign"][1] > 0.1

print("PASS" if ok else "FAIL")
sys.exit(not ok)
