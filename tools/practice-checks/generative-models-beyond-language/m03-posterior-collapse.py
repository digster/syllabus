# /// script
# requires-python = ">=3.10"
# dependencies = ["torch", "scikit-learn"]
# ///
"""AI-05 M03 — posterior collapse with a strong decoder, and what repairs it.

Checks: with a decoder that also sees the earlier pixels the KL goes to zero in every
dimension; annealing brings it back, but it keeps falling once the weight reaches one; a
floor on the KL (free bits) holds. The collapsed model has the best bound of the three,
so the collapse is what the objective asks for and the repairs cost likelihood.
"""
import sys

import torch
from sklearn.datasets import load_digits

torch.set_num_threads(1); X = (torch.tensor(load_digits().data).float() / 16 > 0.5).float(); Z = 8
H = 512; DEG = torch.randint(0, 63, (H,), generator=torch.Generator().manual_seed(1)); IN, OUT = (torch.arange(64)[None] <= DEG[:, None]).float(), (DEG[None] < torch.arange(64)[:, None]).float()       # masks that let a pixel see only earlier ones
class VAE(torch.nn.Module):
    def __init__(self, ar):
        super().__init__(); self.ar = ar; self.e = torch.nn.Sequential(torch.nn.Linear(64, 128), torch.nn.ReLU(), torch.nn.Linear(128, 2 * Z)); self.d = torch.nn.Sequential(torch.nn.Linear(Z, 128), torch.nn.ReLU(), torch.nn.Linear(128, 64)); self.a, self.b = torch.nn.Linear(64, H), torch.nn.Linear(H, 64)
    def forward(self, x):
        m, s = self.e(x).chunk(2, 1); z = m + s.exp() * torch.randn_like(s); out = self.d(z); lin = torch.nn.functional.linear
        if self.ar: out = out + lin(torch.relu(lin(2 * x - 1, self.a.weight * IN, self.a.bias)), self.b.weight * OUT, self.b.bias)
        return torch.nn.functional.binary_cross_entropy_with_logits(out, x, reduction="none").sum(1).mean(), (0.5 * (m ** 2 + (2 * s).exp() - 1) - s).mean(0)
def run(ar, kind, steps=3000, seed=0):
    torch.manual_seed(seed); v = VAE(ar); o = torch.optim.Adam(v.parameters(), 1e-3); path = []
    for t in range(steps):
        r, k = v(X[torch.randint(len(X), (128,))]); beta = min(1.0, t / (steps * 0.5)) if kind == "annealed" else 1.0; l = r + (k.clamp(min=0.5).sum() if kind == "free bits" else beta * k.sum()); o.zero_grad(); l.backward(); o.step()
        if t % 500 == 499: path.append(round(k.sum().item(), 1))
    with torch.no_grad(): r, k = v(X)
    return r.item(), k, path
out = {}
for name, a in (("plain decoder", (False, "none")), ("strong decoder", (True, "none")), ("strong, KL annealed", (True, "annealed")), ("strong, free bits", (True, "free bits"))):
    r, k, p = out[name] = run(*a); print(f"{name:20} KL {k.sum():5.2f} nats, active dimensions {(k > 0.1).sum().item()}, reconstruction {r:5.1f}, bound {r + k.sum():5.1f}; KL every 500 steps {p}")
K = {k: v[1].sum().item() for k, v in out.items()}; B = {k: v[0] + v[1].sum().item() for k, v in out.items()}; P = out["strong, KL annealed"][2]
ok = K["strong decoder"] < 0.3 and K["plain decoder"] > 4 and K["strong, KL annealed"] > 1 and P[-1] < 0.8 * P[2] and K["strong, free bits"] > 3 and B["strong decoder"] < min(B["strong, KL annealed"], B["strong, free bits"])

print("PASS" if ok else "FAIL")
sys.exit(not ok)
