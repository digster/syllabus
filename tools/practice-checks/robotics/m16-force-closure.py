# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy"]
# ///
"""RO-01 M16 — two fingers on a flat part: force closure by linear program and by eye.

Checks: over 2,000 random pairs of contacts the linear program agrees with Nguyen's test (the line
between the fingers lies inside both friction cones); the share of grasps that hold grows
steeply with friction; seven in eight of the grasps that pass at friction 0.5 fail if it is
really 0.2, and none of the tenth with the widest margin do.
"""
import sys

import numpy as np
from scipy.optimize import linprog

rng = np.random.default_rng(0); A, B = 0.04, 0.025                         # half-axes of an elliptical part, metres
def contact(s): p = np.array([A * np.cos(s), B * np.sin(s)]); n = -np.array([np.cos(s) / A, np.sin(s) / B]); return p, n / np.linalg.norm(n)
def cone(n, mu): t = np.array([-n[1], n[0]]); return [n + mu * t, n - mu * t]
def wrenches(pair, mu): return np.array([[f[0], f[1], (p[0] * f[1] - p[1] * f[0]) / A] for p, n in pair for f in cone(n, mu)]).T
def closed(pair, mu):
    """Force closure: the edges span the plane's three wrenches and some strictly positive mix is zero."""
    W = wrenches(pair, mu)
    if np.linalg.matrix_rank(W, tol=1e-9) < 3: return False
    r = linprog(np.zeros(4), A_eq=W, b_eq=np.zeros(3), bounds=[(1, None)] * 4); return r.status == 0
def margin(pair, mu=0.0):
    """Angle in degrees by which the connecting line clears the nearer cone edge (friction mu)."""
    (p, n), (q, m) = pair; d = (q - p) / np.linalg.norm(q - p); return np.degrees(np.arctan(mu) - max(np.arccos(np.clip(d @ n, -1, 1)), np.arccos(np.clip(-d @ m, -1, 1))))
pairs = [(contact(a), contact(b)) for a, b in rng.uniform(0, 2 * np.pi, (2000, 2))]
agree = np.mean([closed(p, 0.5) == (margin(p, 0.5) > 0) for p in pairs]); share = {mu: np.mean([margin(p, mu) > 0 for p in pairs]) for mu in (0.1, 0.2, 0.5, 1.0)}
print(f"linear program and geometric test agree on {agree:.1%} of 2,000 grasps"); print("share of random grasps in force closure, by friction:", {k: f"{v:.0%}" for k, v in share.items()})
good = [p for p in pairs if margin(p, 0.5) > 0]; survive = np.mean([margin(p, 0.2) > 0 for p in good]); good.sort(key=lambda p: -margin(p, 0.5)); best = np.mean([margin(p, 0.2) > 0 for p in good[:len(good) // 10]])
print(f"of those that hold at 0.5, {survive:.0%} still hold at 0.2; of the tenth with the widest margin, {best:.0%}")
ok = agree > 0.999 and share[1.0] > 3 * share[0.2] and survive < 0.25 and best > 0.95
print("PASS" if ok else "FAIL"); sys.exit(not ok)
