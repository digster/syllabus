# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scikit-learn"]
# ///
"""AI-02 M05 — what Platt scaling and isotonic regression change.

Checks: Platt scaling leaves AUC exactly alone and isotonic moves it by less than
0.01; Brier score improves clearly for the over-fitted boosted trees and the SVM and
hardly at all for a model that was calibrated to begin with.
"""
import sys

import numpy as np
from sklearn.datasets import make_classification
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.isotonic import IsotonicRegression
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import brier_score_loss, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC

X, y = make_classification(9000, 20, n_informative=6, n_redundant=4, weights=[0.85], flip_y=0.05, class_sep=0.8, random_state=0)
Xa, Xt, ya, yt = train_test_split(X, y, test_size=4000, stratify=y, random_state=0)
Xf, Xc, yf, yc = train_test_split(Xa, ya, test_size=2000, stratify=ya, random_state=0)
models = {
    "logistic regression": LogisticRegression(max_iter=2000), "random forest": RandomForestClassifier(300, n_jobs=2, random_state=0),
    "boosting, shallow and short": GradientBoostingClassifier(n_estimators=100, max_depth=2, random_state=0),
    "boosting, deep and long": GradientBoostingClassifier(n_estimators=400, max_depth=6, random_state=0), "SVM (margin)": SVC(),
}
gain, ok = {}, True
for name, model in models.items():
    model.fit(Xf, yf)
    margin = hasattr(model, "decision_function") and "SVM" in name
    score = (lambda A: model.decision_function(A)) if margin else (lambda A: model.predict_proba(A)[:, 1])
    sc, st = score(Xc), score(Xt)
    raw = 1 / (1 + np.exp(-st)) if margin else st                       # an SVM margin is not a probability; squash it
    link = lambda s: s if margin else np.log(np.clip(s, 1e-6, 1 - 1e-6) / (1 - np.clip(s, 1e-6, 1 - 1e-6)))
    platt = LogisticRegression(C=1e6).fit(link(sc)[:, None], yc).predict_proba(link(st)[:, None])[:, 1]
    iso = IsotonicRegression(out_of_bounds="clip").fit(sc, yc).predict(st)
    auc = [roc_auc_score(yt, p) for p in (st, platt, iso)]
    brier = [brier_score_loss(yt, p) for p in (raw, platt, iso)]
    gain[name] = 1 - min(brier[1:]) / brier[0]
    print(f"{name:28} AUC raw/Platt/isotonic {auc[0]:.4f} {auc[1]:.4f} {auc[2]:.4f}   Brier {brier[0]:.4f} {brier[1]:.4f} {brier[2]:.4f}")
    ok &= abs(auc[1] - auc[0]) < 2e-3 and abs(auc[2] - auc[0]) < 0.01
print("Brier improvement:", {k: f"{v:.1%}" for k, v in gain.items()})
ok &= gain["boosting, deep and long"] > 0.02 and gain["SVM (margin)"] > 0.02 and gain["logistic regression"] < 0.02

print("PASS" if ok else "FAIL")
sys.exit(not ok)
