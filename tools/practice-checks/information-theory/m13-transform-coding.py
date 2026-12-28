# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy", "scikit-learn", "pillow"]
# ///
"""MA-01 M13 — transform coding against the Gaussian rate-distortion curve.

Checks: the measured curve of a photograph coded with an 8x8 DCT falls below the
Gaussian R(D) computed from its coefficient variances, because a Gaussian is the
hardest source of a given variance; for a synthetic Gaussian source with the same
variances the measured curve sits above it, by about a quarter of a bit per active
coefficient at fine steps.
"""
import sys

import numpy as np
from scipy.fft import dctn
from sklearn.datasets import load_sample_images

def gaussian_rate(var, D):
    lo, hi = 0.0, var.max()                                      # reverse water-filling by bisection on the water level
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if np.minimum(mid, var).mean() < D else (lo, mid)
    return np.maximum(0, 0.5 * np.log2(var / np.maximum(mid, 1e-12))).mean()
def curve(C):
    out = []
    for step in (4, 8, 16, 32, 64, 128):
        q = np.round(C / step); D = ((q * step - C) ** 2).mean(); rate = 0.0
        for j in range(64):                                      # an ideal entropy coder per frequency
            p = np.unique(q[:, j], return_counts=True)[1] / len(q); rate -= (p * np.log2(p)).sum() / 64
        out.append((step, D, rate, gaussian_rate(C.var(0), D)))
    return out
ok, rng = True, np.random.default_rng(0)
for name, image in zip(("china", "flower"), load_sample_images().images):
    g = image.mean(2)[:424, :640] - 128.0
    C = dctn(g.reshape(53, 8, 80, 8).transpose(0, 2, 1, 3).reshape(-1, 8, 8), axes=(1, 2), norm="ortho").reshape(-1, 64)
    for label, source, sign in (("photograph", C, 1), ("Gaussian, same variances", rng.normal(size=(100_000, 64)) * C.std(0), -1)):
        rows = curve(source)
        print(f"{name}, {label}: " + "  ".join(f"step {s}: {r:.2f} vs {b:.2f}" for s, _, r, b in rows))
        ok &= all(sign * (b - r) > 0 for *_, r, b in rows)

print("PASS" if ok else "FAIL")
sys.exit(not ok)
