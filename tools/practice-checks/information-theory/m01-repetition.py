# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""MA-01 M01 — majority-vote repetition over a channel that flips one bit in ten.

Checks: the error falls to zero only as the rate does, the simulation agrees with the
binomial sum, and the coding theorem promises 0.531 bits a use at any error rate.
"""
import sys
from math import comb, log2

import numpy as np

rng, p, ok, last = np.random.default_rng(0), 0.1, True, 1.0
for n in (3, 5, 11, 51):
    exact = sum(comb(n, k) * p**k * (1 - p) ** (n - k) for k in range(n // 2 + 1, n + 1)); sim = (rng.binomial(n, p, 4_000_000) > n // 2).mean()
    print(f"{n:2} repetitions: rate {1 / n:.3f}, error {exact:.3g} (simulated {sim:.3g})"); ok &= exact < last and abs(sim - exact) < 5 * (exact / 4e6) ** 0.5 + 1e-6; last = exact
C = 1 + p * log2(p) + (1 - p) * log2(1 - p); print(f"capacity {C:.3f}"); ok &= abs(C - 0.531) < 1e-3

print("PASS" if ok else "FAIL")
sys.exit(not ok)
