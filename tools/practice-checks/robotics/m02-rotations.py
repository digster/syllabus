# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy"]
# ///
"""RO-01 M02 — exp and log on SO(3), and three quiet ways to get a rotation wrong.

Checks: exp and log written from the textbook formula invert each other to 1e-9 for ordinary
angles and lose it near 180 degrees; averaging Euler angles is wrong by tens of degrees where
the manifold mean is right; swapping the quaternion order gives a valid, wrong rotation.
"""
import sys

import numpy as np
from scipy.spatial.transform import Rotation as R

hat = lambda w: np.array([[0, -w[2], w[1]], [w[2], 0, -w[0]], [-w[1], w[0], 0]])
def exp(w):
    t = np.linalg.norm(w)
    if t < 1e-8: return np.eye(3) + hat(w)
    K = hat(w / t); return np.eye(3) + np.sin(t) * K + (1 - np.cos(t)) * K @ K
def log(M):
    """The formula every textbook prints: divides by sin(angle)."""
    t = np.arccos(np.clip((np.trace(M) - 1) / 2, -1, 1))
    if t < 1e-8: return np.array([M[2, 1], M[0, 2], M[1, 0]])
    return t / (2 * np.sin(t)) * np.array([M[2, 1] - M[1, 2], M[0, 2] - M[2, 0], M[1, 0] - M[0, 1]])
rng = np.random.default_rng(0)
def worst(angle, n=2000):
    """Largest error of log(exp(w)) at one angle, in radians."""
    e = 0
    for _ in range(n):
        a = rng.normal(size=3); w = angle * a / np.linalg.norm(a); e = max(e, np.linalg.norm(log(exp(w)) - w))
    return e
print("worst round-trip error by angle:")
table = {}
for d in (1e-3, 1, 90, 170, 179.9, 179.9999, 179.999999):
    table[d] = worst(np.radians(d)); print(f"   {d:>11} deg   {table[d]:.1e} rad")

# averaging: two orientations 40 degrees apart that straddle a pitch of 90 degrees
errs = []
for _ in range(500):
    base = R.from_euler("zyx", [rng.uniform(-180, 180), rng.uniform(70, 90), rng.uniform(-180, 180)], degrees=True)
    a = rng.normal(size=3); half = R.from_rotvec(np.radians(20) * a / np.linalg.norm(a))
    A, B = base * half, base * half.inv()                                              # the true mean is base
    euler = R.from_euler("zyx", (A.as_euler("zyx") + B.as_euler("zyx")) / 2)
    errs.append((np.degrees((euler.inv() * base).magnitude()), np.degrees((R.concatenate([A, B]).mean().inv() * base).magnitude())))
euler_err, mean_err = np.median(errs, axis=0)
print(f"mean of two orientations 40 deg apart, pitch 70-90 deg: Euler average off by {euler_err:.0f} deg (median), manifold mean by {mean_err:.1e}")
q = R.random(2000, random_state=1); swapped = R.from_quat(q.as_quat()[:, [1, 2, 3, 0]])  # xyzw read as wxyz
off = np.degrees((swapped.inv() * q).magnitude()); print(f"quaternion read in the wrong order: still unit length, off by {np.median(off):.0f} deg (median)")
ok = table[90] < 1e-9 and table[170] < 1e-9 and table[179.999999] > 1e-3 and euler_err > 10 and mean_err < 1e-6 and np.median(off) > 60
print("PASS" if ok else "FAIL"); sys.exit(not ok)
