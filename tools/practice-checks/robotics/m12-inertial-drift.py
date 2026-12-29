# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""RO-01 M12 — an IMU on its own, and the error-state filter that keeps it honest.

Checks: a gyroscope bias of 10 degrees an hour puts dead reckoning off by g*b*t^3/6, about 17 m
after one minute and 140 m after two; an error-state Kalman filter on rotation, velocity,
position and both biases, corrected by a 1 Hz position fix, stays within centimetres and finds
the horizontal gyro bias, while the bias about gravity is found only if the robot accelerates.
"""
import sys

import numpy as np

G, H = np.array([0, 0, -9.81]), 0.01                                        # gravity; 100 Hz
hat = lambda w: np.array([[0, -w[2], w[1]], [w[2], 0, -w[0]], [-w[1], w[0], 0]])
def exp(w):
    t = np.linalg.norm(w)
    if t < 1e-12: return np.eye(3)
    K = hat(w / t); return np.eye(3) + np.sin(t) * K + (1 - np.cos(t)) * K @ K
bias = np.radians(10) / 3600                                                 # 10 deg/h in rad/s
def drift(seconds):
    R, v, p = np.eye(3), np.zeros(3), np.zeros(3)
    for _ in range(int(seconds / H)): R = R @ exp(np.array([bias, 0, 0]) * H); a = R @ -G + G; p = p + H * v; v = v + H * a
    return np.linalg.norm(p)
D = {t: (drift(t), 9.81 * bias * t ** 3 / 6) for t in (10, 60, 120)}
print("dead reckoning at rest, metres of drift (simulated, g b t^3 / 6):", {t: tuple(round(x, 2) for x in v) for t, v in D.items()})
def filtered(moving, seconds=120, seed=0):
    rng = np.random.default_rng(seed); bg, ba = np.radians([200, -150, 180]) / 3600, np.array([0.02, -0.03, 0.01]); sg, sa = 1e-4, 1e-3
    R, v, p, bgh, bah, P = exp(np.array([0.02, -0.01, 0.0])), np.zeros(3), np.zeros(3), np.zeros(3), np.zeros(3), np.diag([1e-3] * 3 + [1e-4] * 3 + [1e-4] * 3 + [2e-6] * 3 + [1e-2] * 3)
    I = np.eye(3); Rt, vt, pt = np.eye(3), np.zeros(3), np.zeros(3); worst = 0
    for k in range(int(seconds / H)):
        a_true = 2 * np.array([np.sin(0.7 * k * H), np.cos(0.9 * k * H), 0]) if moving else np.zeros(3)
        gyro, acc = bg + sg / np.sqrt(H) * rng.normal(size=3), Rt.T @ (a_true - G) + ba + sa / np.sqrt(H) * rng.normal(size=3)
        pt = pt + H * vt + H * H / 2 * a_true; vt = vt + H * a_true
        am = acc - bah; F = np.eye(15); F[0:3, 0:3] = exp(-(gyro - bgh) * H); F[0:3, 9:12] = -I * H; F[3:6, 0:3] = -R @ hat(am) * H; F[3:6, 12:15] = -R * H; F[6:9, 3:6] = I * H
        aw = R @ am + G; p = p + H * v + H * H / 2 * aw; v = v + H * aw; R = R @ exp((gyro - bgh) * H)
        P = F @ P @ F.T + np.diag([sg ** 2 * H] * 3 + [sa ** 2 * H] * 3 + [0] * 3 + [1e-16] * 3 + [1e-12] * 3)
        if k % 100 == 99:
            Hm = np.zeros((3, 15)); Hm[:, 6:9] = I; S = P[6:9, 6:9] + 1e-4 * I; Kg = P @ Hm.T @ np.linalg.inv(S); d = Kg @ (pt + 0.01 * rng.normal(size=3) - p)
            R, v, p, bgh, bah = R @ exp(d[:3]), v + d[3:6], p + d[6:9], bgh + d[9:12], bah + d[12:15]; J = np.eye(15) - Kg @ Hm; P = J @ P @ J.T + Kg @ Kg.T * 1e-4
        if k * H > 60: worst = max(worst, np.linalg.norm(p - pt))
    return worst, np.degrees(np.abs(bgh - bg)) * 3600, np.degrees(np.sqrt(np.diag(P)[9:12])) * 3600
moving, still = filtered(True), filtered(False)
print(f"with a 1 Hz position fix: worst position error after the first minute {moving[0]:.3f} m moving, {still[0]:.3f} m at rest")
print("uncertainty left in the gyro bias, deg/h about x, y, z:  moving", np.round(moving[2], 1), " at rest", np.round(still[2], 1), " (started at", round(np.degrees(np.sqrt(2e-6)) * 3600), ")")
ok = all(abs(a / b - 1) < 0.02 for a, b in D.values()) and moving[0] < 0.1 and moving[2].max() < 30 and still[2][2] > 5 * still[2][:2].max()
print("PASS" if ok else "FAIL"); sys.exit(not ok)
