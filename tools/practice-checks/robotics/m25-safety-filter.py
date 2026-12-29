# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""RO-01 M25 — a safety filter that respects the brakes, and one that does not.

Checks: a filter that only limits speed near a wall lets a robot with finite brakes hit it; one built on the
stopping distance never does, whatever the policy asks for; 100 ms of unmodelled delay breaks
the second too; allowing for a little over twice the delay repairs it, once for the distance
covered and once for the speed still being gained; the
separation a standard asks for grows with the square of robot speed.
"""
import sys

import numpy as np

BRAKE, DT = 2.0, 0.01                                                     # m/s^2, s
def run(kind, seed, delay=0.0, allow=0.0, seconds=20):
    """A policy that changes its mind every half second drives toward a wall at 5 m; returns the closest gap."""
    rng = np.random.default_rng(seed); x, v, near, want = 0.0, 0.0, 9.0, 0.0; line = [0.0] * (round(delay / DT) + 1)
    for k in range(int(seconds / DT)):
        if k % 50 == 0: want = rng.uniform(-0.5, 2.0)
        gap, a = 5.0 - x, np.clip((want - v) / 0.1, -BRAKE, BRAKE)
        if kind == "speed": a = min(a, max(-BRAKE, (4.0 * gap - v) / DT))                         # speed at most 4 x gap
        if kind == "stopping":
            c, room = allow + DT, max(gap - 0.03, 0.0)                                             # next step must still be able to stop
            a = min(a, max(-BRAKE, (BRAKE * (np.sqrt(c * c + 2 * room / BRAKE) - c) - v) / DT))
        line.append(a); v = max(-1.0, v + DT * line.pop(0)); x += DT * v; near = min(near, 5.0 - x)
    return near
def worst(*a, **k): return min(run(*a, seed=s, **k) for s in range(60))
W = {"speed limit near the wall": worst("speed"), "stopping distance": worst("stopping"), "same, 100 ms late": worst("stopping", delay=0.1), "same, delay allowed for": worst("stopping", delay=0.1, allow=0.25)}
for k, v in W.items(): print(f"   {k:<26} smallest gap {100 * v:6.1f} cm")
sep = lambda vr, vh=1.6, tr=0.1, slack=0.1: vh * (tr + vr / BRAKE) + vr * tr + vr ** 2 / (2 * BRAKE) + slack; S = {v: round(sep(v), 2) for v in (0.25, 0.5, 1.0, 2.0)}; print("separation needed from a person walking at 1.6 m/s, by robot speed (m/s: m):", S)
a, b, c, d = W.values(); ok = a < 0 and b > 0 and c < 0 and d > 0 and S[2.0] > 2 * S[1.0]
print("PASS" if ok else "FAIL"); sys.exit(not ok)
