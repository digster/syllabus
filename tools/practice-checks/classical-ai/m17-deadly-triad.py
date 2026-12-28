# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""AI-01 M17 — Baird's counterexample.

Checks: with function approximation, bootstrapping and off-policy updates together the
weights diverge although the true values are zero and representable; take any one of
the three away and they do not.
"""
import sys

import numpy as np

n, d, G, a = 7, 8, 0.99, 0.01
Phi = np.zeros((n, d)); Phi[:6, :6] = 2 * np.eye(6); Phi[:6, 7] = 1; Phi[6, 6], Phi[6, 7] = 1, 2
def run(features, bootstrap, off_policy, sweeps=1000):
    w = np.ones(features.shape[1]); w[min(6, len(w) - 1)] = 10
    mu = np.ones(n) / n if off_policy else np.eye(n)[6]          # the target policy always moves to state 7
    for _ in range(sweeps):
        v = features @ w; target = G * v[6] if bootstrap else np.zeros(n)          # expected updates, so no luck is involved
        w = w + a * (mu * (target - v)) @ features * n
    return np.abs(features @ w).max()
r = {"all three": run(Phi, True, True), "tabular instead of features": run(np.eye(n), True, True), "full returns instead of bootstrapping": run(Phi, False, True), "on-policy states": run(Phi, True, False)}
for k, v in r.items(): print(f"{k:40} largest value estimate after 1,000 sweeps {v:.3g} (truth 0)")
ok = r["all three"] > 100 and all(v < 12 for k, v in r.items() if k != "all three")

print("PASS" if ok else "FAIL")
sys.exit(not ok)
