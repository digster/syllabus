# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy"]
# ///
"""RO-01 M18 — trajectory optimisation needs many starts.

Checks: a planar four-joint arm among discs, optimised from the straight line in joint space, ends in
collision on a large share of problems whose ends are free; the best of twelve curved starts solves
most of the rest; what the optimiser reports as converged is often a path through an obstacle.
"""
import sys

import numpy as np
from scipy.optimize import minimize

LINK, JOINTS, STEPS, CLEAR = 0.3, 4, 20, 0.05; PER = 4                       # metres, joints, inner waypoints, margin, points a link
def points(Q):
    """Sample points on every link for each configuration, and their Jacobians."""
    A = np.cumsum(Q, 1); c, s = LINK * np.cos(A), LINK * np.sin(A); P, J = [], []
    for k in range(JOINTS):
        for u in np.arange(1, PER + 1) / PER:
            x, y, jx, jy = u * c[:, k] + c[:, :k].sum(1), u * s[:, k] + s[:, :k].sum(1), np.zeros((len(Q), JOINTS)), np.zeros((len(Q), JOINTS))
            for j in range(k + 1): jx[:, j] = -(u * s[:, k] + s[:, j:k].sum(1)); jy[:, j] = u * c[:, k] + c[:, j:k].sum(1)
            P.append(np.stack([x, y], 1)); J.append(np.stack([jx, jy], 1))
    return np.stack(P, 1), np.stack(J, 1)
def cost(z, a, b, C, r):
    Q = z.reshape(STEPS, JOINTS); full = np.vstack([a, Q, b]); D = np.diff(full, axis=0); val = (STEPS + 1) * (D ** 2).sum(); grad = 2 * (STEPS + 1) * (D[:-1] - D[1:])
    P, J = points(Q); gap = P[:, :, None] - C; dist = np.linalg.norm(gap, axis=3); h = np.maximum(r + CLEAR - dist, 0); val += 400 * (h ** 2).sum()
    push = (-800 * h / np.maximum(dist, 1e-9))[..., None] * gap; return val, (grad + np.einsum("tkc,tkcj->tj", push.sum(2), J)).ravel()
def free(Q, C, r): return (np.linalg.norm(points(Q)[0][:, :, None] - C, axis=3) > r).all()
def solve(a, b, C, r, bend):
    t = np.linspace(0, 1, STEPS + 2)[:, None]; start = (a + (b - a) * t + np.sin(np.pi * t) * bend)[1:-1]
    o = minimize(cost, start.ravel(), (a, b, C, r), jac=True, method="L-BFGS-B", options={"maxiter": 150}); full = np.vstack([a, o.x.reshape(STEPS, JOINTS), b])
    fine = np.vstack([np.linspace(p, q, 6) for p, q in zip(full[:-1], full[1:])]); return free(fine, C, r), o.success
rng = np.random.default_rng(0); one, many, claimed, n = 0, 0, 0, 0
while n < 40:
    k = 5; ang = rng.uniform(0, 2 * np.pi, k); rad = rng.uniform(0.45, 1.0, k); C = np.stack([rad * np.cos(ang), rad * np.sin(ang)], 1); r = rng.uniform(0.08, 0.15, k)
    a, b = rng.uniform(-np.pi, np.pi, (2, JOINTS)) * np.array([1, .8, .8, .8])
    if not (free(a[None], C, r - 0 + CLEAR) and free(b[None], C, r + CLEAR)): continue
    n += 1; good, conv = solve(a, b, C, r, 0.0); one += good; claimed += conv and not good
    many += good or any(solve(a, b, C, r, rng.normal(0, 1.2, JOINTS))[0] for _ in range(11))
print(f"collision-free from the straight line: {one}/{n}; from the best of twelve starts: {many}/{n}; reported converged but in collision: {claimed}")
ok = one < 0.8 * n and many >= one + 5 and claimed >= 3
print("PASS" if ok else "FAIL"); sys.exit(not ok)
