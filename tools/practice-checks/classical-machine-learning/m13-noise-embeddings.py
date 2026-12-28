# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scikit-learn", "umap-learn"]
# ///
"""AI-02 M13 — t-SNE and UMAP on a single 50-dimensional Gaussian.

Checks: at ordinary settings (perplexity 30, 15 neighbours) the picture is one cloud,
which is correct; at perplexity 2 the same data breaks into many separate clumps.
About a minute.
"""
import sys

import numpy as np
from sklearn.cluster import DBSCAN
from sklearn.manifold import TSNE
from sklearn.neighbors import NearestNeighbors
from umap import UMAP

X = np.random.default_rng(1).normal(size=(1000, 50))
def clumps(E):
    """Groups separated by more than about twice the typical spacing: how many, and the biggest one's share."""
    spacing = np.median(NearestNeighbors(n_neighbors=5).fit(E).kneighbors(E)[0][:, 4])
    labels = DBSCAN(eps=2 * spacing, min_samples=5).fit_predict(E)
    return labels.max() + 1, np.bincount(labels[labels >= 0]).max() / len(E)
found = {f"t-SNE perplexity {p}": clumps(TSNE(perplexity=p, random_state=0).fit_transform(X)) for p in (2, 5, 30, 100)}
found |= {f"UMAP {k} neighbours": clumps(UMAP(n_neighbors=k, random_state=0).fit_transform(X)) for k in (5, 15, 50)}
for name, (n, share) in found.items():
    print(f"{name:22} {n:3} separate clumps, the biggest holding {share:.0%} of the points")
ok = found["t-SNE perplexity 2"][1] < 0.5 and all(share > 0.8 for name, (_, share) in found.items() if name != "t-SNE perplexity 2")

print("PASS" if ok else "FAIL")
sys.exit(not ok)
