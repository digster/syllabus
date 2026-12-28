# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scikit-learn"]
# ///
"""AI-02 M17 — four encodings of a high-cardinality column.

Checks: target encoding fitted on the whole training set looks best in
cross-validation and worst on the test set; out-of-fold and ordered encodings do not
invert. "Ordered" is the CatBoost statistic: each row sees only the rows before it.
"""
import sys

import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import KFold, cross_val_score
from sklearn.preprocessing import OneHotEncoder

rng, n, levels = np.random.default_rng(0), 4000, 1500
effect = rng.normal(0, 0.5, levels)
def draw():
    c, x = rng.integers(0, levels, n), rng.normal(size=(n, 2))
    return c, x, (rng.random(n) < 1 / (1 + np.exp(-(x[:, 0] + effect[c])))).astype(int)
(c, x, y), (ct, xt, yt) = draw(), draw()
prior, weight = y.mean(), 1.0
def table(c, y):
    n1, s = np.bincount(c, minlength=levels), np.bincount(c, y, minlength=levels)
    return (s + weight * prior) / (n1 + weight)
naive, oof, ordered = table(c, y)[c], np.zeros(n), np.zeros(n)
for a, b in KFold(5, shuffle=True, random_state=0).split(c):
    oof[b] = table(c[a], y[a])[c[b]]
count, total = np.zeros(levels), np.zeros(levels)
for i in rng.permutation(n):
    ordered[i] = (total[c[i]] + weight * prior) / (count[c[i]] + weight)
    count[c[i]] += 1; total[c[i]] += y[i]
hot = OneHotEncoder(handle_unknown="ignore", min_frequency=3, sparse_output=False).fit(c[:, None])
sets = {"one-hot": (hot.transform(c[:, None]), hot.transform(ct[:, None])), "naive target": (naive[:, None], table(c, y)[ct][:, None]),
        "out-of-fold target": (oof[:, None], table(c, y)[ct][:, None]), "ordered target": (ordered[:, None], table(c, y)[ct][:, None])}
score = {}
for name, (A, B) in sets.items():
    m = HistGradientBoostingClassifier(max_iter=100, random_state=0)
    cv = cross_val_score(m, np.c_[x, A], y, cv=5, scoring="roc_auc").mean()
    score[name] = (cv, roc_auc_score(yt, m.fit(np.c_[x, A], y).predict_proba(np.c_[xt, B])[:, 1]))
    print(f"{name:20} cross-validated AUC {score[name][0]:.3f}  test AUC {score[name][1]:.3f}")
ok = max(score, key=lambda k: score[k][0]) == "naive target" == min(score, key=lambda k: score[k][1])

print("PASS" if ok else "FAIL")
sys.exit(not ok)
