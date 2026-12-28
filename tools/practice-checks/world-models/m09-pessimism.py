# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""AI-06 M09 — an offline model with and without a penalty for ensemble disagreement.

A 12x12 grid whose recorded data cover only a corridor. Each ensemble member fills in
what it never saw with its own guess, and the unrecorded interior is worse than any of
them imagines. Checks: without a penalty the planner lives on actions nobody recorded and
does worst; every penalty helps; and the largest keeps it inside the data, where it can
do no better than the behaviour that produced the data.
"""
import sys

import numpy as np

n, A, g = 12, [(0, 1), (1, 0), (0, -1), (-1, 0)], 0.97; rng = np.random.default_rng(0); S = n * n; goal = S - 1
idx = lambda r, c: r * n + c
def true_step(s, a, rng):
    r, c = divmod(s, n); dr, dc = A[a] if rng.random() > 0.1 else A[rng.integers(4)]; return idx(min(max(r + dr, 0), n - 1), min(max(c + dc, 0), n - 1))
R = np.full(S, -0.02); R[goal] = 1.0; pit = [idx(r, c) for r in range(3, n) for c in range(0, n - 3)]; R[pit] = -0.3          # the unrecorded interior is bad, and nobody recorded that
counts = np.zeros((S, 4, S)); seen_r = np.zeros(S, bool)
for ep in range(400):
    s = 0
    for t in range(60):
        r, c = divmod(s, n); a = (0 if c < n - 2 else 1) if rng.random() < 0.7 else rng.integers(4); z = true_step(s, a, rng)
        if z in pit: break
        counts[s, a, z] += 1; seen_r[z] = True; s = z
        if s == goal: break
def solve(P, r, iters=400):
    V = np.zeros(S)
    for _ in range(iters): Q = r + g * P @ V; Q[goal] = 0; V = Q.max(1)
    return Q.argmax(1)
def score(pi, rng, k=400):
    tot = 0
    for _ in range(k):
        s, d = 0, 1.0
        for t in range(80):
            z = true_step(s, pi[s], rng); tot += d * R[z]; d *= g; s = z
            if s == goal: break
    return tot / k
members = []
for k in range(5):
    q = np.random.default_rng(k + 1); P, r = np.zeros((S, 4, S)), np.where(seen_r, R, q.normal(0, 0.15, S))
    for s in range(S):
        for a in range(4):
            c = counts[s, a]; tot = c.sum()
            if tot: smp = q.multinomial(int(tot), c / tot); P[s, a] = smp / tot
            else: rr, cc = divmod(s, n); m = q.integers(4); P[s, a, idx(min(max(rr + A[m][0], 0), n - 1), min(max(cc + A[m][1], 0), n - 1))] = 1.0
    members.append((P, r))
Pm = sum(P for P, _ in members) / 5; rew = np.stack([P @ r for P, r in members]); u = rew.std(0) + 0.5 * np.abs(np.stack([P for P, _ in members]) - Pm).sum(3).mean(0); off = counts.sum(2) == 0; out = {}
for lam in (0, 0.1, 1, 5, 50):
    pi = solve(Pm, rew.mean(0) - lam * u); e = np.random.default_rng(9); s, v = 0, 0
    for t in range(60): v += off[s, pi[s]]; s = true_step(s, pi[s], e)
    out[lam] = score(pi, e); print(f"penalty {lam:4}: real return {out[lam]:6.3f}, unrecorded actions chosen in one episode {v}")
behave = np.array([0 if s % n < n - 2 else 1 for s in range(S)]); base = score(behave, np.random.default_rng(9)); print(f"recorded behaviour without its random moves: {base:.3f}")
ok = out[0] == min(out.values()) and out[0.1] > out[0] + 1 and out[50] > out[5] and out[50] <= base + 0.05

print("PASS" if ok else "FAIL")
sys.exit(not ok)
