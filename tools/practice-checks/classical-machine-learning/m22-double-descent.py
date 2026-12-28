# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""AI-02 M22 — double descent in random-features regression, and its disappearance.

Checks: minimum-norm test error peaks where features equal samples, comes down again
past it, and tuned ridge removes the peak.
"""
import sys

import numpy as np

rng, n, d = np.random.default_rng(0), 200, 30
w = rng.normal(size=d) / d ** 0.5
ratios, plain, ridge = [0.1, 0.3, 0.5, 0.8, 0.95, 1.0, 1.05, 1.25, 2, 5, 20], [], []
for r in ratios:
    p, a, b = int(r * n), [], []
    for _ in range(15):
        X, T = rng.normal(size=(n, d)), rng.normal(size=(1000, d))
        y, W = X @ w + 0.5 * rng.normal(size=n), rng.normal(size=(d, p)) / d ** 0.5
        F, G = np.maximum(X @ W, 0) / p ** 0.5, np.maximum(T @ W, 0) / p ** 0.5
        a.append(((G @ np.linalg.pinv(F) @ y - T @ w) ** 2).mean())
        U, s, V = np.linalg.svd(F, full_matrices=False)
        b.append(min(((G @ (V.T @ (s / (s ** 2 + l) * (U.T @ y))) - T @ w) ** 2).mean() for l in np.logspace(-6, 2, 30)))   # tuned on test: a floor, not an estimate
    plain.append(np.median(a)); ridge.append(np.median(b))
    print(f"features/samples {r:5}: minimum-norm error {plain[-1]:8.3f}   best ridge {ridge[-1]:.3f}")
ok = ratios[int(np.argmax(plain))] in (0.95, 1.0, 1.05) and plain[-1] < plain[5] / 5 and max(ridge) == ridge[0]

print("PASS" if ok else "FAIL")
sys.exit(not ok)
