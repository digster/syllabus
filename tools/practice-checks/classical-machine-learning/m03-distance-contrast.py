# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""AI-02 M03 — how far apart the nearest and farthest neighbours are as dimension grows.

Checks the four medians on the page: about 70, 2.7, 0.4 and 0.12. They are medians
over 20 queries, so in two dimensions they move by a factor of two from run to run
(the nearest neighbour is about 0.015 away, and small distances vary a lot).
"""
import sys

import numpy as np

rng = np.random.default_rng(0)
expected, ok = {2: 70, 10: 2.7, 100: 0.4, 1000: 0.12}, True
for d, target in expected.items():
    medians = []
    for _ in range(20):
        X = rng.random((1000, d))
        r = [np.sqrt(((X - q) ** 2).sum(1)) for q in rng.random((20, d))]
        medians.append(np.median([(x.max() - x.min()) / x.min() for x in r]))
    print(f"{d:5} dimensions: median contrast {np.median(medians):.2f} (single runs {min(medians):.2f} to {max(medians):.2f}), page says {target}")
    ok &= abs(np.median(medians) / target - 1) < 0.25

print("PASS" if ok else "FAIL")
sys.exit(not ok)
