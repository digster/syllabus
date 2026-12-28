# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""AI-02 M06 — gradient descent and Newton's method as the condition number grows.

Checks: gradient descent's iteration count rises roughly in proportion to the condition
number and Newton's does not.
"""
import sys

import numpy as np

rng = np.random.default_rng(0); counts = []
for kappa in (1, 10, 100, 1000, 10_000):
    Q = np.linalg.qr(rng.normal(size=(10, 10)))[0]; H = Q @ np.diag(np.geomspace(1, kappa, 10)) @ Q.T; b = rng.normal(size=10); star = np.linalg.solve(H, b)
    x, n = np.zeros(10), 0
    while np.linalg.norm(x - star) > 1e-6 * np.linalg.norm(star) and n < 10 ** 6: x = x - (H @ x - b) / kappa; n += 1
    y, m = np.zeros(10), 0                                       # a cubic term, so that Newton needs more than one step
    while np.linalg.norm(H @ y + 0.1 * y ** 3 - b) > 1e-9 and m < 100: y = y - np.linalg.solve(H + np.diag(0.3 * y ** 2), H @ y + 0.1 * y ** 3 - b); m += 1
    counts.append((n, m)); print(f"condition number {kappa:6}: gradient descent {n:7} steps, Newton {m}")
ok = counts[-1][0] > 25 * counts[2][0] and max(m for _, m in counts) <= 8

print("PASS" if ok else "FAIL")
sys.exit(not ok)
