# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""MA-01 M03 — the data-processing inequality, and conditioning that raises information.

Checks: I(X;Z) never exceeds I(X;Y) over random Markov chains, and for Z = X xor Y with
fair independent bits I(X;Y) = 0 while I(X;Y|Z) = 1.
"""
import sys

import numpy as np

rng = np.random.default_rng(0)
def D(p, q): m = p > 0; return float((p[m] * np.log2(p[m] / q[m])).sum())
def I(j): return D(j, np.outer(j.sum(1), j.sum(0)))
gaps = []
for _ in range(500):
    px = rng.dirichlet(np.ones(4)); a, b = rng.dirichlet(np.ones(4) * 0.5, 4), rng.dirichlet(np.ones(4) * 0.5, 4); jxy = px[:, None] * a; gaps.append(I(jxy) - I(jxy @ b))
print(f"500 random chains: smallest I(X;Y) - I(X;Z) is {min(gaps):.2e} bits, largest {max(gaps):.2f}")
j = np.zeros((2, 2, 2))
for x in (0, 1):
    for y in (0, 1): j[x, y, x ^ y] = 0.25
cond = sum(j[:, :, z].sum() * I(j[:, :, z] / j[:, :, z].sum()) for z in (0, 1)); print(f"exclusive or: I(X;Y) = {I(j.sum(2)):.0f}, I(X;Y|Z) = {cond:.0f}")
ok = min(gaps) > -1e-12 and I(j.sum(2)) == 0 and cond == 1

print("PASS" if ok else "FAIL")
sys.exit(not ok)
