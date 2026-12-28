# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""AI-06 M02 — planning with a wrong model, open-loop against re-planning.

Checks: with the true dynamics re-planning always swings the pendulum up; as the planner's
mass and friction drift from the truth the open-loop plan fails first; re-planning
absorbs an error of 10% entirely and 30% mostly, and at 50% it fails too.
"""
import sys

import numpy as np

DT, MAXU, H, N = 0.05, 4.0, 70, 400
def step(s, u, m, b):
    th, w = s[..., 0], s[..., 1]
    w = w + DT * (15 * np.sin(th) + 3 * (np.clip(u, -MAXU, MAXU) - b * w) / m)         # th = 0 is upright, unit length, g = 10
    return np.stack([th + DT * w, np.clip(w, -8, 8)], -1)
def cost(s): return ((s[..., 0] + np.pi) % (2 * np.pi) - np.pi) ** 2 + 0.1 * s[..., 1] ** 2
def cem(s, m, b, mean, rng, horizon):
    sd = np.full(horizon, 3.0)
    for _ in range(5 if horizon == H else 25):
        U = np.clip(mean + sd * rng.normal(size=(N, horizon)), -MAXU, MAXU); x, c = np.repeat(s[None], N, 0), 0
        for t in range(horizon): x = step(x, U[:, t], m, b); c = c + cost(x) * (3 if t > horizon - 10 else 1)
        E = U[np.argsort(c)[:30]]; mean, sd = E.mean(0), E.std(0) + 0.05
    return mean
def run(err, replan, seed, T=100):
    if replan: T = 160
    rng = np.random.default_rng(seed); s = np.array([np.pi + rng.normal(0, 0.1), 0.0]); m, b = 1 + err, 0.1 * (1 - 2 * min(err, 0.5))
    plan, near = cem(s, m, b, np.zeros(T if not replan else H), rng, T if not replan else H), 0
    for t in range(T):
        if replan and t: plan = cem(s, m, b, np.r_[plan[1:], 0], rng, H)
        s = step(s, plan[0 if replan else t], 1.0, 0.1); near += t >= T - 10 and cost(s) < 0.3
    return near >= 8
rate = {}
for err in (0.0, 0.1, 0.3, 0.5):
    rate[err] = [np.mean([run(err, r, s) for s in range(8)]) for r in (False, True)]
    print(f"model error {err:.0%}: success open-loop {rate[err][0]:.0%}, re-planning {rate[err][1]:.0%}")
ok = rate[0.0][1] >= 0.9 and rate[0.1][1] >= 0.9 and rate[0.3][1] >= rate[0.3][0] + 0.4 and rate[0.5][1] <= 0.3

print("PASS" if ok else "FAIL")
sys.exit(not ok)
