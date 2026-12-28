# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scikit-learn"]
# ///
"""AI-02 M12 — the best silhouette score can belong to the wrong clustering.

Checks: on two concentric circles some algorithm recovers the rings, and another that
cuts across them scores a higher silhouette.
"""
import sys

import numpy as np
from sklearn.cluster import DBSCAN, AgglomerativeClustering, KMeans, SpectralClustering
from sklearn.datasets import make_blobs, make_circles
from sklearn.metrics import adjusted_rand_score, silhouette_score
from sklearn.mixture import GaussianMixture

data = {"blobs": make_blobs(600, centers=3, random_state=3), "circles": make_circles(600, factor=0.4, noise=0.04, random_state=0),
        "uneven blobs": make_blobs([500, 80, 20], centers=[[0, 0], [6, 0], [6, 5]], cluster_std=[2.0, 0.5, 0.3], random_state=0)}
ok = False
for name, (X, y) in data.items():
    k = len(set(y)); cells = {}
    for alg, m in {"k-means": KMeans(k, n_init=10, random_state=0), "GMM": GaussianMixture(k, n_init=5, random_state=0), "Ward": AgglomerativeClustering(k),
                   "DBSCAN": DBSCAN(eps=0.2 if name == "circles" else 0.8), "spectral": SpectralClustering(k, affinity="nearest_neighbors", random_state=0)}.items():
        labels = m.fit_predict(X)
        cells[alg] = (silhouette_score(X, labels) if len(set(labels)) > 1 else -1, adjusted_rand_score(y, labels))
    print(name, {a: f"silhouette {s:.2f}, agreement {r:.2f}" for a, (s, r) in cells.items()})
    best, right = max(cells.values()), max(cells.values(), key=lambda c: c[1])
    ok |= right[1] > 0.9 and best[1] < 0.5

print("PASS" if ok else "FAIL")
sys.exit(not ok)
