# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""RO-01 M03 — a Jacobian checked against finite differences, and what a singularity costs.

Checks: the geometric Jacobian of a six-joint arm (UR5e link lengths) matches finite
differences to 1e-6; for a two-link arm with unit links the elbow speed needed to move the
hand outward at 0.1 m/s follows 0.1 / sin(bend / 2), from 0.14 rad/s bent at 90 degrees to 11.5 at 1 degree, while the
torque needed to hold a push along the arm falls towards nothing.
"""
import sys

import numpy as np

DH = [(0, .1625, np.pi / 2), (-.425, 0, 0), (-.3922, 0, 0), (0, .1333, np.pi / 2), (0, .0997, -np.pi / 2), (0, .0996, 0)]
def frames(q):
    T, out = np.eye(4), [np.eye(4)]
    for (a, d, al), t in zip(DH, q):
        c, s, ca, sa = np.cos(t), np.sin(t), np.cos(al), np.sin(al)
        T = T @ np.array([[c, -s * ca, s * sa, a * c], [s, c * ca, -c * sa, a * s], [0, sa, ca, d], [0, 0, 0, 1]]); out.append(T)
    return out
def jacobian(q):
    F = frames(q); p = F[-1][:3, 3]
    return np.array([np.r_[np.cross(f[:3, 2], p - f[:3, 3]), f[:3, 2]] for f in F[:-1]]).T
def numeric(q, h=1e-6):
    cols = []
    for i in range(6):
        d = np.eye(6)[i] * h; A, B = frames(q + d)[-1], frames(q - d)[-1]; W = (A[:3, :3] - B[:3, :3]) / (2 * h) @ frames(q)[-1][:3, :3].T
        cols.append(np.r_[(A[:3, 3] - B[:3, 3]) / (2 * h), W[2, 1], W[0, 2], W[1, 0]])
    return np.array(cols).T
rng = np.random.default_rng(0); err = max(np.abs(jacobian(q) - numeric(q)).max() for q in rng.uniform(-np.pi, np.pi, (200, 6)))
print(f"six-joint Jacobian against finite differences, 200 poses: worst entry differs by {err:.1e}")

J2 = lambda q: np.array([[-np.sin(q[0]) - np.sin(q.sum()), -np.sin(q.sum())], [np.cos(q[0]) + np.cos(q.sum()), np.cos(q.sum())]])
rows = {}
for bend in (90, 30, 10, 1):
    b = np.radians(bend); q = np.array([-b / 2, b]); qd = np.linalg.solve(J2(q), [0.1, 0]); tau = J2(q).T @ [100, 0]
    rows[bend] = (abs(qd[1]), abs(tau[1])); print(f"   elbow bent {bend:>2} deg: elbow {abs(qd[1]):6.2f} rad/s to move out at 0.1 m/s; {abs(tau[1]):5.1f} Nm holds a 100 N push along the arm; w = {abs(np.linalg.det(J2(q))):.3f}")
ok = err < 1e-6 and all(abs(rows[b][0] - 0.1 / np.sin(np.radians(b) / 2)) < 1e-9 for b in rows) and rows[1][1] < 1
print("PASS" if ok else "FAIL"); sys.exit(not ok)
