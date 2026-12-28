# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""AI-06 M12 — a latent distance that traps a planner behind a wall.

A two-room maze. The latent is a picture embedding: a blurred image of the agent's
position, which knows nothing about the wall. Checks: along a line through the wall the
latent distance falls smoothly, as if the wall were not there; so among the places the
agent can reach there is a local minimum against the wall, and a planner with a short
horizon stops there. A horizon long enough to round the wall gets through, and so does
half that horizon with a subgoal at the door.
"""
import sys

import numpy as np

rng = np.random.default_rng(0); N = 21; wall = 10; door = 18
def free(r, c): return 0 <= r < N and 0 <= c < N and (c != wall or r == door)
yy, xx = np.mgrid[:N, :N]; E = {(r, c): np.exp(-((yy - r) ** 2 + (xx - c) ** 2) / (2 * 8.0 ** 2)).ravel() for r in range(N) for c in range(N)}
D = lambda a, b: np.linalg.norm(E[a] - E[b])
M = [(0, 1), (1, 0), (0, -1), (-1, 0)]
def step(p, a): q = (p[0] + M[a][0], p[1] + M[a][1]); return q if free(*q) else p
goal, start = (4, 16), (4, 3); line = [D((4, c), goal) for c in range(3, 17)]; print("latent distance to the goal along the straight line:", np.round(line, 1))
def reach(p, H):                                                # exact search over everything reachable in H steps (what a perfect planner would find)
    seen, front = {p: ()}, [p]
    for _ in range(H):
        new = []
        for q in front:
            for a in range(4):
                z = step(q, a)
                if z not in seen: seen[z] = seen[q] + (a,); new.append(z)
        front = new
    return seen
def run(H, goals, steps=120):
    p = start
    for t in range(steps):
        if p == goals[0] and len(goals) > 1: goals = goals[1:]
        s = reach(p, H); best = min(s, key=lambda q: (D(q, goals[0]), len(s[q])))
        if best == p: break
        p = step(p, s[best][0])
    return p
short, long, sub = run(6, [goal]), {H: run(H, [goal]) for H in (10, 20, 30, 40)}, run(18, [(door, wall), goal]); print(f"horizon 6 stops at {short}; horizons {({h: v for h, v in long.items()})}; horizon 18 with a subgoal at the door ends at {sub}; horizon 18 without ends at {run(18, [goal])}")
path = len(reach((4, 9), 40)[goal]) if goal in reach((4, 9), 40) else None; print("steps needed from the wall to the goal:", path)
ok = all(a > b for a, b in zip(line, line[1:])) and short != goal and short[1] == wall - 1 and long[40] == goal and sub == goal and run(18, [goal]) != goal

print("PASS" if ok else "FAIL")
sys.exit(not ok)
