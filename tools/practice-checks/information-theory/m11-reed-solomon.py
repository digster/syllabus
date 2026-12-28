# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""MA-01 M11 — Hamming (7,4) with syndromes, and a (6,4) erasure code over GF(256).

Checks: all single errors are corrected and double errors are not; every loss of two
shards is repaired; and after three losses each guess at the missing shard is
consistent with some message, so nothing at all is known about it.
"""
import itertools
import random
import sys

random.seed(0); H = [[(c >> b) & 1 for c in range(1, 8)] for b in range(3)]
words = [w for w in itertools.product((0, 1), repeat=7) if all(sum(a * b for a, b in zip(r, w)) % 2 == 0 for r in H)]
def decode(w): s = sum((sum(a * b for a, b in zip(r, w)) % 2) << i for i, r in enumerate(H)); return tuple(b ^ (i + 1 == s) for i, b in enumerate(w))
flip = lambda w, *e: tuple(b ^ (i in e) for i, b in enumerate(w)); one = all(decode(flip(w, i)) == w for w in words for i in range(7)); two = sum(decode(flip(w, i, j)) == w for w in words for i, j in itertools.combinations(range(7), 2)); print(f"Hamming: {len(words)} words, every single error corrected: {one}; double errors corrected: {two}")
EXP, LOG, x = [0] * 512, [0] * 256, 1
for i in range(255): EXP[i], LOG[x] = x, i; x = (x << 1) ^ (0x11D if x & 128 else 0)
for i in range(255, 512): EXP[i] = EXP[i - 255]
mul = lambda a, b: 0 if not a or not b else EXP[LOG[a] + LOG[b]]; div = lambda a, b: 0 if not a else EXP[LOG[a] - LOG[b] + 255]
def at(pts, t):                                                 # value at t of the lowest-degree polynomial through pts
    r = 0
    for xi, yi in pts:
        v = yi
        for xj, _ in pts:
            if xj != xi: v = mul(v, div(t ^ xj, xi ^ xj))
        r ^= v
    return r
good = 0; data = [[random.randrange(256) for _ in range(4)] for _ in range(200)]; coded = [[(i, at(list(enumerate(d)), i)) for i in range(6)] for d in data]
for lost in itertools.combinations(range(6), 2): good += all([at([s for s in c if s[0] not in lost], i) for i in range(4)] == d for c, d in zip(coded, data))
three = coded[0][3:]; options = {at(three + [(0, g)], 1) for g in range(256)}; print(f"Reed-Solomon: {good} of 15 double losses repaired; three lost: {len(options)} values remain possible for shard 1, each with its own shard 0")
ok = one and two == 0 and len(words) == 16 and good == 15 and len(options) == 256

print("PASS" if ok else "FAIL")
sys.exit(not ok)
