# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""MA-01 M09 — waterfilling over ten Gaussian sub-channels.

Checks: the budget at which the worst sub-channel first gets power equals the sum of the
gaps up to its noise level, found by formula and by sweep, and the allocation beats an
equal split by less and less as the budget grows.
"""
import sys

import numpy as np

N = np.geomspace(0.1, 10, 10)
def fill(P):
    s = np.sort(N)
    for m in range(10, 0, -1):
        level = (P + s[:m].sum()) / m
        if level > s[m - 1]: return np.maximum(level - N, 0)
rate = lambda p: 0.5 * np.log2(1 + p / N).sum(); exact = (N.max() - N).sum(); sweep = next(P for P in np.arange(60, 100, 0.01) if fill(P)[-1] > 0)
print(f"worst sub-channel switches on at a budget of {exact:.2f} by formula, {sweep:.2f} by sweep"); gain = []
for P in (0.1, 1, 10, 100, 1000): a = fill(P); gain.append(rate(a) / rate(np.full(10, P / 10))); print(f"budget {P:6}: {int((a > 0).sum()):2} channels on, rate {rate(a):6.2f} bits, {gain[-1]:.2f} times an equal split"); assert abs(a.sum() - P) < 1e-9
ok = abs(exact - sweep) < 0.02 and gain[0] > 2 and gain[-1] < 1.01 and all(x >= y for x, y in zip(gain, gain[1:]))

print("PASS" if ok else "FAIL")
sys.exit(not ok)
