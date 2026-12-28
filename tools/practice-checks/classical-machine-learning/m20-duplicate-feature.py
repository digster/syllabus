# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scikit-learn", "xgboost", "lightgbm", "shap"]
# ///
"""AI-02 M20 — SHAP values when a column is duplicated.

Checks: with XGBoost's and LightGBM's defaults the copy gets exactly zero and nothing
splits; scikit-learn's exact-greedy boosting shares the credit between the copies; with
column subsampling XGBoost shares it too, but the predictions move slightly as well.
"""
import sys
import warnings

import lightgbm
import numpy as np
import shap
import xgboost
from sklearn.ensemble import GradientBoostingRegressor

warnings.filterwarnings("ignore")
rng, n = np.random.default_rng(0), 4000
z = rng.normal(size=n)
a, b = z + 0.3 * rng.normal(size=n), z + 0.3 * rng.normal(size=n)
y = a + 0.5 * b + np.sin(2 * a) + 0.2 * rng.normal(size=n)
X, D = np.c_[a, b], np.c_[a, b, a]                                      # D repeats the first column
size = lambda m, A: np.abs(shap.TreeExplainer(m).shap_values(A)).mean(0)
makers = {"XGBoost defaults": lambda: xgboost.XGBRegressor(n_estimators=200, n_jobs=1), "LightGBM defaults": lambda: lightgbm.LGBMRegressor(verbose=-1, n_jobs=1),
          "XGBoost colsample 0.5": lambda: xgboost.XGBRegressor(n_estimators=200, colsample_bytree=0.5, n_jobs=1), "scikit-learn boosting": lambda: GradientBoostingRegressor(random_state=0)}
out = {}
for name, make in makers.items():
    before, after = make().fit(X, y), make().fit(D, y)
    moved = np.abs(before.predict(X) - after.predict(D)).max()
    out[name] = (size(before, X), size(after, D), moved)
    print(f"{name:22} before {out[name][0].round(2)}  after (a, b, copy of a) {out[name][1].round(2)}  largest change in a prediction {moved:.3f}")
ok = all(out[k][1][2] == 0 and out[k][2] < 1e-6 for k in ("XGBoost defaults", "LightGBM defaults"))
ok &= out["scikit-learn boosting"][1][2] > 0.3 and out["scikit-learn boosting"][2] < 1e-6 and out["XGBoost colsample 0.5"][1][2] > 0.3 and out["XGBoost colsample 0.5"][2] > 1e-3

print("PASS" if ok else "FAIL")
sys.exit(not ok)
