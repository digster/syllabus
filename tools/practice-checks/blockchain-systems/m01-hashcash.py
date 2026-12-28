# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""CS-01 M01 — hashcash, and how the work grows with the difficulty.

Checks: the average number of hashes for k leading zero bits is close to 2^k, so each
extra bit doubles the work; and single runs scatter widely around that average, which is
why timing one run at k = 16, 20 and 24 does not show a clean factor of sixteen.
"""
import hashlib
import sys

def mine(msg, k):
    base, target, n = hashlib.sha256(msg), 1 << (256 - k), 0
    while True:
        h = base.copy(); h.update(n.to_bytes(8, "big")); n += 1
        if int.from_bytes(h.digest(), "big") < target: return n
avg, spread = {}, {}
for k, runs in ((8, 600), (10, 400), (12, 200), (14, 80), (16, 25)):
    t = [mine(b"%d/%d" % (k, i), k) for i in range(runs)]; avg[k], spread[k] = sum(t) / runs, (min(t), max(t)); print(f"k = {k:2}: {avg[k]:8.0f} hashes on average ({avg[k] / 2 ** k:.2f} of 2^k), single runs from {min(t)} to {max(t)}")
ok = all(0.6 < avg[k] / 2 ** k < 1.6 for k in avg) and all(b / a > 10 for a, b in spread.values())

print("PASS" if ok else "FAIL")
sys.exit(not ok)
