# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""CS-01 M04 — double-spend races and selfish mining, simulated.

Checks: the simulated success rate matches Rosenfeld's exact probability (2014) and not
the whitepaper's closed form, which replaces a random block count by its mean: at
q = 0.1 and six confirmations they are 0.0006 and 0.0002. With no network advantage
selfish mining pays only above a third of the hash power.
"""
import math
import sys

import numpy as np

rng, ok = np.random.default_rng(0), True
def whitepaper(q, z):
    p, lam = 1 - q, z * q / (1 - q)
    return 1 - sum(math.exp(-lam) * lam ** k / math.factorial(k) * (1 - (q / p) ** (z - k)) for k in range(z + 1))
def exact(q, z):
    p = 1 - q                                                   # attacker blocks found while the victim waits are negative binomial
    return 1 - sum(math.comb(k + z - 1, k) * (p ** z * q ** k - p ** k * q ** z) for k in range(z + 1))
def race(q, z, n=200_000):
    behind = z - rng.negative_binomial(z, 1 - q, n)             # deficit when the confirmations arrive
    return np.where(behind <= 0, 1.0, (q / (1 - q)) ** np.maximum(behind, 0)).mean()
for q in (0.1, 0.2, 0.3):
    for z in (1, 2, 6):
        s, e, w = race(q, z), exact(q, z), whitepaper(q, z)
        print(f"q {q} confirmations {z}: simulated {s:.4f}, exact {e:.4f}, whitepaper {w:.4f}")
        ok &= abs(s - e) < 0.004
ok &= exact(0.1, 6) > 2 * whitepaper(0.1, 6)
def selfish(q, steps=400_000):
    """Revenue share of a selfish miner who loses every tie race for network reach (gamma = 0)."""
    lead, tie, mine, others = 0, False, 0, 0
    for found in rng.random(steps) < q:
        if tie:                                                 # one public block each; the next block decides
            if found: mine += 2
            else: others += 2
            tie = False
        elif found: lead += 1
        elif lead == 0: others += 1
        elif lead == 1: lead, tie = 0, True
        elif lead == 2: mine += 2; lead = 0
        else: mine += 1; lead -= 1
    return mine / (mine + others)
for q in (0.25, 0.3, 0.33, 0.36, 0.4, 0.45):
    r = selfish(q); print(f"hash share {q}: selfish revenue share {r:.3f}")
    ok &= (r > q) if q > 0.34 else (r < q + 0.005)

print("PASS" if ok else "FAIL")
sys.exit(not ok)
