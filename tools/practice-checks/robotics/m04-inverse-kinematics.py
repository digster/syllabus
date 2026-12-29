# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""RO-01 M04 — how often iterative inverse kinematics works, and how many answers there are.

Checks: on a six-joint arm (UR5e link lengths) damped least squares from one random start
reaches a reachable pose most of the time and ten restarts always; the plain pseudoinverse
succeeds as often but asks for joint steps no arm could make; restarts find up to eight
distinct solutions away from singular poses.
"""
import sys

import numpy as np

DH = np.array([(0, .1625, np.pi / 2), (-.425, 0, 0), (-.3922, 0, 0), (0, .1333, np.pi / 2), (0, .0997, -np.pi / 2), (0, .0996, 0)])
def fk(Q):
    """Forward kinematics and Jacobians for a batch of configurations."""
    n = len(Q); T = np.tile(np.eye(4), (n, 1, 1)); axes, points = [], []
    for (a, d, al), t in zip(DH, Q.T):
        axes.append(T[:, :3, 2]); points.append(T[:, :3, 3]); c, s, ca, sa, o = np.cos(t), np.sin(t), np.cos(al), np.sin(al), np.zeros(n)
        A = np.array([[c, -s * ca, s * sa, a * c], [s, c * ca, -c * sa, a * s], [o, o + sa, o + ca, o + d], [o, o, o, o + 1]]).transpose(2, 0, 1); T = T @ A
    J = np.stack([np.concatenate([np.cross(z, T[:, :3, 3] - p), z], 1) for z, p in zip(axes, points)], 2)
    return T, J
def error(T, G):
    """Position error and rotation vector taking each pose to its goal, in the base frame."""
    E = G[:, :3, :3] @ T[:, :3, :3].transpose(0, 2, 1); c = np.clip((np.trace(E, axis1=1, axis2=2) - 1) / 2, -1, 1); t = np.arccos(c)
    v = np.stack([E[:, 2, 1] - E[:, 1, 2], E[:, 0, 2] - E[:, 2, 0], E[:, 1, 0] - E[:, 0, 1]], 1)
    return np.concatenate([G[:, :3, 3] - T[:, :3, 3], v * (t / np.maximum(2 * np.sin(t), 1e-9))[:, None]], 1)
def solve(Q, G, damping, steps=100, cap=0.5):
    biggest = np.zeros(len(Q))
    for _ in range(steps):
        T, J = fk(Q); e = error(T, G); JT = J.transpose(0, 2, 1)
        dq = (JT @ np.linalg.solve(J @ JT + (damping ** 2 + 1e-12) * np.eye(6), e[:, :, None]))[:, :, 0]
        dq = dq * np.minimum(1, cap / np.maximum(np.abs(dq).max(1), 1e-12))[:, None] if cap else dq
        Q = Q + dq; biggest = np.maximum(biggest, np.abs(dq).max(1))
    e = np.nan_to_num(error(fk(Q)[0], G), nan=9.0); return Q, (np.linalg.norm(e[:, :3], axis=1) < 1e-3) & (np.linalg.norm(e[:, 3:], axis=1) < 1e-2), biggest
rng = np.random.default_rng(0); goals, tries = 200, 60
G = np.repeat(fk(rng.uniform(-np.pi, np.pi, (goals, 6)))[0], tries, 0); Q0 = rng.uniform(-np.pi, np.pi, (goals * tries, 6))
Q, damped, _ = solve(Q0, G, 0.05); _, plain, wild = solve(Q0, G, 0.0, cap=None)
damped, plain = damped.reshape(goals, tries), plain.reshape(goals, tries)
one, ten, raw = damped.mean(), damped[:, :10].any(1).mean(), plain.mean()
print(f"one random start: damped least squares {one:.0%}, plain pseudoinverse {raw:.0%}; damped with ten restarts {ten:.1%}")
wild = np.median(wild); print(f"largest single joint step on the way, pseudoinverse: {wild:.0f} rad in the median run; damped: capped at 0.5")
Q, _, _ = solve(Q, G, 1e-4, steps=10)                                     # polish, so that equal solutions look equal
sv = np.linalg.svd(fk(Q)[1], compute_uv=False)[:, -1].reshape(goals, tries)
counts = []
for g in range(goals):
    if sv[g][damped[g]].min() < 0.02: continue                             # near a singularity solutions merge or smear
    kept = []
    for q in np.angle(np.exp(1j * Q.reshape(goals, tries, 6)[g][damped[g]])):
        if all(np.abs(np.angle(np.exp(1j * (q - k)))).max() > 0.05 for k in kept): kept.append(q)
    counts.append(len(kept))
print(f"distinct solutions found per pose: median {np.median(counts):.0f}, most {max(counts)}")
ok = 0.7 < one < 0.95 and ten > 0.99 and abs(raw - one) < 0.1 and wild > 10 and max(counts) == 8
print("PASS" if ok else "FAIL"); sys.exit(not ok)
