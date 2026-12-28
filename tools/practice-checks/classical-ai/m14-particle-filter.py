# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""AI-01 M14 — Monte Carlo localisation and its three failures.

Checks: four thousand particles find the robot from a uniform prior; twenty usually do
not; without resampling the effective number of particles collapses; after a teleport
the plain filter stays lost, and injecting a few random particles recovers it.
"""
import sys

import numpy as np

SIZE, STEPS = 40, 60
world = np.random.default_rng(3).random((SIZE, SIZE)) < 0.15                      # obstacles, wrapping at the edges
MOVES = np.array([(0, 1), (1, 0), (0, -1), (-1, 0)])
def ranges(p):
    """Distance to the first obstacle in four directions, up to 6 cells, for each position."""
    out = np.full((len(p), 4), 6)
    for d, m in enumerate(MOVES):
        for r in range(6, 0, -1):
            q = (p + r * m) % SIZE; out[world[q[:, 0], q[:, 1]], d] = r
    return out
def run(n, seed, resample=True, teleport=False, inject=0.0):
    rng = np.random.default_rng(seed); free = np.argwhere(~world)
    robot, P, W, ess = free[rng.integers(len(free))].copy(), free[rng.integers(len(free), size=n)], np.ones(n) / n, []
    for t in range(STEPS * (2 if teleport else 1)):
        if teleport and t == STEPS: robot = free[rng.integers(len(free))].copy()
        a = rng.integers(4); robot = (robot + MOVES[a]) % SIZE
        slip = rng.random(n) < 0.1; P = (P + np.where(slip[:, None], MOVES[rng.integers(4, size=n)], MOVES[a])) % SIZE
        z = ranges(robot[None])[0] + rng.normal(0, 0.7, 4)
        W = W * np.exp(-((ranges(P) - z) ** 2).sum(1) / (2 * 0.7 ** 2)) + 1e-300; W /= W.sum(); ess.append(1 / (W ** 2).sum())
        if resample:
            P, W = P[rng.choice(n, n, p=W)], np.ones(n) / n
            k = int(inject * n); P[:k] = free[rng.integers(len(free), size=k)]
    gap = np.abs(P - robot); gap = np.minimum(gap, SIZE - gap).sum(1)
    return (W * (gap <= 2)).sum() > 0.5, np.median(ess[-10:]) / n
share = lambda **k: np.mean([run(seed=s, **k)[0] for s in range(30)])
full, few, kidnapped, injected = share(n=4000), share(n=20), share(n=4000, teleport=True), share(n=4000, teleport=True, inject=0.05)
ess = np.median([run(4000, s, resample=False)[1] for s in range(20)])
print(f"localised: 4,000 particles {full:.0%}, 20 particles {few:.0%}; after a teleport {kidnapped:.0%} plain, {injected:.0%} with 5% random particles")
print(f"without resampling the effective share of particles falls to {ess:.2%}")
ok = full > 0.8 and few < 0.5 and ess < 0.02 and kidnapped < injected - 0.3

print("PASS" if ok else "FAIL")
sys.exit(not ok)
