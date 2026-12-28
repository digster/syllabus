# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""MA-01 M14 — Slepian-Wolf coding with an LDPC syndrome as the bin index.

X is fair coin flips, Y is X with one bit in ten flipped, so H(X|Y) = 0.469. Checks: the
rate-half code of M12 sends 0.5 bits per bit, which is above the limit, and still fails
nearly always, because 0.1 is beyond its decoding threshold of 0.084; codes that send 0.6
and 0.75 recover X, the first only once the block is long.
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

p, res = 0.1, {}; print(f"H(X|Y) = {-p * np.log2(p) - (1 - p) * np.log2(1 - p):.3f}")
for w, n, B in ((6, 1008, 100), (5, 1000, 100), (5, 6000, 20), (4, 1008, 200)):
    c = graph(n, w); X = rng.random((B, n)) < 0.5; Y = X ^ (rng.random(X.shape) < p); got = decode(c, np.where(Y, -1.0, 1.0) * np.log((1 - p) / p), syndrome(c, X)); res[w, n] = (got == X).all(1).mean()
    print(f"{w} bits a check, n = {n}: sent {3 / w:.2f} bits per bit, blocks recovered {res[w, n]:.0%}")
ok = res[6, 1008] < 0.1 and res[4, 1008] > 0.98 and res[5, 6000] > res[5, 1000]

print("PASS" if ok else "FAIL")
sys.exit(not ok)
