# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy"]
# ///
"""AI-03 M19 — logistic regression drifting towards the maximum margin.

Checks: with no regularisation the direction found by gradient descent approaches the
maximum-margin one, and does so very slowly: the angle is still several degrees
after a million steps. With an intercept learned like any other weight the limit is the
maximum margin in that larger space, a few degrees from the ordinary SVM's line.
"""
import sys

import numpy as np
from scipy.optimize import nnls

rng = np.random.default_rng(4); X = np.r_[rng.normal(size=(30, 2)) * 0.6 + [2, 2], rng.normal(size=(30, 2)) * [1.0, 0.3] + [-1.5, -2]]; y = np.r_[np.ones(30), -np.ones(30)]
Z = np.c_[X, np.ones(60)] * y[:, None]
def hard_margin(M):                                             # shortest v with M v >= 1, by its dual
    r = nnls(np.vstack([M.T, np.ones(len(M))]), np.r_[np.zeros(M.shape[1]), 1])[0]; v = M.T @ r; return v / np.linalg.norm(v)
def solve(M, rate):
    best, w, out = hard_margin(M), np.zeros(M.shape[1]), {}
    for t in range(1, 1_000_001):
        w += rate * (M / (1 + np.exp(M @ w))[:, None]).mean(0)
        if t in (100, 1000, 10_000, 100_000, 1_000_000): out[t] = np.degrees(np.arccos(np.clip(w @ best / np.linalg.norm(w), -1, 1)))
    return out, w, best
angles, w, best = solve(Z, 0.5)
for t, v in angles.items(): print(f"step {t:9,}: {v:.2f} degrees from the maximum-margin direction in the space the model works in")
geometric = max((np.array([np.cos(t), np.sin(t)]) for t in np.linspace(-np.pi, np.pi, 3601)), key=lambda d: (X[y > 0] @ d).min() - (X[y < 0] @ d).max())
gap = np.degrees(np.arccos(np.clip(best[:2] @ geometric / np.linalg.norm(best[:2]), -1, 1))); print(f"that direction is {gap:.2f} degrees from the usual SVM's, because the intercept counts as a weight here")
ok = angles[1_000_000] < angles[10_000] < angles[1000] < angles[100] and angles[1_000_000] > 1 and gap > 1

print("PASS" if ok else "FAIL")
sys.exit(not ok)
