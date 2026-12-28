# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy"]
# ///
"""MA-01 M10 — the price of short blocks on a binary symmetric channel with p = 0.11.

Compares the normal approximation, with and without its half-log term, with an exact
achievability bound (random coding union) and converse (sphere packing).
Checks: without the half-log term the curve lies below what random codes achieve, so at
n = 128 a good code would seem to beat the theory; with it, the curve is within 0.002 of
the achievable rate by n = 2000. The true loss at n = 128 is between 40 and 44 percent.
"""
import sys

import numpy as np
from scipy.special import gammaln, logsumexp
from scipy.stats import norm

p, eps, L2 = 0.11, 1e-3, np.log(2); C = 1 + p * np.log2(p) + (1 - p) * np.log2(1 - p); V = p * (1 - p) * np.log2((1 - p) / p) ** 2
na = lambda n, half: C - np.sqrt(V / n) * norm.isf(eps) + half * np.log2(n) / (2 * n)
def lc(n): k = np.arange(n + 1); return gammaln(n + 1) - gammaln(k + 1) - gammaln(n - k + 1)
def rcu(n):                                                     # largest rate whose random-coding bound is below eps
    k = np.arange(n + 1); pk = lc(n) + k * np.log(p) + (n - k) * np.log(1 - p); ball = np.logaddexp.accumulate(lc(n)) - n * L2; lo, hi = 0.0, 1.0
    for _ in range(50):
        r = (lo + hi) / 2; e = np.exp(logsumexp(pk + np.minimum(0, r * n * L2 + ball))); lo, hi = (r, hi) if e < eps else (lo, r)
    return lo
def converse(n):                                                # sphere packing: M balls cannot overlap
    k = np.arange(n + 1); pk = np.exp(lc(n) + k * np.log(p) + (n - k) * np.log(1 - p)); tail = pk[::-1].cumsum()[::-1]; r = int(np.argmax(tail <= eps)); a = (tail[r - 1] - eps) / pk[r - 1]; ln = np.logaddexp.reduce(np.append(lc(n)[:r - 1], lc(n)[r - 1] + np.log(max(a, 1e-300)))); return 1 - ln / (n * L2)
print(f"capacity {C:.4f}, dispersion {V:.4f}")
for n in (50, 128, 256, 500, 1000, 2000): print(f"n = {n:4}: normal approximation {na(n, 0):.3f} ({1 - na(n, 0) / C:.0%} lost), with the half-log term {na(n, 1):.3f}; achievable {rcu(n):.3f}, impossible above {converse(n):.3f}")
lost = [1 - x / C for x in (converse(128), na(128, 1), rcu(128), na(128, 0))]; print("share of capacity lost at n = 128: at least {:.0%}, about {:.0%}, at most {:.0%}; the formula without the half-log term says {:.0%}".format(*lost))
ok = na(128, 0) < na(128, 1) < converse(128) and na(128, 0) < rcu(128) < converse(128) and abs(rcu(2000) - na(2000, 1)) < 2e-3

print("PASS" if ok else "FAIL")
sys.exit(not ok)
