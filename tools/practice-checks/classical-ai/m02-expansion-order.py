# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""AI-01 M02 — nodes expanded by blind searches on a grid with walls.

Checks: iterative deepening expands several times more nodes than breadth-first,
bidirectional search fewer, and uniform-cost search with random step costs still
returns a cheapest path that breadth-first misses.
"""
import collections
import heapq
import random
import sys

rng, N = random.Random(0), 31
wall = {(x, y) for x in range(N) for y in range(N) if rng.random() < 0.2} - {(0, 0), (20, 20)}
cost = {(x, y): rng.randint(1, 9) for x in range(N) for y in range(N)}
def near(s): return [(s[0] + a, s[1] + b) for a, b in ((0, 1), (1, 0), (0, -1), (-1, 0)) if 0 <= s[0] + a < N and 0 <= s[1] + b < N and (s[0] + a, s[1] + b) not in wall]
def bfs(s, g):
    q, par, n = collections.deque([s]), {s: None}, 0
    while q:
        u = q.popleft(); n += 1
        if u == g: break
        for v in near(u):
            if v not in par: par[v] = u; q.append(v)
    path = [g]
    while par[path[-1]]: path.append(par[path[-1]])
    return n, len(path) - 1, sum(cost[v] for v in path[:-1])
def ids(s, g):
    n = 0
    for limit in range(1, 200):                                  # depth-limited search with a depth table, or the tree is hopeless
        best, stack = {s: 0}, [(s, 0)]
        while stack:
            u, d = stack.pop(); n += 1
            if u == g: return n, d
            if d < limit:
                for v in near(u):
                    if best.get(v, 999) > d + 1: best[v] = d + 1; stack.append((v, d + 1))
def ucs(s, g):
    q, done, n = [(0, s)], set(), 0
    while q:
        c, u = heapq.heappop(q)
        if u in done: continue
        done.add(u); n += 1
        if u == g: return n, c
        for v in near(u): heapq.heappush(q, (c + cost[v], v))
def both(s, g):
    seen, q, n = ({s: 0}, {g: 0}), ([s], [g]), 0
    while True:
        i = int(len(q[1]) < len(q[0])); new = []
        for u in q[i]:
            n += 1
            for v in near(u):
                if v not in seen[i]: seen[i][v] = seen[i][u] + 1; new.append(v)
        q = (new, q[1]) if i == 0 else (q[0], new); meet = seen[0].keys() & seen[1].keys()
        if meet: return n, min(seen[0][v] + seen[1][v] for v in meet)
s, g = (0, 0), (20, 20); b, i, u, t = bfs(s, g), ids(s, g), ucs(s, g), both(s, g)
print(f"breadth-first {b[0]} nodes, length {b[1]}, cost {b[2]}; iterative deepening {i[0]}, length {i[1]}; bidirectional {t[0]}, length {t[1]}; uniform-cost {u[0]}, cost {u[1]}")
ok = i[0] > 3 * b[0] and t[0] < b[0] and i[1] == b[1] == t[1] and u[1] < b[2]

print("PASS" if ok else "FAIL")
sys.exit(not ok)
