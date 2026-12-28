# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""MA-01 M05 — how much probability the typical set really carries, at n = 100 and 1000.

Checks the claim that at epsilon = 0.05 the typical set is a vanishing share of all
sequences and carries almost all the probability at n = 1000.
"""
import sys
from math import lgamma, log, log2

import numpy as np

p, eps = 0.3, 0.05; H = -p * log2(p) - (1 - p) * log2(1 - p); rng = np.random.default_rng(0); out = {}
for n in (100, 1000, 10_000):
    k = np.arange(n + 1); rate = -(k * log2(p) + (n - k) * log2(1 - p)) / n; typ = np.abs(rate - H) <= eps
    lc = np.array([lgamma(n + 1) - lgamma(i + 1) - lgamma(n - i + 1) for i in k]) / log(2); prob = 2.0 ** (lc - n * rate); size = np.logaddexp2.reduce(lc[typ]); sim = typ[rng.binomial(n, p, 100_000)].mean(); out[n] = (prob[typ].sum(), size)
    print(f"n = {n:5}: ones allowed {k[typ].min()} to {k[typ].max()}, probability {prob[typ].sum():.3f} (simulated {sim:.3f}), size 2^{size:.0f} of 2^{n}, that is a share of 2^{size - n:.0f}")
ok = out[1000][0] > 0.95 and out[1000][1] - 1000 < -50

print("PASS" if ok else "FAIL")
sys.exit(not ok)
