# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""RO-01 M08 — why a sampled controller cannot render an arbitrarily stiff wall.

Checks: a 1 kg hand with 2 Ns/m of friction pressed on a virtual spring sampled at 1 ms settles
while the stiffness is below 2b/T = 4,000 N/m and buzzes above it; 2 ms of extra delay cuts the
limit five-fold, to about b / (T/2 + delay) = 800 N/m.
"""
import sys

import numpy as np

def settles(K, T=1e-3, delay=0.0, b=2.0, m=1.0, push=5.0, seconds=8.0, sub=20):
    """Hand pushed against a wall at x = 0 whose force is computed once per sample and held."""
    x, v, held, h, amp = 1.2 * push / K, 0.0, 0.0, T / sub, []            # start pressed in, 20% too deep
    lag = round(delay / T); line = [0.0] * (lag + 1)
    for k in range(int(seconds / T)):
        line = [-K * max(x, 0.0)] + line[:-1]; held = line[-1]
        for _ in range(sub): v += h * (push + held - b * v) / m; x += h * v
        amp.append(abs(x - push / K))
    n = len(amp) // 8; return max(amp[-n:]) < max(amp[2 * n:3 * n]) or max(amp[-n:]) < 1e-3 * push / K
def limit(**k):
    lo, hi = 50.0, 50000.0
    for _ in range(14):
        mid = np.sqrt(lo * hi); lo, hi = (mid, hi) if settles(mid, **k) else (lo, mid)
    return lo
plain, late = limit(), limit(delay=2e-3)
print(f"stiffest wall that settles: {plain:,.0f} N/m at 1 ms (2b/T = {2 * 2 / 1e-3:,.0f}); {late:,.0f} N/m with 2 ms more delay (b/(T/2 + d) = {2 / 2.5e-3:,.0f})")
stiff, soft = 2e4, 300.0; print(f"a table 2 mm higher than the model says: {stiff * 2e-3:.0f} N from a position loop of {stiff:,.0f} N/m, {soft * 2e-3:.1f} N from an impedance of {soft:.0f} N/m")
ok = 0.8 < plain / 4000 < 1.25 and 0.8 < late / 800 < 1.25
print("PASS" if ok else "FAIL"); sys.exit(not ok)
