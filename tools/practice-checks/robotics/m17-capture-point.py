# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""RO-01 M17 — standing, falling and stepping on the linear inverted pendulum.

Checks: with the mass 0.9 m up and 10 cm of foot either side, a push of up to omega * 0.1 = 0.33 m/s
can be caught without a step and a harder one cannot; a step placed on the capture point stops the
robot, and one 2 cm short falls; waiting 0.3 s before the foot lands multiplies the
distance to be stepped by 2.7.
"""
import sys

import numpy as np

G, Z, FOOT = 9.81, 0.9, 0.10; w = np.sqrt(G / Z)
def stands(v, foot=0.0, x=0.0, half=FOOT, control=True, seconds=6.0, h=1e-3):
    """Mass at x moving at v over a foot; the centre of pressure may move anywhere under the sole."""
    for _ in range(int(seconds / h)):
        capture = x + v / w; cop = np.clip(foot + 3.0 * (capture - foot), foot - half, foot + half) if control else foot
        a = w * w * (x - cop); x, v = x + h * v + h * h / 2 * a, v + h * a
        if abs(x - foot) > 1.0: return False
    return True
lo, hi = 0.0, 1.0
for _ in range(20): mid = (lo + hi) / 2; lo, hi = (mid, hi) if stands(mid) else (lo, mid)
print(f"omega = {w:.2f} 1/s; hardest push caught without stepping {lo:.3f} m/s (omega x half a foot = {w * FOOT:.3f})")
v0 = 0.8; at = v0 / w; point = lambda miss: stands(v0, foot=at - miss, half=0.0, control=False, seconds=2.0)
def drift(miss, seconds=1.5, h=1e-4):
    x, v = 0.0, v0
    for _ in range(int(seconds / h)): a = w * w * (x - at + miss); x, v = x + h * v + h * h / 2 * a, v + h * a
    return x - (at - miss)
print(f"push of {v0} m/s: capture point {at:.3f} m ahead; mass relative to a point foot 1.5 s later: {drift(0):+.2f} m on it, {drift(0.02):+.2f} m if the foot is 2 cm short")
growth = np.exp(0.3 * w); step = {v: at_v * growth for v, at_v in ((v, v / w) for v in (0.4, 0.8, 1.2))}
print(f"a 0.3 s step time multiplies the capture distance by {growth:.1f}:", {k: f"{x:.2f} m" for k, x in step.items()}, f"; a 2 cm error doubles every {1000 * np.log(2) / w:.0f} ms")
ok = abs(lo / (w * FOOT) - 1) < 0.02 and abs(drift(0)) < 0.03 and drift(0.02) > 1.0 and 2.6 < growth < 2.8
print("PASS" if ok else "FAIL"); sys.exit(not ok)
