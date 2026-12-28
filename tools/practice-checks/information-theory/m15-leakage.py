# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""MA-01 M15 — two leaks that mutual information and guessing rank in opposite orders.

Computes, for a secret uniform on 1 to 1000, I(S; output) and the best one-try guessing
probability for a channel that reveals everything one time in a hundred and a channel
that always reveals the lowest bit, and checks whether the two orderings disagree.
"""
import sys
from math import log2

n = 1000; prior = 1 / n
A = (0.01 * log2(n), 0.01 + 0.99 / n); B = (1.0, 2 / n)          # B: 500 candidates remain, whichever bit is seen
for k, (i, g) in (("A, all of it 1% of the time", A), ("B, the lowest bit always", B)): print(f"{k:28} I = {i:.4f} bits, best guess right {g:.4%}, min-entropy leakage {log2(g / prior):.2f} bits")
print("by mutual information the worse leak is", "A" if A[0] > B[0] else "B", "and by guessing it is", "A" if A[1] > B[1] else "B"); ok = (A[0] > B[0]) != (A[1] > B[1])

print("PASS" if ok else "FAIL")
sys.exit(not ok)
