# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""AI-02 M02 — bias and variance measured over 200 training sets.

Checks: averaged over a grid of test points, bias falls and variance rises across the
range of degrees (neighbouring degrees can swap places), and bias^2 + variance + noise
matches the directly measured test error to within sampling noise.
"""
import sys

import numpy as np

rng = np.random.default_rng(0)
f, noise, runs, grid = lambda x: np.sin(3 * x), 0.3, 200, np.linspace(-0.9, 0.9, 50)
ok, rows = True, []
for degree in range(1, 10):
    fits = []
    for _ in range(runs):
        x = rng.uniform(-1, 1, 30)
        fits.append(np.polyval(np.polyfit(x, f(x) + noise * rng.normal(size=30), degree), grid))
    fits = np.array(fits)
    bias2, variance = ((fits.mean(0) - f(grid)) ** 2).mean(), fits.var(0).mean()
    errors = ((f(grid) + noise * rng.normal(size=(runs, 50)) - fits) ** 2).mean(1)     # one test error per training set
    direct, spread = errors.mean(), errors.std() / runs ** 0.5
    rows.append((bias2, variance))
    print(f"degree {degree}: bias^2 {bias2:.4f}  variance {variance:.4f}  sum with noise {bias2 + variance + noise ** 2:.4f}  measured {direct:.4f}")
    ok &= abs(direct - bias2 - variance - noise ** 2) < 4 * spread
ok &= rows[0][0] > 10 * rows[-1][0] and rows[-1][1] > 10 * rows[2][1]          # degree 3 is the first that can fit the curve

print("PASS" if ok else "FAIL")
sys.exit(not ok)
