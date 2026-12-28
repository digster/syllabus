# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""AI-02 M01 — polynomial fits of degree 1 to 25 on 200 points and on 20.

Checks: training error only falls; with 200 points test error is flat for a long way past
the true degree, so there is no sharp crossover to find; with 20 points it explodes by a
degree in the teens; and the best degree is near three in both cases.
"""
import sys

import numpy as np

def errors(n, reps=60):
    tr, te = np.zeros((reps, 25)), np.zeros((reps, 25))
    for r in range(reps):
        rng = np.random.default_rng(r); f = lambda x: 1.5 * x ** 3 - x + 0.3; x, z = rng.uniform(-1, 1, n), rng.uniform(-1, 1, 2000); y, t = f(x) + rng.normal(0, 0.3, n), f(z) + rng.normal(0, 0.3, 2000)
        for d in range(1, 26): V = np.polynomial.legendre.legvander; c = np.linalg.lstsq(V(x, d), y, rcond=None)[0]; tr[r, d - 1], te[r, d - 1] = np.mean((V(x, d) @ c - y) ** 2), np.mean((V(z, d) @ c - t) ** 2)
    return np.median(tr, 0), np.median(te, 0)
R = {}
for n in (200, 20):
    a, b = R[n] = errors(n); print(f"{n} points: best degree {b.argmin() + 1}, noise floor 0.090"); print("  degree      " + "".join(f"{d:>8}" for d in (1, 3, 6, 10, 15, 19, 25))); print("  training    " + "".join(f"{a[d - 1]:8.3f}" for d in (1, 3, 6, 10, 15, 19, 25))); print("  test        " + "".join(f"{b[d - 1]:8.3g}" for d in (1, 3, 6, 10, 15, 19, 25)))
ok = all(np.all(np.diff(a) < 1e-3) for a, _ in R.values()) and R[200][1][24] < 1.4 * R[200][1][2] and R[20][1][14] > 10 * R[20][1][2] and all(2 < b.argmin() + 1 < 6 for _, b in R.values())

print("PASS" if ok else "FAIL")
sys.exit(not ok)
