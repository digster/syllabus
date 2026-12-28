# /// script
# requires-python = ">=3.10"
# dependencies = ["zstandard"]
# ///
"""MA-01 M02 — seven bits-per-character figures for one book.

    uv run m02-text-entropy.py book.txt

Checks the ordering the page states, on a plain-text book you supply (Project
Gutenberg's Pride and Prejudice is what the page's figures come from). "Order k"
means conditioning on the k characters before, so zeroth-order is letter frequencies.
"""
import collections
import gzip
import lzma
import math
import sys

import zstandard

if len(sys.argv) < 2:
    sys.exit("usage: m02-text-entropy.py book.txt")
b = open(sys.argv[1], "rb").read(); n = len(b)
def entropy(k):
    joint, past = collections.Counter(b[i:i + k + 1] for i in range(n - k)), collections.Counter(b[i:i + k] for i in range(n - k))
    return -sum(c / (n - k) * math.log2(c / past[x[:k]]) for x, c in joint.items())
h = [entropy(k) for k in range(4)]
gz, xz, zs = (8 * len(x) / n for x in (gzip.compress(b, 9), lzma.compress(b, preset=9 | lzma.PRESET_EXTREME), zstandard.compress(b, 19)))
contexts = len({b[i:i + 3] for i in range(n - 2)})
print("order 0 to 3:", [round(x, 2) for x in h], f"gzip {gz:.2f} zstd {zs:.2f} xz {xz:.2f}; order-3 table has {contexts:,} contexts")
ok = h[0] > h[1] > gz > h[2] > xz > h[3] and abs(xz - zs) < 0.1

print("PASS" if ok else "FAIL")
sys.exit(not ok)
