# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy"]
# ///
"""RO-01 M24 — why a second of robot motion makes bad tokens, one time step at a time.

Checks: binning each joint at each step into 256 levels gives 350 tokens for a one-second chunk at 50 Hz, and
"same as the step before" predicts a large share of them; a discrete cosine transform with rounding
says the same motion to the same accuracy in a fraction of the numbers, and the saving grows with
the control rate.
"""
import sys

import numpy as np
from scipy.fft import dct, idct

rng = np.random.default_rng(0); JOINTS = 7
def chunk(rate):
    """One second of smooth reaching: two minimum-jerk moves a joint, plus a little tremor, scaled to [-1, 1]."""
    t = np.arange(rate) / rate; out = np.zeros((rate, JOINTS))
    for j in range(JOINTS):
        out[:, j] = rng.uniform(-0.5, 0.5)
        for _ in range(2):
            s = np.clip((t - rng.uniform(-0.3, 0.7)) / rng.uniform(0.4, 1.0), 0, 1); out[:, j] += rng.normal(0, 0.25) * (10 * s ** 3 - 15 * s ** 4 + 6 * s ** 5)
        out[:, j] += 0.002 * np.sin(2 * np.pi * rng.uniform(6, 10) * t + rng.uniform(0, 6))
    return np.clip(out, -1, 1)
def study(rate, n=200):
    same, kept, e1, e2 = [], [], [], []
    for _ in range(n):
        A = chunk(rate); B = np.clip(((A + 1) / 2 * 255).round(), 0, 255); same.append(np.mean(B[1:] == B[:-1])); e1.append(np.sqrt(np.mean((B / 255 * 2 - 1 - A) ** 2)))
        step = 2 / 255 * np.sqrt(1.0); C = np.round(dct(A, axis=0, norm="ortho") / step); kept.append(np.count_nonzero(C)); e2.append(np.sqrt(np.mean((idct(C * step, axis=0, norm="ortho") - A) ** 2)))
    return np.mean(same), rate * JOINTS, np.mean(kept), np.mean(e1), np.mean(e2)
R = {r: study(r) for r in (10, 50, 200)}
for r, (same, tokens, kept, e1, e2) in R.items(): print(f"   {r:>3} Hz: {tokens:>4} binned tokens, {same:.0%} equal to the step before, error {1000 * e1:.1f}e-3; {kept:5.0f} non-zero DCT coefficients, error {1000 * e2:.1f}e-3")
ok = R[50][1] == 350 and R[200][0] > 0.6 > R[10][0] and R[50][2] < 350 / 3 and R[50][4] < 1.2 * R[50][3] and R[200][1] / R[200][2] > 2 * R[50][1] / R[50][2]
print("PASS" if ok else "FAIL"); sys.exit(not ok)
