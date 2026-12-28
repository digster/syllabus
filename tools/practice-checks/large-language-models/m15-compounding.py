# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""AI-04 M15 — per-step success, end-to-end success, and when the product rule misleads.

Checks: with independent steps the end-to-end rate is the product; when tasks differ in
difficulty the product of the average step rates is too pessimistic; and letting the
agent notice and retry a failed step changes the curve far more than a small gain in
per-step success.
"""
import sys

import numpy as np

rng = np.random.default_rng(0); N, steps = 200_000, 8
def run(p, spread=0.0, notice=0.0, tries=2):
    q = rng.beta(p / spread, (1 - p) / spread, N)[:, None] if spread else np.full((N, 1), p); good = rng.random((N, steps)) < q
    for _ in range(tries): fix = ~good & (rng.random((N, steps)) < notice); good |= fix & (rng.random((N, steps)) < q)
    return good.mean(), good.all(1).mean()
a = run(0.9); b = run(0.9, 0.3); c = run(0.9, 0.0, 0.7); d = run(0.92)
for k, (s, e) in (("independent steps", a), ("easy and hard tasks", b), ("notices 70% of failures, retries", c), ("per-step rate two points higher", d)): print(f"{k:33}: {s:.1%} a step, {e:.1%} end to end, product rule says {s ** steps:.1%}")
print("fifty runs measure an end-to-end rate of 43% to within about", f"{1.96 * (0.43 * 0.57 / 50) ** 0.5:.0%} either way"); ok = abs(a[1] - 0.9 ** 8) < 0.01 and b[1] > b[0] ** steps + 0.1 and c[1] - a[1] > 2 * (d[1] - a[1])

print("PASS" if ok else "FAIL")
sys.exit(not ok)
