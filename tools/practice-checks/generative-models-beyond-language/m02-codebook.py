# /// script
# requires-python = ">=3.10"
# dependencies = ["torch", "scikit-learn"]
# ///
"""AI-05 M02 — codebook collapse in a VQ-VAE and two repairs, on 8x8 digits.

Checks: 128 entries of 8 dimensions do not collapse on data this small, however they are
trained; 512 entries of 32 dimensions do. There moving-average updates bring only a small
part of the codebook back into use, and restarting dead codes brings back all of it and
lowers the reconstruction error. The compression ratio is counted in bits.
"""
import math
import sys

import torch
from sklearn.datasets import load_digits

torch.set_num_threads(1); X = torch.tensor(load_digits().data).float()[torch.randperm(1797, generator=torch.Generator().manual_seed(0))] / 16; tr, te = X[:1500], X[1500:]
def run(kind, K=512, d=32, steps=1500, seed=0):                    # a 2x2 latent grid of d-dimensional codes
    torch.manual_seed(seed)
    E = torch.nn.Sequential(torch.nn.Linear(64, 128), torch.nn.ReLU(), torch.nn.Linear(128, 4 * d)); Dn = torch.nn.Sequential(torch.nn.Linear(4 * d, 128), torch.nn.ReLU(), torch.nn.Linear(128, 64))
    C = torch.nn.Parameter(torch.randn(K, d)); N, M = torch.ones(K), C.detach().clone(); o = torch.optim.Adam([*E.parameters(), *Dn.parameters(), *([C] if kind == "gradient" else [])], 1e-3)
    def quant(x): z = E(x).view(-1, d); i = torch.cdist(z, C).argmin(1); return z, i
    for t in range(steps):
        x = tr[torch.randint(1500, (128,))]; z, i = quant(x); q = C[i]; st = z + (q - z).detach(); l = ((Dn(st.view(-1, 4 * d)) - x) ** 2).mean() * 64 + 0.25 * ((z - q.detach()) ** 2).mean() * d
        if kind == "gradient": l = l + ((q - z.detach()) ** 2).mean() * d
        o.zero_grad(); l.backward(); o.step()
        if kind != "gradient":
            with torch.no_grad():
                h = torch.nn.functional.one_hot(i, K).float(); N = 0.98 * N + 0.02 * h.sum(0); M = 0.98 * M + 0.02 * h.T @ z; C.data = M / N.clamp(min=1e-3)[:, None]
                if kind == "EMA and restarts" and t % 50 == 49 and t < steps - 200: dead = N < 0.1; k = int(dead.sum()); pick = z[torch.randint(len(z), (k,))].detach(); C.data[dead] = pick; M[dead] = pick; N[dead] = 1.0
    with torch.no_grad(): _z, i = quant(X); used = len(i.unique()); _z, i = quant(te); err = ((Dn(C[i].view(-1, 4 * d)) - te) ** 2).mean().item()
    return used, err
easy = run("gradient", 128, 8); print(f"128 entries of 8 dimensions, by gradient: {easy[0]} in use")
R = {k: [run(k, seed=s) for s in range(2)] for k in ("gradient", "EMA", "EMA and restarts")}
for k, v in R.items(): print(f"512 entries of 32 dimensions, {k:17} in use {[u for u, _ in v]}, test error {[round(e, 4) for _, e in v]}")
raw = 64 * math.log2(17); print(f"four codes of nine bits are 36 bits an image against {raw:.0f} raw, {raw / 36:.0f} to 1")
avg = lambda k, j: sum(v[j] for v in R[k]) / 2; ok = easy[0] > 100 and avg("gradient", 0) < 60 and avg("EMA", 0) < 200 and avg("EMA and restarts", 0) > 400 and avg("EMA and restarts", 1) < avg("EMA", 1) < avg("gradient", 1)

print("PASS" if ok else "FAIL")
sys.exit(not ok)
