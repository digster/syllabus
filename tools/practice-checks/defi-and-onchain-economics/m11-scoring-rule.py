# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""EF-01 M11 — the logarithmic market scoring rule's worst case.

Checks: with liquidity parameter b = 1,000 no sequence of trades costs the market
maker more than b ln 2, about $693, and pushing the price to 99.99% approaches it.
"""
import math
import sys

import numpy as np

B, rng = 1000.0, np.random.default_rng(0)
cost = lambda a, b: B * np.logaddexp(a / B, b / B)
worst = 0.0
for _ in range(5000):
    q = np.zeros(2); paid = 0.0
    for _ in range(rng.integers(1, 40)):
        t = rng.normal(0, 400, 2); paid += cost(*(q + t)) - cost(*q); q += t
    worst = max(worst, q[0] - paid, q[1] - paid)                 # loss if each outcome happens
push = B * math.log(0.9999 / 0.0001); final = push - (cost(push, 0) - cost(0, 0))
print(f"worst loss over 5,000 random markets ${worst:.1f}; pushing to 99.99% costs the maker ${final:.1f}; bound ${B * math.log(2):.1f}")
ok = worst <= B * math.log(2) + 1e-6 and 690 < final < 693.2

print("PASS" if ok else "FAIL")
sys.exit(not ok)
