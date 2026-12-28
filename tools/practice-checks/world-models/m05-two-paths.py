# /// script
# requires-python = ">=3.10"
# dependencies = ["torch"]
# ///
"""AI-06 M05 — why the RSSM has both a deterministic and a stochastic path.

A toy with one of each difficulty: a colour shown only at the first step must be repeated
at the end, and at the fifth step a fair coin sends the object left or right. Checks: the
deterministic model averages the two branches; the stochastic-only model loses the
colour over a long gap; the model with both does neither.
"""
import concurrent.futures
import multiprocessing
import sys

import torch

torch.set_num_threads(1)
def mlp(i, o, h=96): return torch.nn.Sequential(torch.nn.Linear(i, h), torch.nn.SiLU(), torch.nn.Linear(h, h), torch.nn.SiLU(), torch.nn.Linear(h, o))

T, Z = 12, 4
def batch(n):
    c = torch.randint(0, 2, (n,)) * 2.0 - 1; b = torch.randint(0, 2, (n,)) * 2.0 - 1; x = torch.zeros(n, T, 2); x[:, 0, 1] = c; x[:, -1, 1] = c; x[:, 4:, 0] = b[:, None]; return x + 0.02 * torch.randn_like(x)
class Model(torch.nn.Module):
    def __init__(self, det, sto):
        super().__init__(); self.det, self.sto = det, sto; self.g = torch.nn.GRUCell(Z, 48); self.prior, self.post, self.dec = mlp(48 * det + Z * sto, 2 * Z), mlp(48 * det + Z * sto + 2, 2 * Z), mlp(48 * det + Z * sto, 2)
    def step(self, h, z, x=None):
        if self.det: h = self.g(z, h)
        c = torch.cat([h] * self.det + [z] * (self.sto and not self.det) + [torch.zeros(len(z), Z)] * (self.sto and self.det), 1); m, s = self.prior(c).chunk(2, 1); s = torch.nn.functional.softplus(s) + 0.05; kl = 0
        if x is not None: q, r = self.post(torch.cat([c, x], 1)).chunk(2, 1); r = torch.nn.functional.softplus(r) + 0.05; kl = (torch.log(s / r) + (r ** 2 + (q - m) ** 2) / (2 * s ** 2) - 0.5).sum(1); m, s = q, r
        z = m + s * torch.randn_like(m) if self.sto else m; return h, z, self.dec(torch.cat([h] * self.det + [z] * self.sto, 1)), kl
    def run(self, x, see):
        n = len(x); h, z = torch.zeros(n, 48), torch.zeros(n, Z); out, K = [], 0
        for t in range(T): h, z, y, kl = self.step(h, z, x[:, t] if t < see else None); out.append(y); K = K + kl
        return torch.stack(out, 1), K
def fit(det, sto, steps=1300):
    torch.manual_seed(0); m = Model(det, sto); o = torch.optim.Adam(m.parameters(), 2e-3)
    for _ in range(steps):
        x = batch(64); see = T if sto else int(torch.randint(1, 5, (1,))); y, k = m.run(x, see); l = ((y - x) ** 2).sum((1, 2)).mean() / (0.1 if sto else 1) + (k.mean() if sto else 0); o.zero_grad(); l.backward(); torch.nn.utils.clip_grad_norm_(m.parameters(), 10); o.step()
    with torch.no_grad(): x = batch(1000); y, _ = m.run(x, 3)
    side = y[:, 8, 0]; return (side.abs() > 0.7).float().mean().item(), ((y[:, -1, 1] * x[:, 0, 1]) > 0.5).float().mean().item(), (side > 0).float().mean().item()
CASES = {"deterministic only": (1, 0, 1000), "stochastic only": (0, 1, 2500), "both": (1, 1, 2500)}
with concurrent.futures.ProcessPoolExecutor(3, mp_context=multiprocessing.get_context("fork")) as ex: R = dict(zip(CASES, ex.map(fit, *zip(*CASES.values()))))
for name, r in R.items(): print(f"{name:18}: commits to one branch in {r[0]:.0%} of open-loop rollouts, repeats the colour in {r[1]:.0%}")
ok = R["deterministic only"][0] < 0.1 and R["deterministic only"][1] > 0.9 and R["both"][0] > 0.8 and R["both"][1] > 0.9 and R["stochastic only"][1] < 0.6

print("PASS" if ok else "FAIL")
sys.exit(not ok)
