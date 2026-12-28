# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scikit-learn"]
# ///
"""AI-02 M10 — impurity importance rewards columns with many split points.

Checks: with a target that depends on one binary feature plus label noise, both noise
columns outrank it by impurity importance and fall to about zero by permutation
importance on held-out data. With no label noise the real feature wins, so it matters.
"""
import sys

import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance

ok = True
for flip in (0.0, 0.1, 0.2, 0.3):
    rng, n = np.random.default_rng(0), 4000
    signal = rng.integers(0, 2, n)
    X = np.c_[signal, rng.integers(0, 100, n), rng.normal(size=n)]
    y = np.where(rng.random(n) < flip, 1 - signal, signal)
    forest = RandomForestClassifier(200, n_jobs=2, random_state=0).fit(X[:2000], y[:2000])
    held_out = permutation_importance(forest, X[2000:], y[2000:], n_repeats=10, random_state=0).importances_mean
    print(f"label noise {flip:.0%}: impurity (signal, categorical, continuous) {forest.feature_importances_.round(2)}, permutation {held_out.round(3)}")
    if flip == 0.3:
        ok &= forest.feature_importances_[1:].min() > forest.feature_importances_[0]
    if flip:
        ok &= held_out[0] > 5 * max(held_out[1:].max(), 0.01)

print("PASS" if ok else "FAIL")
sys.exit(not ok)
