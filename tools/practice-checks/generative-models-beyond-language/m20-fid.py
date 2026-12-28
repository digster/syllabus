# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""AI-05 M20 — how FID behaves when nothing about the model changes.

In a 64-dimensional feature space. Checks: two samples of the same distribution have a
large FID when small, shrinking as one over the sample size; a model that drops variety
and one that adds noise can be given the same FID; and precision and recall tell those
two apart at once.
"""
import sys

import numpy as np

rng = np.random.default_rng(0); d = 64; A = rng.normal(size=(d, d)) / d ** 0.5; draw = lambda n: rng.normal(size=(n, d)) @ A
def fid(x, y): a, b = np.cov(x.T), np.cov(y.T); w, v = np.linalg.eigh(a); r = v @ np.diag(np.sqrt(np.clip(w, 0, None))) @ v.T; return ((x.mean(0) - y.mean(0)) ** 2).sum() + np.trace(a) + np.trace(b) - 2 * np.sqrt(np.clip(np.linalg.eigvalsh(r @ b @ r), 0, None)).sum()
real = draw(50_000); size = {n: np.mean([fid(draw(n), real) for _ in range(4)]) for n in (500, 2000, 10_000, 50_000)}
for n, f in size.items(): print(f"same distribution, {n:6} samples: FID {f:.3f}")
def dist(a, b): return np.sqrt(np.maximum((a ** 2).sum(1)[:, None] + (b ** 2).sum(1)[None] - 2 * a @ b.T, 0))
def pr(x, y, k=5): rx, ry = np.sort(dist(x, x), 1)[:, k], np.sort(dist(y, y), 1)[:, k]; D = dist(x, y); return (D < ry[None]).any(1).mean(), (D < rx[:, None]).any(0).mean()
narrow = lambda n: 0.8 * draw(n); target = fid(narrow(20_000), real); lo, hi = 0.0, 2.0
for _ in range(20): m = (lo + hi) / 2; lo, hi = (m, hi) if fid(draw(20_000) + m * rng.normal(size=(20_000, d)), real) < target else (lo, m)
noisy = lambda n: draw(n) + lo * rng.normal(size=(n, d)); res = {k: (fid(f(20_000), real), *pr(f(2000), real[:2000])) for k, f in (("less varied", narrow), ("noisier", noisy))}
for k, (f, p, r) in res.items(): print(f"{k:12}: FID {f:.3f}, precision {p:.2f}, recall {r:.2f}")
a, b = res.values(); ok = size[500] > 10 * size[10_000] and abs(a[0] / b[0] - 1) < 0.05 and a[1] > b[1] + 0.2 and b[2] > a[2] + 0.2

print("PASS" if ok else "FAIL")
sys.exit(not ok)
