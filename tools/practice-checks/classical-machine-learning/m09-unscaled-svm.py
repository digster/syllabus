# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scikit-learn"]
# ///
"""AI-02 M09 — an RBF SVM when one feature is multiplied by 1,000.

Checks what "collapse" looks like. With gamma chosen from the data's variance the
boundary depends only on the large feature; with gamma left at its old value every
point becomes its own island and accuracy falls to about chance.
"""
import sys

import numpy as np
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC

X, y = make_moons(600, noise=0.2, random_state=0)
Xa, Xt, ya, yt = train_test_split(X, y, random_state=0)
big = np.array([1000.0, 1.0])
def sensitivity(model, A, col):                                         # share of predictions changed by shuffling one column
    B = A.copy(); B[:, col] = np.random.default_rng(0).permutation(B[:, col])
    return np.mean(model.predict(A) != model.predict(B))
base = SVC(gamma=1.0).fit(Xa, ya)
fixed = SVC(gamma=1.0).fit(Xa * big, ya)
scaled = SVC(gamma="scale").fit(Xa * big, ya)
for name, m, k in (("standard units", base, 1), ("x1000, gamma kept at 1", fixed, big), ("x1000, gamma='scale'", scaled, big)):
    print(f"{name:24} accuracy {m.score(Xt * k, yt):.3f}  support vectors {m.n_support_.sum():3}  changed by shuffling feature 1: {sensitivity(m, Xt * k, 0):.2f}, feature 2: {sensitivity(m, Xt * k, 1):.2f}")
ok = base.score(Xt, yt) > 0.88 and fixed.score(Xt * big, yt) < 0.75 and sensitivity(scaled, Xt * big, 1) == 0 and scaled.score(Xt * big, yt) < 0.9

print("PASS" if ok else "FAIL")
sys.exit(not ok)
