# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""AI-01 M13 — elimination orders and sampling on the alarm network.

Checks: two elimination orders give one answer with different work; rejection sampling
throws nearly everything away on this evidence and likelihood weighting does not, and
three decimal places take millions of samples.
"""
import itertools
import sys

import numpy as np

# P(Burglary | John calls, Mary calls)
F = {("B",): np.array([.999, .001]), ("E",): np.array([.998, .002]), ("A", "B", "E"): np.array([[[.999, .71], [.06, .05]], [[.001, .29], [.94, .95]]]),
     ("J", "A"): np.array([[.95, .10], [.05, .90]]), ("M", "A"): np.array([[.99, .30], [.01, .70]])}
def eliminate(order):
    fs = [(v[1:], t[1]) if v[0] in "JM" else (v, t) for v, t in F.items()]; work = 0
    for x in order:
        hit, fs = [f for f in fs if x in f[0]], [f for f in fs if x not in f[0]]; vs = tuple(sorted({v for f in hit for v in f[0]})); work += 2 ** len(vs) * len(hit)
        joined = np.einsum(",".join("".join(f[0]) for f in hit) + "->" + "".join(vs), *[f[1] for f in hit]); fs.append((tuple(v for v in vs if v != x), joined.sum(vs.index(x))))
    r = np.prod([f[1] for f in fs], 0); return (r / r.sum())[1], work
(p, w1), (q, w2) = eliminate("EA"), eliminate("AE"); print(f"exact {p:.4f}; multiplications {w1} eliminating E then A, {w2} the other way")
rng, n = np.random.default_rng(0), 4_000_000
B, E = rng.random(n) < .001, rng.random(n) < .002; A = rng.random(n) < F["A", "B", "E"][1][B.astype(int), E.astype(int)]
J, M = rng.random(n) < np.where(A, .9, .05), rng.random(n) < np.where(A, .7, .01); keep = J & M
w = np.where(A, .9 * .7, .05 * .01); lw = np.average(B, weights=w)
print(f"rejection keeps {keep.mean():.2%} of samples and gives {B[keep].mean():.3f}; likelihood weighting {lw:.3f}")
sd = np.std([np.average(b, weights=v) for b, v in zip(np.split(B, 40), np.split(w, 40))]); need = n / 40 * (sd / 0.0005) ** 2
print(f"likelihood weighting needs about {need:.1e} samples for the third decimal to be right two times in three")
ok = abs(p - q) < 1e-12 and w1 != w2 and round(p, 3) == .284 and keep.mean() < .01 and need > 1e6

print("PASS" if ok else "FAIL")
sys.exit(not ok)
