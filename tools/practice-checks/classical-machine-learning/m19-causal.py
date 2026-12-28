# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scikit-learn"]
# ///
"""AI-02 M19 — the best predictor against the right effect.

Checks: with a confounder the naive estimate is wrong, adjustment and inverse
probability weighting recover the simulated effect, and adding a collider improves the
prediction while making the effect estimate worse than having ignored everything.
"""
import sys

import numpy as np
from sklearn.linear_model import LinearRegression, LogisticRegression

rng, n = np.random.default_rng(0), 50_000
C = rng.normal(size=n); T = (rng.random(n) < 1 / (1 + np.exp(-1.5 * C))).astype(float); Y = 1.0 * T + 2.0 * C + rng.normal(size=n); K = 1.0 * T + 1.0 * Y + 0.5 * rng.normal(size=n)
fit = lambda *c: LinearRegression().fit(np.column_stack(c), Y)
e = LogisticRegression().fit(C[:, None], T).predict_proba(C[:, None])[:, 1]; w = T / e + (1 - T) / (1 - e)
effect = {"naive": fit(T).coef_[0], "adjusted for C": fit(T, C).coef_[0], "weighted": np.average(Y[T == 1], weights=w[T == 1]) - np.average(Y[T == 0], weights=w[T == 0]), "adjusted for C and the collider": fit(T, C, K).coef_[0]}
r2 = {"adjusted for C": fit(T, C).score(np.c_[T, C], Y), "adjusted for C and the collider": fit(T, C, K).score(np.c_[T, C, K], Y)}
for k, v in effect.items(): print(f"{k:32} effect {v:+.2f} (truth +1.00)" + (f", R^2 {r2[k]:.3f}" if k in r2 else ""))
ok = abs(effect["adjusted for C"] - 1) < 0.05 and abs(effect["weighted"] - 1) < 0.15 and abs(effect["naive"] - 1) > 0.5 and r2["adjusted for C and the collider"] > r2["adjusted for C"] and effect["adjusted for C and the collider"] < 0.5

print("PASS" if ok else "FAIL")
sys.exit(not ok)
