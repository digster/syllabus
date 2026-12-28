# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""MA-01 M19 — what side information is worth to a Kelly bettor.

Checks: the *increase* in doubling rate from the side information equals the mutual
information, whatever the odds. The rate itself equals it only when the odds are fair,
so a bettor who had an edge already measures more.
"""
import sys

import numpy as np

rng, n = np.random.default_rng(0), 400_000
p, tip = np.array([0.6, 0.4]), 0.8                              # true chances; the tipster names the right side 80% of the time
win = (rng.random(n) > p[0]).astype(int); told = np.where(rng.random(n) < tip, win, 1 - win)
joint = np.array([[p[x] * (tip if x == y else 1 - tip) for y in (0, 1)] for x in (0, 1)])
posterior = joint / joint.sum(0)
info = (joint * np.log2(joint / np.outer(joint.sum(1), joint.sum(0)))).sum()
ok = True
for name, odds in (("fair odds", 1 / p), ("even money", np.array([2.0, 2.0]))):
    without, with_tip = np.log2(p[win] * odds[win]).mean(), np.log2(posterior[win, told] * odds[win]).mean()
    wealth = np.cumsum(np.log2(posterior[win, told] * odds[win])[:10_000]); drop = (np.maximum.accumulate(wealth) - wealth).max()
    print(f"{name}: doubling rate {without:.3f} without the tip, {with_tip:.3f} with it, gain {with_tip - without:.3f}, mutual information {info:.3f}; worst fall in 10,000 bets {2 ** drop:.0f}-fold")
    ok &= abs(with_tip - without - info) < 0.01

print("PASS" if ok else "FAIL")
sys.exit(not ok)
