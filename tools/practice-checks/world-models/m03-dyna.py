# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""AI-06 M03 — Dyna-Q with a clean and a corrupted model.

Checks: planning steps cut the episodes needed with a clean model; with enough random
transitions mixed into the model, more planning leaves larger value errors.
"""
import sys

import numpy as np

W, Hh, GOAL, G, A = 9, 6, (8, 0), 0.95, [(0, 1), (0, -1), (1, 0), (-1, 0)]
WALL = {(2, 1), (2, 2), (2, 3), (5, 4), (7, 0), (7, 1), (7, 2)}
def move(s, a):
    x, y = s[0] + A[a][0], s[1] + A[a][1]
    t = (x, y) if 0 <= x < W and 0 <= y < Hh and (x, y) not in WALL else s
    return t, float(t == GOAL)
S = [(x, y) for x in range(W) for y in range(Hh) if (x, y) not in WALL]
V = {s: 0.0 for s in S}
for _ in range(200): V = {s: 0.0 if s == GOAL else max(r + G * V[t] for t, r in (move(s, a) for a in range(4))) for s in S}
def run(planning, corrupt, seed, episodes=30):
    rng = np.random.default_rng(seed); Q, M, lens = {s: np.zeros(4) for s in S}, {}, []
    def update(s, a, r, t): Q[s][a] += 0.5 * (r + (0 if t == GOAL else G * Q[t].max()) - Q[s][a])
    for _ in range(episodes):
        s, n = (0, 2), 0
        while s != GOAL and n < 2000:
            a = rng.integers(4) if rng.random() < 0.1 else rng.choice(np.flatnonzero(Q[s] == Q[s].max())); t, r = move(s, a); update(s, a, r, t); M[s, a] = (t, r)
            keys = list(M)
            for i in rng.integers(len(keys), size=planning):
                q, b = keys[i]; u, z = M[q, b]
                if rng.random() < corrupt: u = S[rng.integers(len(S))]; z = float(u == GOAL)
                update(q, b, z, u)
            s, n = t, n + 1
        lens.append(n)
    seen = {q for q, _ in M}
    return np.mean(lens[1:10]), np.mean([abs(Q[s].max() - V[s]) for s in seen if s != GOAL])
err = {}
for c in (0.0, 0.1, 0.3, 0.5):
    res = {p: np.mean([run(p, c, s) for s in range(8)], 0) for p in (0, 5, 50)}; err[c] = {p: r[1] for p, r in res.items()}
    print(f"corruption {c:.0%}: steps per early episode {[round(r[0]) for r in res.values()]}, value error {[round(float(r[1]), 3) for r in res.values()]} at 0, 5, 50 planning steps")
    if not c: ok = res[0][0] > 3 * res[50][0]
ok = ok and err[0.0][50] < err[0.0][5] and err[0.5][50] > err[0.5][5]

print("PASS" if ok else "FAIL")
sys.exit(not ok)
