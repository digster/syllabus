# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""CS-01 M14 — data-availability sampling: detection probability against samples.

Checks: with half the extended data missing one client making 30 independent samples
misses with probability 2**-30, and 10 samples already catch 99.9%; and when an
adversary answers each client selectively, few clients see the failure together.
"""
import sys

import numpy as np

rng, ok = np.random.default_rng(0), True
for k in (5, 10, 20, 30):
    hidden = np.zeros(1024, bool); hidden[rng.permutation(1024)[:513]] = True          # just over half: unrecoverable
    seen = np.mean([hidden[rng.integers(0, 1024, k)].any() for _ in range(20_000)])
    print(f"{k} samples: detected {seen:.4f}, theory {1 - (511 / 1024) ** k:.6f}")
    ok &= abs(seen - (1 - (511 / 1024) ** k)) < 0.01
# Selective release: the adversary serves any request until it has handed out 511 distinct cells.
for clients in (10, 20, 40, 100):
    served, fooled = set(), 0
    for _ in range(clients):
        want = set(rng.integers(0, 1024, 30).tolist())
        if len(served | want) <= 511: served |= want; fooled += 1
    print(f"{clients} clients of 30 samples, answered in turn: {fooled} fooled before the data becomes recoverable")
    ok &= fooled <= 30

print("PASS" if ok else "FAIL")
sys.exit(not ok)
