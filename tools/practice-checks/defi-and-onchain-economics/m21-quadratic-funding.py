# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""EF-01 M21 — one donor split fifty ways.

Checks: one donor attracts nothing from the pool and fifty fake ones several dollars for
each dollar given; pairwise-bounded matching stops two colluders with large gifts but
not fifty with small ones, since every pair of them is under the bound and the pool is
shared out in proportion.
"""
import sys

import numpy as np

rng, POOL, M = np.random.default_rng(0), 100_000.0, 25.0
def qf(gifts): return np.sqrt(gifts).sum() ** 2 - gifts.sum()
def allocate(projects, bounded):
    donors = sorted({d for p in projects for d in p}); G = np.array([[p.get(d, 0.0) for d in donors] for p in projects]); R = np.sqrt(G)
    if bounded:                                                  # discount each pair by how much the two already co-fund
        together = R.T @ R; K = M / (M + together); np.fill_diagonal(K, 0); raw = np.array([(np.outer(r, r) * K).sum() for r in R])
    else: raw = np.array([qf(g) for g in G])
    return raw / raw.sum() * POOL
honest = [{f"h{rng.integers(400)}": float(rng.exponential(30)) for _ in range(120)} for _ in range(4)]
ok, gain = True, {}
for bounded in (False, True):
    two = allocate(honest + [{"a": 500.0, "b": 500.0}], bounded)[-1]
    one = allocate(honest + [{"x": 1000.0}], bounded)[-1]; many = allocate(honest + [{f"s{i}": 20.0 for i in range(50)}], bounded)[-1]; gain[bounded] = (two, many)
    print(f"{'pairwise-bounded' if bounded else 'plain'} matching: one donor attracts ${one:,.0f}, two colluders with $500 each ${two:,.0f}, fifty fake ones with $20 each ${many:,.0f}, a return of {many / 1000:.1f} dollars on each dollar")
    ok &= one < 1 and many > 1000
ok &= gain[True][0] < 0.3 * gain[False][0] and gain[True][1] > 0.7 * gain[False][1]

print("PASS" if ok else "FAIL")
sys.exit(not ok)
