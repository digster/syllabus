# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""RO-01 M07 — four controllers on a two-link arm, with the right model and a wrong one.

Checks: PD alone sags under gravity; gravity compensation removes the sag and still lags on a
fast move; computed torque tracks almost perfectly with the right model; an unmodelled 1 kg in
the hand brings the sag back for all three, and integral action removes it at rest.
"""
import sys

import numpy as np

L, MASS, G = 0.5, (4.0, 3.0), 9.81                                      # two 0.5 m links, uniform rods
def model(q, v, load):
    """Mass matrix, velocity terms and gravity of the arm with a point load in the hand."""
    m1, m2 = MASS; c2, s2 = np.cos(q[1]), np.sin(q[1]); I = lambda m: m * L * L / 3
    a = I(m1) + (m2 + load) * L * L; b = I(m2) + load * L * L; h = (m2 / 2 + load) * L * L
    M = np.array([[a + b + 2 * h * c2, b + h * c2], [b + h * c2, b]]); C = h * s2 * np.array([-v[1] * (2 * v[0] + v[1]), v[0] ** 2])
    g2 = (m2 / 2 + load) * G * L * np.cos(q.sum()); return M, C, np.array([(m1 / 2 + m2 + load) * G * L * np.cos(q[0]) + g2, g2])
KP, KD, KI = np.array([400., 200.]), np.array([40., 20.]), np.array([800., 400.])
def run(kind, load, moving, h=1e-3, T=6.0):
    """Hold a pose, or follow a 1 Hz swing; returns the error in degrees, at the end or on average."""
    ref = (lambda t: (np.array([0.3, 0.6]) + 0.5 * np.sin(2 * np.pi * t), np.pi * np.cos(2 * np.pi * t) * np.ones(2), -2 * np.pi ** 2 * np.sin(2 * np.pi * t) * np.ones(2))) if moving else (lambda t: (np.array([0.3, 0.6]), np.zeros(2), np.zeros(2)))
    q, v, _ = ref(0); q, v, acc, errs = q.copy(), v.copy(), np.zeros(2), []
    for k in range(int(T / h)):
        r, rd, rdd = ref(k * h); e, ed = r - q, rd - v; acc += h * e; M0, C0, g0 = model(q, v, 0.0)
        u = KP * e + KD * ed
        if kind in ("PD+gravity", "PID+gravity"): u = u + g0
        if kind == "PID+gravity": u = u + KI * acc
        if kind == "computed torque": u = M0 @ (rdd + 400 * e + 40 * ed) + C0 + g0
        M, C, g = model(q, v, load); v = v + h * np.linalg.solve(M, u - C - g); q = q + h * v; errs.append(np.degrees(np.abs(e).max()))
    return np.sqrt(np.mean(np.square(errs[len(errs) // 2:]))) if moving else errs[-1]
R = {(k, load, mv): run(k, load, mv) for k in ("PD", "PD+gravity", "computed torque", "PID+gravity") for load in (0.0, 1.0) for mv in (False, True)}
print("largest joint error in degrees     hold, right model   swing, right model   hold, +1 kg   swing, +1 kg")
for k in ("PD", "PD+gravity", "computed torque", "PID+gravity"): print(f"   {k:<16}" + "".join(f"{R[k, a, b]:>18.2f}" for a, b in ((0., False), (0., True), (1., False), (1., True))))
ok = (R["PD", 0., False] > 2 and R["PD+gravity", 0., False] < 0.01 and R["PD+gravity", 0., True] > 3 and R["computed torque", 0., True] < 0.1
      and R["computed torque", 1., False] > 1 and R["PID+gravity", 1., False] < 0.05)
print("PASS" if ok else "FAIL"); sys.exit(not ok)
