# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy"]
# ///
"""MA-01 M04 — discrete entropy of a quantised Gaussian against its differential entropy.

Checks: H + log2(step) is already within 0.06 bits of its limit at a step of one standard
deviation, so a plot that starts there looks flat and one that starts at four does not;
H alone grows by 3.32 bits for each tenfold finer step.
"""
import sys

import numpy as np
from scipy.stats import norm

h, rows = 0.5 * np.log2(2 * np.pi * np.e), []
for step in (4, 2, 1, 0.1, 0.01, 0.001):
    k = np.arange(-int(10 / step) - 1, int(10 / step) + 2); q = norm.cdf((k + 0.5) * step) - norm.cdf((k - 0.5) * step); q = q[q > 0]; H = -(q * np.log2(q)).sum(); rows.append((step, H, H + np.log2(step)))
    print(f"step {step:5}: H = {H:7.4f}, H + log2(step) = {H + np.log2(step):.5f}  (h = {h:.5f})")
d = {s: abs(v - h) for s, _, v in rows}; ok = d[0.1] < 1e-2 and d[0.001] < 1e-4 and d[4] > 0.25 and d[1] < 0.06 and abs(rows[-1][1] - rows[-2][1] - np.log2(10)) < 1e-3; print(f"distance from h at step 1: {d[1]:.3f}")

print("PASS" if ok else "FAIL")
sys.exit(not ok)
