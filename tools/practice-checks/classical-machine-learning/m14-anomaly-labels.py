# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scikit-learn"]
# ///
"""AI-02 M14 — choosing a detector against labelling a handful of anomalies.

Checks: with a handful of labels a supervised model beats the best unsupervised
detector on precision among the top 100 when the anomalies share a pattern, and loses
to it when they do not, so the question is empirical and worth the exercise.
"""
import sys

import numpy as np
from sklearn.ensemble import IsolationForest, RandomForestClassifier
from sklearn.decomposition import PCA
from sklearn.neighbors import LocalOutlierFactor
from sklearn.svm import OneClassSVM

rng, N = np.random.default_rng(0), 6000
def scene(clustered):
    X = rng.normal(size=(N, 10)) @ np.linalg.qr(rng.normal(size=(10, 10)))[0] * np.linspace(1.5, 0.4, 10); k = 200
    if clustered: A = X[:k] + np.r_[np.zeros(7), 1.4, 1.4, 0] + 0
    else: A = X[:k] + rng.choice([-1, 1], (k, 10)) * (rng.random((k, 10)) < 0.2) * 2.2
    return np.r_[X[k:], A], np.r_[np.zeros(N - k), np.ones(k)].astype(int)
top = lambda score, y: y[np.argsort(-score)[:100]].mean()
res = {}
for name in ("share a pattern", "differ from each other"):
    X, y = scene(name == "share a pattern"); p = PCA(5).fit(X)
    s = {"isolation forest": -IsolationForest(random_state=0).fit(X).score_samples(X), "LOF": -LocalOutlierFactor(20).fit(X).negative_outlier_factor_, "one-class SVM": -OneClassSVM(nu=0.05).fit(X).decision_function(X), "PCA residual": ((X - p.inverse_transform(p.transform(X))) ** 2).sum(1)}
    un = {k: top(v, y) for k, v in s.items()}; sup = []
    for r in range(10):
        lab = np.r_[rng.choice(np.flatnonzero(y == 0), 200, False), rng.choice(np.flatnonzero(y), 10, False)]; rest = np.setdiff1d(np.arange(N), lab)
        sup.append(top(RandomForestClassifier(300, n_jobs=2, random_state=r).fit(X[lab], y[lab]).predict_proba(X[rest])[:, 1], y[rest]))
    res[name] = (max(un.values()), min(un.values()), np.mean(sup)); print(f"anomalies that {name}: precision at 100 {({k: round(float(v), 2) for k, v in un.items()})}, with ten labels {np.mean(sup):.2f}")
a, b = res["share a pattern"], res["differ from each other"]
ok = a[2] > a[0] and b[2] < b[0]

print("PASS" if ok else "FAIL")
sys.exit(not ok)
