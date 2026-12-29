# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""RO-01 M21 — a policy trained on one simulator, and one trained on many.

Checks: a linear cart-pole policy found by random search on the nominal model balances there and
drops the pole on about a fifth of plausible "real" robots, nearly all of them the slow ones; randomising mass,
length and friction but not delay does not close the gap; adding delay does, and costs about half as
much again on the nominal robot.
"""
import sys

import numpy as np

NOMINAL = dict(M=1.0, m=0.2, l=0.5, b=0.0, lag=0)
def draw(rng, n, lag=True):
    return dict(M=rng.uniform(0.7, 1.4, n), m=rng.uniform(0.1, 0.4, n), l=rng.uniform(0.35, 0.7, n), b=rng.uniform(0, 2, n), lag=rng.integers(0, 5, n) if lag else np.zeros(n, int))
def rollout(K, P, seed, T=250, h=0.02, sub=2):
    """Many robots at once, 50 Hz control for 5 s; K is one policy or one a robot. Survival and mean cost for each."""
    n = len(P["M"]); rng = np.random.default_rng(seed); s = np.zeros((n, 4)); s[:, 1] = rng.uniform(-0.2, 0.2, n); s[:, 3] = rng.uniform(-0.3, 0.3, n)
    past = np.zeros((6, n)); alive, cost, idx = np.ones(n, bool), np.zeros(n), np.arange(n); M, m, l, b, lag = (P[k] for k in ("M", "m", "l", "b", "lag"))
    for t in range(T):
        past = np.roll(past, 1, 0); past[0] = np.clip((s * K).sum(1), -15, 15); u = past[lag, idx]
        for _ in range(sub):
            S, C = np.sin(s[:, 1]), np.cos(s[:, 1]); a = (u - b * s[:, 2] + m * l * s[:, 3] ** 2 * S - m * 9.81 * S * C) / (M + m * S * S); al = (9.81 * S - C * a) / l
            s[:, 2] += h / sub * a; s[:, 3] += h / sub * al; s[:, 0] += h / sub * s[:, 2]; s[:, 1] += h / sub * s[:, 3]
        s = np.clip(s, -50, 50); alive &= (np.abs(s[:, 1]) < 0.8) & (np.abs(s[:, 0]) < 2.4); cost += np.where(alive, s[:, 0] ** 2 + 5 * s[:, 1] ** 2 + 0.002 * u ** 2, 3.0)
    return alive, cost / T
def train(sample, seed, iters=40, pop=48):
    """Cross-entropy search over four gains; the same number of simulated robots for every recipe."""
    rng = np.random.default_rng(seed); mu, sd = np.array([1.0, 20.0, 2.0, 4.0]), np.array([3.0, 20.0, 4.0, 6.0])
    for it in range(iters):
        K = mu + sd * rng.normal(size=(pop, 4)); P = {k: np.tile(v, pop) for k, v in sample(rng).items()}; c = rollout(np.repeat(K, 16, 0), P, 1000 * seed + it)[1].reshape(pop, 16).mean(1); E = K[np.argsort(c)[:8]]; mu, sd = E.mean(0), E.std(0) + 0.02
    return mu
one = lambda rng: {k: np.full(16, v) for k, v in NOMINAL.items()}
recipes = {"nominal only": one, "all but delay": lambda rng: draw(rng, 16, lag=False), "everything": lambda rng: draw(rng, 16)}
real = draw(np.random.default_rng(99), 2000); home = {k: np.full(500, v) for k, v in NOMINAL.items()}; out = {}
for name, sample in recipes.items():
    Ks = [train(sample, s) for s in range(3)]; out[name] = (np.mean([rollout(K, home, 5)[0].mean() for K in Ks]), np.mean([rollout(K, real, 7)[0].mean() for K in Ks]), np.mean([rollout(K, home, 5)[1].mean() for K in Ks]))
    print(f"   trained on {name:<14} survives on the nominal model {out[name][0]:.0%}, on 2,000 'real' robots {out[name][1]:.0%}; nominal cost {out[name][2]:.4f}")
K = train(one, 0); alive = rollout(K, real, 7)[0]; by = [alive[real["lag"] == d].mean() for d in range(5)]; print("nominal policy on 'real' robots by delay in 20 ms steps:", [f"{x:.0%}" for x in by])
a, b, c = out.values(); ok = a[0] > 0.95 and 0.6 < a[1] < 0.9 and b[1] < a[1] + 0.05 and c[1] > 0.97 and c[2] > 1.25 * a[2] and by[4] < 0.5 < 0.95 < by[1]
print("PASS" if ok else "FAIL"); sys.exit(not ok)
