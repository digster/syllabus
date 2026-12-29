# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""RO-01 M19 — following a path with a lookahead point, and what delay does to the choice.

Checks: a robot at 1 m/s round a right-angled route cuts corners more the further ahead it looks;
with 0.3 s of delay a short lookahead weaves off the path, and the best lookahead goes from about 0.3 m
to about 0.9 m, which was corner-cutting before.
"""
import sys

import numpy as np

corners = np.array([[0, 0], [6, 0], [6, 5], [12, 5], [12, 0], [18, 0]], float)
PATH = np.vstack([np.linspace(a, b, 200, endpoint=False) for a, b in zip(corners[:-1], corners[1:])] + [corners[-1:]])
def drive(look, delay, v=1.0, h=0.02):
    """Largest and root-mean-square distance from the path, in metres; infinite if it loses the path."""
    x, y, th, i, line, errs = 0.0, 0.0, 0.0, 0, [0.0] * (round(delay / h) + 1), []
    for _ in range(int(90 / h)):
        d = np.hypot(PATH[i:i + 300, 0] - x, PATH[i:i + 300, 1] - y); i += int(d.argmin()); errs.append(d.min())
        if errs[-1] > 2: return np.inf, np.inf
        if i >= len(PATH) - 5: return max(errs), np.sqrt(np.mean(np.square(errs)))
        j = i + int(np.argmax(np.hypot(PATH[i:, 0] - x, PATH[i:, 1] - y) >= look)) if np.hypot(*(PATH[-1] - (x, y))) > look else len(PATH) - 1
        dx, dy = PATH[j] - (x, y); side = -np.sin(th) * dx + np.cos(th) * dy; curve = 2 * side / max(dx * dx + dy * dy, 1e-6)
        line.append(np.clip(v * curve, -3, 3)); om = line.pop(0); x, y, th = x + h * v * np.cos(th), y + h * v * np.sin(th), th + h * om
    return np.inf, np.inf
looks = (0.2, 0.3, 0.45, 0.6, 0.9, 1.3, 2.0); best = {}
for delay in (0.0, 0.3):
    r = [drive(L, delay)[1] for L in looks]; best[delay] = looks[int(np.argmin(r))]
    print(f"delay {delay:.1f} s, RMS error by lookahead (m):", {L: round(float(e), 3) for L, e in zip(looks, r)}, "best", best[delay])
ok = best[0.0] <= 0.45 and best[0.3] >= 0.9 and drive(2.0, 0.0)[1] > 5 * drive(best[0.0], 0.0)[1] and drive(best[0.0], 0.3)[1] > 5 * drive(best[0.3], 0.3)[1]
print("PASS" if ok else "FAIL"); sys.exit(not ok)
