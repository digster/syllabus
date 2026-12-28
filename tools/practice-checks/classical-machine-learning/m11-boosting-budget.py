# /// script
# requires-python = ">=3.10"
# dependencies = ["scikit-learn", "xgboost", "numpy"]
# ///
"""AI-02 M11 — how much of boosting's lead over a forest comes from tuning.

On a table that ships with scikit-learn's generator (Friedman's function with irrelevant
columns and interactions), a default forest, default boosting and boosting after a random
search. Checks: smaller learning rates need more rounds for the same validation loss, and
reports the share of the final advantage that tuning supplied.
"""
import sys

import numpy as np
import xgboost as xgb
from sklearn.datasets import make_friedman1
from sklearn.ensemble import RandomForestRegressor

X, y = make_friedman1(4500, 20, noise=1.0, random_state=0); tr, va, te = slice(0, 2000), slice(2000, 3000), slice(3000, None); mse = lambda m, s: float(np.mean((m.predict(X[s]) - y[s]) ** 2))
def boost(**k): return xgb.XGBRegressor(n_estimators=1500, early_stopping_rounds=40, n_jobs=1, random_state=0, **k).fit(X[tr], y[tr], eval_set=[(X[va], y[va])], verbose=False)
forest = RandomForestRegressor(300, random_state=0, n_jobs=1).fit(X[tr], y[tr]); plain = xgb.XGBRegressor(n_jobs=1, random_state=0).fit(X[tr], y[tr]); rounds = {}
for lr in (0.3, 0.1, 0.03): m = boost(learning_rate=lr, max_depth=4); rounds[lr] = (m.best_iteration + 1, m.best_score); print(f"learning rate {lr}: best validation error {m.best_score:.3f} after {m.best_iteration + 1} rounds")
rng = np.random.default_rng(0); best = min((boost(learning_rate=10 ** rng.uniform(-2, -0.5), max_depth=int(rng.integers(2, 8)), subsample=rng.uniform(0.5, 1), colsample_bytree=rng.uniform(0.4, 1), reg_lambda=10 ** rng.uniform(-1, 1.5)) for _ in range(25)), key=lambda m: m.best_score)
f, p, t = mse(forest, te), mse(plain, te), mse(best, te); print(f"test error: forest {f:.3f}, boosting with defaults {p:.3f}, tuned with 25 trials {t:.3f} (noise alone is 1.0)"); print(f"tuning supplied {(p - t) / (f - t):.0%} of the advantage over the forest")
r = [v[0] for v in rounds.values()]; ok = r[0] < r[1] < r[2] and t < p < f

print("PASS" if ok else "FAIL")
sys.exit(not ok)
