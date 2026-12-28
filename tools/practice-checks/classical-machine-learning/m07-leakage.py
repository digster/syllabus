# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scikit-learn"]
# ///
"""AI-02 M07 — which preprocessing leaks matter.

Checks: scaling and a variance threshold fitted on all the data move accuracy by less
than 0.02 either way, because neither sees the label; supervised selection on 5,000
noise features reports near-perfect accuracy on data with no signal; target encoding a
high-cardinality noise column does the same; both fall to chance inside a pipeline.
"""
import sys

import numpy as np
from sklearn.datasets import load_breast_cancer, load_wine, make_classification
from sklearn.feature_selection import SelectKBest, VarianceThreshold, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import RepeatedStratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler, TargetEncoder

model = lambda: LogisticRegression(max_iter=2000)
ok = True
sets = {"breast cancer": load_breast_cancer(return_X_y=True), "wine": load_wine(return_X_y=True),
        "150 rows, 200 columns": make_classification(150, 200, n_informative=5, random_state=0)}
for name, (X, y) in sets.items():
    cv, cut = RepeatedStratifiedKFold(n_splits=5, n_repeats=5, random_state=0), np.quantile(X.var(0), 0.3)
    leaked = cross_val_score(model(), StandardScaler().fit_transform(VarianceThreshold(cut).fit_transform(X)), y, cv=cv).mean()
    honest = cross_val_score(make_pipeline(VarianceThreshold(cut), StandardScaler(), model()), X, y, cv=cv).mean()
    print(f"unsupervised steps, {name}: leaked {leaked:.3f}, pipeline {honest:.3f}, inflation {leaked - honest:+.4f}")
    ok &= abs(leaked - honest) < 0.02
rng = np.random.default_rng(0)
X, y = rng.normal(size=(100, 5000)), rng.integers(0, 2, 100)
leaked = cross_val_score(model(), SelectKBest(f_classif, k=100).fit_transform(X, y), y, cv=5).mean()
honest = cross_val_score(make_pipeline(SelectKBest(f_classif, k=100), model()), X, y, cv=5).mean()
print(f"supervised selection on noise: leaked {leaked:.2f}, pipeline {honest:.2f}")
ok &= leaked > 0.9 and abs(honest - 0.5) < 0.12
city, y = rng.integers(0, 700, (2000, 1)), rng.integers(0, 2, 2000)     # about three rows per level, no signal
means = np.array([y[city[:, 0] == c].mean() if (city[:, 0] == c).any() else 0.5 for c in range(700)])
leaked = cross_val_score(model(), means[city], y, cv=5).mean()
honest = cross_val_score(make_pipeline(TargetEncoder(random_state=0), model()), city, y, cv=5).mean()
print(f"target encoding a noise column: leaked {leaked:.2f}, pipeline {honest:.2f}")
ok &= leaked > 0.65 and abs(honest - 0.5) < 0.05

print("PASS" if ok else "FAIL")
sys.exit(not ok)
