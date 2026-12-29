# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""RO-01 M01 — a planner that looks once in a while against a robot that only reacts.

Checks: with nothing moving, the planner leaves a U-shaped trap that holds the reactive
robot for ever; among moving obstacles the planner's success falls as the time between
looks grows, and the reactive robot overtakes it.
"""
import heapq
import sys

import numpy as np

SIZE, CELL, RADIUS, DT = 20.0, 0.5, 0.6, 0.05        # metres, metres, metres, seconds
N = int(SIZE / CELL); START, GOAL = np.array([1.0, 10.0]), np.array([19.0, 10.0])


def plan(discs):
    """A* on a grid of the world as it looked at this instant; a list of cell centres."""
    axis = (np.arange(N) + 0.5) * CELL; X, Y = np.meshgrid(axis, axis, indexing="ij")
    blocked = np.zeros((N, N), bool)
    for d in discs: blocked |= np.hypot(X - d[0], Y - d[1]) < RADIUS + 0.35
    cell = lambda p: tuple(np.clip((p / CELL).astype(int), 0, N - 1))
    def path_from(start):
        s, g = cell(start), cell(GOAL); heap, best, came = [(0, s)], {s: 0.0}, {}
        while heap:
            _, c = heapq.heappop(heap)
            if c == g: break
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    n = (c[0] + dx, c[1] + dy)
                    if n == c or not (0 <= n[0] < N and 0 <= n[1] < N) or (blocked[n] and n != g): continue
                    cost = best[c] + np.hypot(dx, dy)
                    if cost < best.get(n, np.inf):
                        best[n], came[n] = cost, c; heapq.heappush(heap, (cost + np.hypot(n[0] - g[0], n[1] - g[1]), n))
        else: return []
        out = [g]
        while out[-1] in came: out.append(came[out[-1]])
        return [np.array([(i + 0.5) * CELL, (j + 0.5) * CELL]) for i, j in out[::-1]][1:]
    return path_from


def run(discs, velocity, every=None, limit=60.0):
    """Drive at 1 m/s; every=None reacts at each step, otherwise plan every so many seconds."""
    p, discs, velocity, path = START.copy(), discs.copy(), velocity.copy(), []
    for k in range(int(limit / DT)):
        if every is None:
            pull = (GOAL - p) / np.linalg.norm(GOAL - p); push = np.zeros(2)
            for d in discs:
                gap = p - d; r = np.linalg.norm(gap) - RADIUS
                if r < 1.5: push += gap / np.linalg.norm(gap) * 0.6 * (1 / max(r, 0.05) - 1 / 1.5)
            step = pull + push
        else:
            if k % max(1, round(every / DT)) == 0: path = plan(discs)(p)
            while path and np.linalg.norm(path[0] - p) < 0.3: path.pop(0)
            step = (path[0] - p) if path else np.zeros(2)
        p = np.clip(p + DT * step / max(np.linalg.norm(step), 1e-9) * (np.linalg.norm(step) > 0), 0, SIZE)
        discs += DT * velocity; velocity[(discs < 0) | (discs > SIZE)] *= -1
        if np.min(np.linalg.norm(discs - p, axis=1)) < RADIUS: return False
        if np.linalg.norm(p - GOAL) < 0.6: return True
    return False


wall = [(12, y) for y in np.arange(7, 13.1, 0.8)] + [(x, y) for x in np.arange(8, 12, 0.8) for y in (7, 13)]
trap = np.array(wall, float); still = np.zeros_like(trap)
print(f"U-shaped trap: planner arrives {run(trap, still, 1.0)}, reactive robot arrives {run(trap, still)}")
def share(every, runs=40):
    wins = 0
    for seed in range(runs):
        rng = np.random.default_rng(seed); d = np.column_stack([rng.uniform(4, 17, 14), rng.uniform(0, SIZE, 14)])
        a = rng.uniform(0, 2 * np.pi, 14); wins += run(d, 0.7 * np.column_stack([np.cos(a), np.sin(a)]), every)
    return wins / runs
looks = {t: share(t) for t in (0.2, 1.0, 3.0, 10.0)}; react = share(None)
print("moving discs, planner by seconds between looks:", {t: f"{v:.0%}" for t, v in looks.items()}, f"| reactive {react:.0%}")
ok = run(trap, still, 1.0) and not run(trap, still) and looks[0.2] > looks[10.0] + 0.3 and react > looks[10.0] + 0.2
print("PASS" if ok else "FAIL"); sys.exit(not ok)
