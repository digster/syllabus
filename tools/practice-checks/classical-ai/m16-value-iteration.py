# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""AI-01 M16 — value iteration on a cliff gridworld with a stochastic wind.

    uv run m16-value-iteration.py

Checks the practice's finish line: the max-norm error never rises above the
contraction bound gamma**k, falls much faster than it on this episodic task, sits on
the bound once the task is made continuing, and the discount changes which route is
optimal. The old finish line ("errors decay at rate gamma per sweep") fails here.
"""
import sys

import numpy as np

ROWS, COLS = 4, 12
START, GOAL = 3 * COLS, 3 * COLS + 11
MOVES = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def model(wind: float, continuing: bool):
    """Transition tensor and expected rewards; the wind pushes one row down with probability ``wind``."""
    n = ROWS * COLS
    P, R = np.zeros((n, 4, n)), np.zeros((n, 4))
    for s in range(n):
        for a, (dr, dc) in enumerate(MOVES):
            if s == GOAL:
                if continuing:                     # reaching the goal pays nothing extra and restarts the task
                    P[s, a, START], R[s, a] = 1, -1
                continue
            for prob, push in ((1 - wind, 0), (wind, 1)):
                r = min(max(s // COLS + dr + push, 0), ROWS - 1)
                c = min(max(s % COLS + dc, 0), COLS - 1)
                cliff = r == 3 and 0 < c < 11
                P[s, a, START if cliff else r * COLS + c] += prob
                R[s, a] += prob * (-100 if cliff else -1)
    return P, R


def solve(P, R, gamma):
    """Optimal values by policy iteration, which is exact and fast even at gamma = 0.999."""
    n = len(P)
    pi = np.zeros(n, int)                          # "up" everywhere never reaches the goal, but has finite value
    while True:
        V = np.linalg.solve(np.eye(n) - gamma * P[np.arange(n), pi], R[np.arange(n), pi])
        Q = R + gamma * P @ V
        better = np.where(Q.max(1) > Q[np.arange(n), pi] + 1e-9, Q.argmax(1), pi)
        if (better == pi).all():
            return V, pi
        pi = better


def top_row(pi) -> int:
    """Highest row the greedy path visits with no wind: 2 hugs the cliff, 0 or 1 stays clear of it."""
    s, top = START, 3
    for _ in range(60):
        if s == GOAL:
            break
        dr, dc = MOVES[pi[s]]
        r, c = min(max(s // COLS + dr, 0), ROWS - 1), min(max(s % COLS + dc, 0), COLS - 1)
        s, top = r * COLS + c, min(top, r)
    return top


ok = True
for continuing in (False, True):
    for gamma in (0.9, 0.99, 0.999):
        P, R = model(0.1, continuing)
        star, _ = solve(P, R, gamma)
        V, errors = np.zeros(len(P)), []
        for _ in range(61):
            errors.append(np.abs(V - star).max())
            V = (R + gamma * P @ V).max(1)
        errors = np.array(errors)
        under = bool((errors <= errors[0] * gamma ** np.arange(61) * (1 + 1e-9)).all())
        ratio = (errors[30] / errors[20]) ** 0.1
        print(f"{'continuing' if continuing else 'episodic  '} gamma {gamma}: under the gamma^k bound {under}, "
              f"measured ratio at sweep 20 is {ratio:.3f}")
        ok &= under and (abs(ratio - gamma) < 0.02 if continuing else ratio < 0.6)

# With -1 a step and -100 for the cliff, the discount only changes the route when the wind is
# very weak, and the direction surprises people: the patient agent walks the cliff edge,
# because it counts the two steps saved, and the impatient one does not.
for wind in (0.1, 0.01, 0.001):
    routes = {g: top_row(solve(*model(wind, False), g)[1]) for g in (0.5, 0.9, 0.99, 0.999)}
    print(f"wind {wind}: top row of the greedy path by gamma {routes} (2 is the cliff edge)")
ok &= routes[0.9] == 1 and routes[0.99] == 2
print("PASS" if ok else "FAIL")
sys.exit(not ok)
