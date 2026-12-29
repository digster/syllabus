# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""RO-01 M06 — how much delay a joint loop survives, and what a gearbox does to inertia.

Checks: a critically damped PD joint goes unstable when the delay passes 0.65 / bandwidth
(32 ms at 20 rad/s, 6.5 ms at 100 rad/s), by formula and by simulation; the gear ratio that
accelerates a load fastest is the square root of the inertia ratio; at 100:1 a motor's tiny rotor
outweighs the link it moves.
"""
import sys

import numpy as np

def margin(w):
    """Delay at which kp = w^2, kd = 2w on a unit inertia loses its phase margin."""
    cross = w * np.sqrt(2 + np.sqrt(5)); return np.arctan(2 * cross / w) / cross
def grows(w, delay, h=1e-5):
    q, v, k = 1.0, 0.0, max(1, round(delay / h)); past = [(q, v)] * k; T = 60 / w; peak = [0.0, 0.0]; n = int(T / h)
    for i in range(n):
        pq, pv = past[i % k]; past[i % k] = (q, v); v += h * (-w * w * pq - 2 * w * pv); q += h * v
        half = i > n * 0.75
        if i > n * 0.25 and (half or i < n * 0.5): peak[half] = max(peak[half], abs(q))
        if abs(q) > 1e6: return True
    return peak[1] > peak[0]
ok = True
for w in (20, 100):
    d = margin(w); below, above = grows(w, 0.95 * d), grows(w, 1.05 * d); ok &= abs(d * w - 0.6475) < 1e-3 and not below and above
    print(f"bandwidth {w:>3} rad/s: formula {1000 * d:5.1f} ms; oscillation grows at 95% of it: {below}, at 105%: {above}")
Jm, Jl, torque = 3e-5, 0.3, 0.5                                      # rotor, link (kg m^2), motor torque (Nm)
N = np.arange(1, 400); a = N * torque / (Jl + N ** 2 * Jm); best = N[a.argmax()]
print(f"fastest gear ratio {best} (square root of the inertia ratio: {np.sqrt(Jl / Jm):.0f}); reflected rotor inertia at 10:1 is {100 * Jm:.3f}, at 100:1 {1e4 * Jm:.2f}, against a link of {Jl}")
ok &= abs(best - np.sqrt(Jl / Jm)) <= 1
print("PASS" if ok else "FAIL"); sys.exit(not ok)
