# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy"]
# ///
"""RO-01 M09 — LQR on a cart-pole: how far from upright it works, and a swing-up that gets there.

Checks: the linear controller catches the pole from tens of degrees when force is unlimited
and from far fewer with a 10 N motor; from hanging it fails; an energy controller that hands
over near the top balances every time.
"""
import sys

import numpy as np
from scipy.linalg import solve_continuous_are

M, m, l, g = 1.0, 0.2, 0.5, 9.81                                          # cart, pole bob (kg), length (m)
def f(s, u):
    """State: cart position, angle from upright, and their rates."""
    x, t, v, w = s; S, C = np.sin(t), np.cos(t); a = (u + m * l * w * w * S - m * g * S * C) / (M + m * S * S)
    return np.array([v, w, a, (g * S - C * a) / l])
def step(s, u, h=0.005):
    k1 = f(s, u); k2 = f(s + h / 2 * k1, u); k3 = f(s + h / 2 * k2, u); return s + h / 6 * (k1 + 2 * k2 + 2 * k3 + f(s + h * k3, u))
A = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [0, -m * g / M, 0, 0], [0, (M + m) * g / (M * l), 0, 0]]); B = np.array([[0], [0], [1 / M], [-1 / (M * l)]])
C = np.hstack([np.linalg.matrix_power(A, k) @ B for k in range(4)]); Q, Rc = np.diag([1., 10., 1., 1.]), np.array([[0.1]])
K = (np.linalg.solve(Rc, B.T @ solve_continuous_are(A, B, Q, Rc)))[0]
wrap = lambda t: (t + np.pi) % (2 * np.pi) - np.pi
def run(angle, limit, swing=False, seconds=20):
    s, caught = np.array([0, np.radians(angle), 0, 0.0]), False
    for _ in range(int(seconds / 0.005)):
        e = np.array([s[0], wrap(s[1]), s[2], s[3]])
        if swing and not caught and not (abs(e[1]) < 0.35 and abs(e[3]) < 3):
            E = 0.5 * l * l * s[3] ** 2 + g * l * (np.cos(s[1]) - 1)         # zero when standing still upright
            a = 6 * E * s[3] * np.cos(s[1]) - 1.0 * s[0] - 1.0 * s[2]          # pump energy, drift back to the middle
            u = (M + m * np.sin(s[1]) ** 2) * a - m * l * s[3] ** 2 * np.sin(s[1]) + m * g * np.sin(s[1]) * np.cos(s[1])
        else: caught = swing; u = -K @ e
        s = step(s, np.clip(u, -limit, limit))
        if not np.all(np.abs(s) < 1e3): return False
    return abs(wrap(s[1])) < 0.02 and abs(s[3]) < 0.05
def widest(limit):
    good = 0
    for a in range(1, 90):
        if not run(a, limit, seconds=10): break
        good = a
    return good
free, weak = widest(np.inf), widest(10.0); starts = np.random.default_rng(0).uniform(-180, 180, 12)
up = [run(a, 10.0, swing=True) for a in np.r_[179.0, starts]]
print(f"rank of the controllability matrix: {np.linalg.matrix_rank(C)} of 4 states, with one motor")
print(f"LQR catches the pole from {free} deg with unlimited force, {weak} deg with 10 N; from hanging: {run(179, 10.0)}")
print(f"energy swing-up handing over to the same LQR, 10 N: balanced from {sum(up)} of {len(up)} starting angles")
ok = np.linalg.matrix_rank(C) == 4 and free > 45 and weak < free - 15 and not run(179, 10.0) and all(up)
print("PASS" if ok else "FAIL"); sys.exit(not ok)
