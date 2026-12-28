# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""AI-04 M05 — when a smaller, overtrained model is the cheaper choice.

Checks: with Chinchilla's fitted loss surface and equal loss as the constraint, the
cost-minimising model shrinks steadily as expected traffic grows, and there is a
traffic level beyond which half the parameters with more tokens is cheaper.
"""
import sys

import numpy as np

# Hoffmann et al.'s fitted form as re-estimated by Besiroglu et al. (2024): L = E + A / N**a + B / D**b
E, A, B, a, b = 1.8172, 482.01, 2085.43, 0.3478, 0.3658
N0, D0 = 10e9, 200e9                                             # a 10B model at 20 tokens per parameter
target = E + A / N0 ** a + B / D0 ** b
N = np.logspace(9.3, 10.6, 400); left = target - E - A / N ** a
N, left = N[left > 0], left[left > 0]; D = (B / left) ** (1 / b)
train = 6 * N * D
half = np.argmin(abs(N - N0 / 2))
print(f"same loss as 10B/200B tokens at 5B needs {D[half] / 1e9:.0f}B tokens ({D[half] / N[half]:.0f} per parameter)")
best = []
for served in (0, 1e10, 1e11, 1e12, 1e13, 1e14):
    i = np.argmin(train + 2 * N * served); best.append(N[i]); print(f"{served:8.0e} tokens served: cheapest at {N[i] / 1e9:.1f}B parameters, {D[i] / N[i]:.0f} training tokens per parameter")
cross = (train[half] - 6 * N0 * D0) / (2 * (N0 - N[half])); print(f"the 5B model becomes cheaper than the 10B one after {cross:.1e} tokens served")
ok = all(p >= q for p, q in zip(best, best[1:])) and best[-1] < 0.7 * best[0] and 0 < cross < 1e14

print("PASS" if ok else "FAIL")
sys.exit(not ok)
