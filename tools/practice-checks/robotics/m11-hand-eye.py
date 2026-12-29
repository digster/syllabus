# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy", "opencv-python-headless"]
# ///
"""RO-01 M11 — hand-eye calibration, and the two ways to collect data that cannot work.

Checks: fifteen poses that rotate the hand about varied axes recover a camera mount to a
millimetre or two; the same number that rotate about one axis leave a direction undetermined
and the answer is off by centimetres or more; small rotations amplify the same noise.
"""
import sys

import cv2
import numpy as np
from scipy.spatial.transform import Rotation as R

rng = np.random.default_rng(0)
def pose(r, t): X = np.eye(4); X[:3, :3], X[:3, 3] = r.as_matrix(), t; return X
MOUNT, BOARD = pose(R.from_euler("xyz", [5, -10, 90], degrees=True), [0.05, -0.02, 0.08]), pose(R.from_euler("x", 175, degrees=True), [0.5, 0.0, 0.0])
def trial(kind, n=15):
    """Hand poses with 0.2 mm / 0.02 deg arm error and 0.5 mm / 0.1 deg board-detection error."""
    H, C = [], []
    for _ in range(n):
        if kind == "varied": rot = R.from_rotvec(np.radians(rng.uniform(15, 40)) * (lambda a: a / np.linalg.norm(a))(rng.normal(size=3)))
        elif kind == "small": rot = R.from_rotvec(np.radians(rng.uniform(1, 3)) * (lambda a: a / np.linalg.norm(a))(rng.normal(size=3)))
        else: rot = R.from_euler("z", rng.uniform(-60, 60), degrees=True)
        hand = pose(rot * R.from_euler("x", 180, degrees=True), rng.uniform([0.3, -0.2, 0.3], [0.7, 0.2, 0.5]))
        seen = np.linalg.inv(hand @ MOUNT) @ BOARD; jig = lambda X, d, a: X @ pose(R.from_rotvec(np.radians(a) * rng.normal(size=3)), d * rng.normal(size=3))
        H.append(jig(hand, 2e-4, 0.02)); C.append(jig(seen, 5e-4, 0.1))
    r, t = cv2.calibrateHandEye([h[:3, :3] for h in H], [h[:3, 3] for h in H], [c[:3, :3] for c in C], [c[:3, 3] for c in C], method=cv2.CALIB_HAND_EYE_PARK)
    if not np.all(np.isfinite(r)) or not np.all(np.isfinite(t)): return np.inf, np.inf
    return 1000 * np.linalg.norm(t[:, 0] - MOUNT[:3, 3]), np.degrees(np.arccos(np.clip((np.trace(r.T @ MOUNT[:3, :3]) - 1) / 2, -1, 1)))
E = {k: np.median([trial(k) for _ in range(60)], axis=0) for k in ("varied", "small", "one axis")}
for k, (mm, deg) in E.items(): print(f"   {k:<9} median error {mm:10.1f} mm {deg:7.2f} deg")
ok = E["varied"][0] < 3 and E["small"][0] > 5 * E["varied"][0] and E["one axis"][0] > 50
print("PASS" if ok else "FAIL"); sys.exit(not ok)
