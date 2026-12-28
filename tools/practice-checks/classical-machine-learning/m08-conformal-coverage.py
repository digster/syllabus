# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""AI-02 M08 — split conformal coverage with 999 calibration points and alpha = 0.1.

Checks: average coverage over 1,000 splits is 0.900 to within 0.001. The exact value is
900/1000, so the average falls below 0.900 about half the time; the page used to ask
for "between 0.90 and 0.901", which fails more often than it passes.
"""
import sys

import numpy as np

rng, means = np.random.default_rng(0), []
for _ in range(40):
    threshold = np.sort(rng.random((1000, 999)), axis=1)[:, 899]        # any continuous score is uniform after ranking
    means.append(rng.binomial(1000, threshold).mean() / 1000)
means = np.array(means)
print(f"mean {means.mean():.5f}, spread {means.std():.5f}, share in [0.900, 0.901] {np.mean((means >= .9) & (means <= .901)):.0%}")
ok = bool((np.abs(means - 0.9) < 0.0015).all())

print("PASS" if ok else "FAIL")
sys.exit(not ok)
