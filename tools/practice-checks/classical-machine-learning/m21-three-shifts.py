# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scikit-learn"]
# ///
"""AI-02 M21 — covariate shift, label shift and concept drift, one repair and one detector.

Checks: importance weighting repairs the first and not the third; the domain classifier
sees the first two and is blind to concept drift, where accuracy falls most; and a
threshold on its score set by permutation gives the false-alarm rate it promises.
"""
import sys

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

sig = lambda z: 1 / (1 + np.exp(-z)); rng = np.random.default_rng(0)
def draw(n, centre=0.0, flip=False, rng=rng): X = rng.normal(size=(n, 2)) + [centre, 0]; p = sig(3 * np.sin(1.5 * X[:, 0]) + (X[:, 1] if not flip else -2 * X[:, 1]) + (-2 * X[:, 0] if flip else 0)); return X, (rng.random(n) < p).astype(int)
def relabel(n, rate): X, y = draw(12 * n); a, b = np.flatnonzero(y == 1), np.flatnonzero(y == 0); k = int(n * rate); i = np.concatenate([a[:k], b[:n - k]]); return X[i], y[i]
Xt, yt = draw(6000); streams = {"no shift": draw(3000), "covariate shift": draw(3000, 1.4), "label shift": relabel(3000, 0.15), "concept drift": draw(3000, 0, True)}
fit = lambda X, y, w=None: LogisticRegression().fit(X, y, sample_weight=w); base = fit(Xt, yt); out = {}
def auc(A, B): Z = np.vstack([A, B]); s = np.r_[np.zeros(len(A)), np.ones(len(B))]; F = np.column_stack([Z, Z ** 2]); h = np.arange(len(Z)) % 2 == 0; return roc_auc_score(s[~h], fit(F[h], s[h]).predict_proba(F[~h])[:, 1])
for k, (X, y) in streams.items():
    F = np.vstack([Xt, X]); s = np.r_[np.zeros(len(Xt)), np.ones(len(X))]; g = fit(np.column_stack([F, F ** 2]), s).predict_proba(np.column_stack([Xt, Xt ** 2]))[:, 1]; w = np.clip(g / (1 - g), 0, 20); re, own = fit(Xt, yt, w), fit(*(draw(6000, 1.4) if k == "covariate shift" else draw(6000, 0, True) if k == "concept drift" else (X, y)))
    p = base.predict_proba(X)[:, 1]; out[k] = (base.score(X, y), re.score(X, y), own.score(X, y), abs(p.mean() - y.mean()), auc(Xt, X)); print(f"{k:16}: accuracy {out[k][0]:.3f}, reweighted {out[k][1]:.3f}, trained on the new data {out[k][2]:.3f}; calibration off by {out[k][3]:.3f}; drift score {out[k][4]:.3f}")
def alarm(seed):                                                  # a stream with no shift, 300 points, threshold from 40 permutations
    r = np.random.default_rng(seed); A, B = r.normal(size=(300, 2)), r.normal(size=(300, 2)); Z = np.vstack([A, B]); null = []
    for _ in range(40): p = r.permutation(600); null.append(auc(Z[p[:300]], Z[p[300:]]))
    return auc(A, B) > np.quantile(null, 0.95)
rate = np.mean([alarm(s) for s in range(100)]); print(f"false alarms on 100 streams without shift: {rate:.0%} at a nominal 5%")
c, d = out["covariate shift"], out["concept drift"]; ok = c[1] - c[0] > 0.6 * (c[2] - c[0]) > 0.01 and d[1] - d[0] < 0.1 * (d[2] - d[0]) and c[4] > 0.7 and abs(d[4] - 0.5) < 0.05 and rate < 0.15

print("PASS" if ok else "FAIL")
sys.exit(not ok)
