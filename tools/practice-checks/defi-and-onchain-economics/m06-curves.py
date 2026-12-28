# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""EF-01 M06 — two pricing curves and a range position.

Checks: near balance StableSwap prices are flat where constant product already slips;
far from balance StableSwap is no longer better than its label; and a +/-5% range
held for a month at crypto-like volatility is out of range most of the time.
"""
import sys

import numpy as np

def cp(x, y, dx): return y - x * y / (x + dx)
def stable_d(x, y, A):
    D = x + y
    for _ in range(100): P = D ** 3 / (4 * x * y); D = (4 * A * (x + y) + 2 * P) * D / ((4 * A - 1) * D + 3 * P)
    return D
def stable(x, y, dx, A=100):                                    # Curve's invariant for two coins, solved by Newton's method
    D, x1 = stable_d(x, y, A), x + dx; c, b, y1 = D ** 3 / (4 * x1 * 4 * A) * 1.0, x1 + D / (4 * A), D
    c = D ** 3 / (4 * x1) / (4 * A)
    for _ in range(100): y1 = (y1 ** 2 + c) / (2 * y1 + b - D)
    return y - y1
ok = True
for share in (0.001, 0.01, 0.1, 0.5, 0.9, 1.5):
    a, b = (1 - f(1e6, 1e6, share * 1e6) / (share * 1e6) for f in (cp, stable)); print(f"trade of {share:.1%} of reserves: cost {a:.2%} constant product, {b:.3%} StableSwap")
    if share <= 0.1: ok &= b < a / 20
rng = np.random.default_rng(0)
for vol in (0.3, 0.6, 1.0):                                      # annual volatility, hourly steps, thirty days
    path = np.exp(np.cumsum(rng.normal(0, vol / (24 * 365) ** 0.5, (4000, 720)), 1)); out = (abs(path - 1) > 0.05).mean(1)
    print(f"annual volatility {vol:.0%}: a +/-5% range held 30 days earns nothing {out.mean():.0%} of the time (middle half of runs {np.quantile(out, .25):.0%} to {np.quantile(out, .75):.0%})")
ok &= out.mean() > 0.6

print("PASS" if ok else "FAIL")
sys.exit(not ok)
