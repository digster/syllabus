# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""AI-01 M19 — RRT against RRT* on one scene.

Checks: more samples make RRT*'s paths shorter and leave RRT's where they were; and a
passage narrow enough defeats both within the budget although a path exists.
"""
import sys

import numpy as np

START, GOAL = np.array([0.1, 0.5]), np.array([0.9, 0.5])
def free(p, gap): return not (0.45 < p[0] < 0.55 and abs(p[1] - 0.8) > gap / 2)
def clear(a, b, gap): return all(free(a + t * (b - a), gap) for t in np.linspace(0, 1, 13))
def plan(star, samples, gap, seed):
    rng, P, par, C = np.random.default_rng(seed), np.zeros((samples + 1, 2)), [-1], [0.0]; P[0] = START; n = 1; first = None
    for k in range(samples):
        q = GOAL if rng.random() < 0.05 else rng.random(2); D = np.hypot(*(P[:n] - q).T); i = int(D.argmin()); s = min(1, 0.06 / (D[i] + 1e-9)); q = P[i] + s * (q - P[i])
        if not clear(P[i], q, gap): continue
        d = np.hypot(*(P[:n] - q).T); near = np.flatnonzero(d < min(0.12, 1.1 * (np.log(n + 1) / (n + 1)) ** 0.5)) if star else []
        best, c = i, C[i] + d[i]
        for j in near:
            if C[j] + d[j] < c and clear(P[j], q, gap): best, c = j, C[j] + d[j]
        P[n] = q; par.append(best); C.append(c)
        for j in near:
            if c + d[j] < C[j] - 1e-9 and clear(q, P[j], gap):
                delta = c + d[j] - C[j]; par[j] = n; todo = [j]
                while todo: u = todo.pop(); C[u] += delta; todo += [v for v in range(n) if par[v] == u]
        n += 1
        if not star and np.hypot(*(q - GOAL)) < 0.05: return c   # plain RRT has nothing to gain by continuing
    g = np.hypot(*(P[:n] - GOAL).T); hit = np.flatnonzero(g < 0.05); return min(C[h] for h in hit) if len(hit) else np.nan
ok, table = True, {}
for star in (False, True):
    for samples in (600, 1500):
        c = [plan(star, samples, 0.2, s) for s in range(12)]; table[star, samples] = np.nanmean(c); print(f"{'RRT*' if star else 'RRT '} {samples:5} samples: success {np.mean(~np.isnan(c)):.0%}, mean cost {np.nanmean(c):.3f}")
narrow = [np.mean([not np.isnan(plan(star, 600, 0.003, 100 + s)) for s in range(12)]) for star in (False, True)]; print(f"passage 0.003 wide, 600 samples: success RRT {narrow[0]:.0%}, RRT* {narrow[1]:.0%}")
ok = table[True, 1500] < table[True, 600] - 0.01 and table[True, 1500] < table[False, 1500] - 0.08 and abs(table[False, 1500] - table[False, 600]) < 0.08 and max(narrow) < 0.35

print("PASS" if ok else "FAIL")
sys.exit(not ok)
