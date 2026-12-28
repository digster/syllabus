# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""MA-01 M12 — the waterfall of a regular (3,6) LDPC code at n = 1008 on the BSC.

Checks: sum-product decoding mostly fails at the density-evolution threshold of 0.084
and the error rate falls by orders of magnitude well below it; and a graph in which pairs
of bits share all three checks shows an error floor the good graph does not have.
"""
import sys

import numpy as np

rng = np.random.default_rng(0)
def graph(n, w=6, girth_ok=True):
    """A regular code with three checks a bit and w bits a check, one row of bits per check."""
    while True:
        s = np.repeat(np.arange(n), 3); rng.shuffle(s); c = s.reshape(-1, w)
        for _ in range(200):                                    # swap away repeated bits, and four-cycles when asked
            bad = [i for i, r in enumerate(c) if len(set(r)) < w]
            if girth_ok:
                seen = {}
                for i, r in enumerate(c):
                    for a in range(w):
                        for b in range(a + 1, w):
                            k = (min(r[a], r[b]), max(r[a], r[b]))
                            if k in seen and seen[k] != i: bad.append(i)
                            seen[k] = i
            if not bad: return c
            for i in set(bad): a, j, b = rng.integers(w), rng.integers(len(c)), rng.integers(w); c[i, a], c[j, b] = c[j, b], c[i, a]
def decode(c, llr, synd, iters=60):
    """Sum-product in the log domain on a batch of rows, towards the given syndromes."""
    e = c.ravel(); order = np.argsort(e, kind="stable"); B, n = llr.shape; slot = order.reshape(n, 3); m = np.zeros((B, len(e))); sg = 1 - 2 * synd[:, :, None].astype(float)
    for _ in range(iters):
        tot = llr + m[:, slot].sum(2); v = np.clip(tot[:, e] - m, -30, 30); t = np.tanh(v / 2).reshape(B, *c.shape); t = np.where(np.abs(t) < 1e-12, 1e-12, t)
        m = (2 * np.arctanh(np.clip(sg * t.prod(2, keepdims=True) / t, -0.999999999, 0.999999999))).reshape(B, -1)
    return (llr + m[:, slot].sum(2)) < 0
def syndrome(c, x): return x[:, c].sum(2) % 2

def twins(c, k):                                                # give k bits the same three checks as a partner: a codeword of weight two
    c = c.copy()
    for a in range(k):
        rows = np.flatnonzero((c == 2 * a).any(1)); b = 2 * a + 1; old = [tuple(x) for x in np.argwhere(c == b)]
        for r, (i, j) in zip(rows, old): cand = [s for s in range(6) if c[r, s] >= 2 * k and c[r, s] not in c[i]]; s = cand[0]; c[i, j], c[r, s] = c[r, s], b
    return c
def run(c, p, B): x = rng.random((B, 1008)) < p; y = decode(c, np.full((B, 1008), np.log((1 - p) / p)), syndrome(c, x)); err = y != x; return err.mean(), err.any(1).mean()
good = graph(1008); bad = twins(good, 10); R = {}
for p, B in ((0.10, 60), (0.084, 60), (0.07, 200), (0.055, 400), (0.04, 800)): R[p] = run(good, p, B), run(bad, p, B); print(f"p = {p:.3f}: bit errors {R[p][0][0]:.1e}, blocks wrong {R[p][0][1]:.1%}; with ten twinned pairs {R[p][1][0]:.1e}, {R[p][1][1]:.1%}")
ok = R[0.10][0][1] > 0.9 and R[0.084][0][1] > 0.3 and R[0.055][0][0] < R[0.084][0][0] / 30 and R[0.04][0][1] < 0.005 and R[0.04][1][1] > 0.2

print("PASS" if ok else "FAIL")
sys.exit(not ok)
