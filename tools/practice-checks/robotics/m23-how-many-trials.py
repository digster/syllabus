# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy"]
# ///
"""RO-01 M23 — what ten trials can and cannot tell you.

Checks: seven successes in ten is a 95% interval from about 40% to 89%; with ten trials each, a 70%
policy fails to beat a 50% one about a quarter of the time; 80% power to tell them apart takes about
93 trials each; checking after every five trials and stopping at p < 0.05 turns a 5% false
alarm rate into about four times that.
"""
import sys

import numpy as np
from scipy.stats import norm

rng = np.random.default_rng(0)
def wilson(k, n, z=1.96):
    p = k / n; c = (p + z * z / (2 * n)) / (1 + z * z / n); h = z / (1 + z * z / n) * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)); return c - h, c + h
lo, hi = wilson(7, 10); print(f"7 of 10: 95% interval {lo:.0%} to {hi:.0%}; 70 of 100: {wilson(70, 100)[0]:.0%} to {wilson(70, 100)[1]:.0%}")
a, b = rng.binomial(10, 0.7, 200000), rng.binomial(10, 0.5, 200000); wrong = np.mean(a <= b); print(f"ten trials each: the 70% policy ties or loses to the 50% one {wrong:.0%} of the time (loses {np.mean(a < b):.0%})")
def pvalue(x, y, n): p = (x + y) / (2 * n); se = np.sqrt(np.maximum(2 * p * (1 - p) / n, 1e-12)); return 2 * norm.sf(np.abs(x - y) / n / se)
def power(n, p, q, reps=40000): return np.mean(pvalue(rng.binomial(n, p, reps), rng.binomial(n, q, reps), n) < 0.05)
need = {(p, q): next(n for n in range(10, 4000, 1 if p - q > 0.15 else 20) if power(n, p, q) >= 0.8) for p, q in ((0.9, 0.5), (0.7, 0.5), (0.7, 0.6), (0.95, 0.9))}
print("trials for each policy, for 80% power at the 5% level:", {f"{p:.0%} v {q:.0%}": n for (p, q), n in need.items()})
X, Y = (np.cumsum(rng.random((20000, 100)) < 0.6, 1) for _ in range(2)); looks = np.arange(5, 101, 5); P = np.array([pvalue(X[:, n - 1], Y[:, n - 1], n) for n in looks])
once, peek = np.mean(P[-1] < 0.05), np.mean((P[1:] < 0.05).any(0)); print(f"two identical policies, 100 trials: called different {once:.1%} of the time if tested once, {peek:.0%} if tested every five trials from ten and stopped at the first p < 0.05")
ok = abs(lo - 0.40) < 0.01 and abs(hi - 0.89) < 0.01 and 0.2 < wrong < 0.3 and 85 < need[0.7, 0.5] < 102 and once < 0.065 and peek > 3 * once
print("PASS" if ok else "FAIL"); sys.exit(not ok)
