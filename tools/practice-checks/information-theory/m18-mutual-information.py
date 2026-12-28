# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy"]
# ///
"""MA-01 M18 — four estimators of one mutual information.

Checks: on 500 samples of a Gaussian pair with correlation 0.6, ten bins land near the
truth by luck of the bin count, fifty bins are several times too high, and KSG is close
at k = 3 and k = 10; under independence, binning reports large values that only a
permutation test shows to be nothing.
"""
import sys

import numpy as np
from scipy.spatial import cKDTree
from scipy.special import digamma

rng, n = np.random.default_rng(0), 500
def binned(x, y, k):
    p = np.histogram2d(x, y, k)[0] / len(x); a, b = p.sum(1, keepdims=True), p.sum(0, keepdims=True); m = p > 0
    return (p[m] * np.log((p / np.where(a * b > 0, a * b, 1))[m])).sum()
def ksg(x, y, k):
    e = cKDTree(np.c_[x, y]).query(np.c_[x, y], k + 1, p=np.inf)[0][:, k] - 1e-12
    count = lambda v: np.searchsorted(np.sort(v), v + e, "right") - np.searchsorted(np.sort(v), v - e, "left") - 1
    return digamma(k) + digamma(len(x)) - (digamma(count(x) + 1) + digamma(count(y) + 1)).mean()
methods = {"10 bins": lambda x, y: binned(x, y, 10), "50 bins": lambda x, y: binned(x, y, 50), "KSG k=3": lambda x, y: ksg(x, y, 3), "KSG k=10": lambda x, y: ksg(x, y, 10)}
def draw(rho): x = rng.normal(size=n); return x, rho * x + (1 - rho ** 2) ** 0.5 * rng.normal(size=n)
truth, res = -0.5 * np.log(1 - 0.36), {}
for name, f in methods.items():
    est, null = np.mean([f(*draw(0.6)) for _ in range(30)]), np.mean([f(*draw(0.0)) for _ in range(30)])
    false = 0
    for _ in range(20):
        x, y = draw(0.0); false += f(x, y) > np.quantile([f(x, rng.permutation(y)) for _ in range(100)], 0.95)
    res[name] = (est, null); print(f"{name:9} rho 0.6: {est:.3f} (truth {truth:.3f})   rho 0: {null:.3f} (truth 0)   permutation test false positives {false / 20:.0%}")
ok = res["50 bins"][0] > 3 * truth and res["50 bins"][1] > 3 * truth and all(abs(res[k][0] - truth) < 0.05 for k in ("KSG k=3", "KSG k=10")) and res["10 bins"][1] > 0.05

print("PASS" if ok else "FAIL")
sys.exit(not ok)
