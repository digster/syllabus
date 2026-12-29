# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy"]
# ///
"""RO-01 M14 — how close iterative closest point has to start, and what a small residual proves.

Checks: from a start within 45 degrees ICP recovers the pose of a part seen from one side about nine
times in ten; from 90 degrees it fails about four times in ten, and from the opposite orientation always; a
threshold on the fit error at three times that of a right answer passes some wrong ones.
"""
import sys

import numpy as np
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation as R

rng = np.random.default_rng(0)
def surface(n):
    """Points on an L-shaped bracket, 10 x 6 x 4 cm, with outward normals."""
    pts, nrm = [], []
    for lo, hi in (((0, 0, 0), (.10, .04, .015)), ((0, 0, .015), (.02, .04, .06))):
        lo, hi = np.array(lo), np.array(hi); d = hi - lo
        for ax in range(3):
            for side in (0, 1):
                k = int(n * np.prod(np.delete(d, ax)) / 0.015); p = lo + rng.random((k, 3)) * d; p[:, ax] = (lo, hi)[side][ax]; v = np.zeros(3); v[ax] = 2 * side - 1
                pts.append(p); nrm.append(np.tile(v, (k, 1)))
    p, v = np.vstack(pts), np.vstack(nrm); return p - np.array([.04, .02, .02]), v
MODEL, _ = surface(4000); TREE = cKDTree(MODEL)
def fit(A, B):
    a, b = A.mean(0), B.mean(0); U, _, Vt = np.linalg.svd((A - a).T @ (B - b)); D = np.diag([1, 1, np.sign(np.linalg.det(Vt.T @ U.T))]); Q = Vt.T @ D @ U.T; return Q, b - Q @ a
def icp(scan, Q, t, steps=60):
    for _ in range(steps):
        d, i = TREE.query(scan @ Q.T + t); Q, t = fit(scan, MODEL[i])
    d, _ = TREE.query(scan @ Q.T + t); return Q, t, np.sqrt(np.mean(d ** 2))
def trial(angle):
    p, v = surface(1200); view = rng.normal(size=3); view /= np.linalg.norm(view); seen = p[v @ view > 0.1] + 0.0007 * rng.normal(size=(int((v @ view > 0.1).sum()), 3))
    true = R.random(random_state=int(rng.integers(1 << 30))); scan = true.inv().apply(seen)                 # the answer is: rotate by true, no shift
    a = rng.normal(size=3); start = R.from_rotvec(np.radians(angle) * a / np.linalg.norm(a)) * true
    Q, t, rms = icp(scan, start.as_matrix(), -(start.apply(scan).mean(0)) * 0.5); off = np.degrees((R.from_matrix(Q) * true.inv()).magnitude()); return off < 3 and np.linalg.norm(t) < 0.005, 1000 * rms
rates, wrong = {}, []
for a in (10, 20, 45, 90, 180):
    r = [trial(a) for _ in range(60)]; rates[a] = np.mean([x[0] for x in r]); wrong += [x[1] for x in r if not x[0]]
right = np.median([x[1] for x in (trial(5) for _ in range(30)) if x[0]])
print("success by starting error in degrees:", {k: f"{v:.0%}" for k, v in rates.items()})
print(f"fit error of a right answer {right:.1f} mm (median); of a wrong one {np.median(wrong):.1f} mm; {np.mean(np.array(wrong) < 3 * right):.0%} of the wrong ones pass a threshold of {3 * right:.1f} mm")
ok = rates[10] > 0.85 and rates[45] > 0.8 and 0.4 < rates[90] < 0.8 and rates[180] < 0.1 and 0.05 < np.mean(np.array(wrong) < 3 * right) < 0.4
print("PASS" if ok else "FAIL"); sys.exit(not ok)
