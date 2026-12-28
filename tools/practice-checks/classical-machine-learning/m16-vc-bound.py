# /// script
# requires-python = ">=3.10"
# dependencies = ["scikit-learn", "numpy"]
# ///
"""AI-02 M16 — the VC bound for a linear classifier on real data, beside the measured gap.

Checks: by enumeration, thresholds shatter one point and never two, rectangles four and
never five; the bound on the gap between training and test error exceeds one, that is,
says nothing, at the sample size used; and it is tens of times the gap measured.
"""
import itertools
import math
import sys

import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression

def shattered(points, sets): return len({tuple(s(p) for p in points) for s in sets}) == 2 ** len(points)
thr = [lambda p, a=a: p > a for a in np.arange(-0.5, 6)]; grid = np.arange(-0.5, 5); rect = [lambda p, a=a, b=b, c=c, d=d: a < p[0] < b and c < p[1] < d for a, b in itertools.product(grid, grid) for c, d in itertools.product(grid, grid)]
one, two = shattered([1], thr), any(shattered(c, thr) for c in itertools.combinations(range(5), 2)); four = shattered([(2, 0), (0, 2), (4, 2), (2, 4)], rect); rng = np.random.default_rng(0); five = any(shattered([tuple(q) for q in rng.integers(0, 5, (5, 2))], rect) for _ in range(300)); print(f"thresholds shatter one point: {one}, two: {two}; rectangles shatter four points: {four}, five (300 random sets): {five}")
X, y = load_breast_cancer(return_X_y=True); X = (X - X.mean(0)) / X.std(0); gaps = []
for s in range(20): p = np.random.default_rng(s).permutation(len(y)); a, b = p[:400], p[400:]; m = LogisticRegression(max_iter=5000).fit(X[a], y[a]); gaps.append(m.score(X[a], y[a]) - m.score(X[b], y[b]))
n, d = 400, X.shape[1] + 1; bound = lambda n: math.sqrt(8 / n * (d * math.log(2 * math.e * n / d) + math.log(4 / 0.05))); need = next(k for k in (10 ** (i / 10) for i in range(20, 90)) if bound(k) < np.mean(gaps)); print(f"400 training points, VC dimension {d}: measured gap {np.mean(gaps):.3f}, bound {bound(n):.2f}, {bound(n) / np.mean(gaps):.0f} times larger; the bound would reach the measured gap at about {need:.0e} points")
ok = one and not two and four and not five and bound(n) > 1 and bound(n) > 20 * np.mean(gaps)

print("PASS" if ok else "FAIL")
sys.exit(not ok)
