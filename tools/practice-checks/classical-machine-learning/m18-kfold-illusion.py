# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scikit-learn"]
# ///
"""AI-02 M18 — one boosting model on a seasonal series, scored two ways.

Checks: random k-fold reports a much smaller error than rolling-origin evaluation at the
horizon that matters, because neighbouring days leak into the training folds; and a
seasonal-naive or a drift-adjusted baseline stays within reach of the model.
"""
import sys

import numpy as np
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.model_selection import KFold

rng = np.random.default_rng(0); T, H = 1500, 28; t = np.arange(T); walk = np.cumsum(rng.normal(0, 0.6, T)); y = 100 + walk + 8 * np.sin(2 * np.pi * t / 7) + 5 * np.sin(2 * np.pi * t / 365) + rng.normal(0, 2, T)
def table(h):                                                    # features known h days ahead
    rows = np.arange(h + 35, T); return rows, np.column_stack([y[rows - h - k] for k in (0, 1, 2, 6, 13, 20, 27)] + [rows % 7, np.sin(2 * np.pi * rows / 365), np.cos(2 * np.pi * rows / 365), rows])
model = lambda: HistGradientBoostingRegressor(max_iter=200, learning_rate=0.05, random_state=0); mae = lambda a, b: float(np.mean(np.abs(a - b)))
rows, X = table(H); k = np.zeros(len(rows))
for a, b in KFold(5, shuffle=True, random_state=0).split(X): k[b] = model().fit(X[a], y[rows[a]]).predict(X[b])
fold = mae(k, y[rows]); E = {"boosting": [], "seasonal naive": [], "same weekday, last four weeks": []}
for origin in range(900, T - H, 56):
    a, b = rows + 0 < origin, (rows >= origin) & (rows < origin + H); f = model().fit(X[a], y[rows[a]]).predict(X[b]); z = rows[b]; last = origin - 7 + (z - origin) % 7; E["boosting"].append(mae(f, y[z])); E["seasonal naive"].append(mae(y[last], y[z])); E["same weekday, last four weeks"].append(mae(np.mean([y[last - 7 * j] for j in range(4)], 0), y[z]))
r = {k: np.mean(v) for k, v in E.items()}; print(f"boosting under shuffled five-fold {fold:.2f}, under rolling origin {r['boosting']:.2f}: the first understates the error by {1 - fold / r['boosting']:.0%}"); print("rolling origin, baselines:", {k: round(float(v), 2) for k, v in r.items() if k != "boosting"})
ok = fold < 0.75 * r["boosting"] and min(v for k, v in r.items() if k != "boosting") < 1.15 * r["boosting"]

print("PASS" if ok else "FAIL")
sys.exit(not ok)
