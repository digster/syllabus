# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scikit-learn"]
# ///
"""AI-02 M04 — ridge by SVD and lasso by coordinate descent, against scikit-learn.

Checks: both paths match the library to numerical precision; ridge splits the weight
evenly between two correlated predictors that matter equally; and the lasso drops one of
them, a different one from sample to sample, only when the two are almost the same column.
At a correlation of 0.89 it keeps both.
"""
import sys

import numpy as np
from sklearn.linear_model import Lasso, Ridge

def make(seed, eps=0.05): rng = np.random.default_rng(seed); X = rng.normal(size=(100, 8)); X[:, 1] = X[:, 0] + eps * rng.normal(size=100); y = 3 * X[:, 0] + 3 * X[:, 1] - 2 * X[:, 4] + rng.normal(size=100); X = (X - X.mean(0)) / X.std(0); return X, y - y.mean()
def ridge(X, y, lam): U, s, V = np.linalg.svd(X, full_matrices=False); return V.T @ (s / (s ** 2 + lam) * (U.T @ y))
def lasso(X, y, lam, tol=1e-13):                                 # minimises |y - Xb|^2 / 2n + lam |b|_1
    n, p = X.shape; b, r, sq = np.zeros(p), y.copy(), (X ** 2).sum(0) / n
    for _ in range(200_000):
        big = 0.0
        for j in range(p): old = b[j]; rho = X[:, j] @ r / n + sq[j] * old; b[j] = np.sign(rho) * max(abs(rho) - lam, 0) / sq[j]; r += X[:, j] * (old - b[j]); big = max(big, abs(b[j] - old))
        if big < tol: break
    return b
X, y = make(0); lams = np.logspace(-2, 0.5, 8); e1 = max(abs(ridge(X, y, l * 100) - Ridge(alpha=l * 100, fit_intercept=False, tol=1e-12).fit(X, y).coef_).max() for l in lams); e2 = max(abs(lasso(X, y, l) - Lasso(alpha=l, fit_intercept=False, tol=1e-12, max_iter=10 ** 6).fit(X, y).coef_).max() for l in lams); print(f"largest difference from the library along the path: ridge {e1:.0e}, lasso {e2:.0e}")
T = {}
for eps in (0.5, 0.05, 0.005):
    keep, split = [], []
    for s in range(40): A, t = make(s, eps); keep.append(lasso(A, t, 0.5, 1e-9)[:2]); r = ridge(A, t, 50); split.append(r[0] / (r[0] + r[1]))
    keep = np.array(keep); one = np.mean((np.abs(keep) < 1e-6).any(1)); first = np.mean(keep[:, 0] > keep[:, 1]); T[eps] = one, first, min(split), max(split); print(f"correlation {1 / (1 + eps ** 2) ** 0.5:.5f}: the lasso drops one twin in {one:.0%} of 40 samples and favours the first in {first:.0%}; ridge gives the first between {min(split):.0%} and {max(split):.0%} of the weight")
ok = e1 < 1e-9 and e2 < 1e-6 and T[0.5][0] < 0.1 and T[0.005][0] > 0.7 and 0.2 < T[0.005][1] < 0.8 and T[0.005][2] > 0.45 and T[0.005][3] < 0.55

print("PASS" if ok else "FAIL")
sys.exit(not ok)
