# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scikit-learn"]
# ///
"""RO-01 M22 — two ways behaviour cloning fails with perfect demonstrations, and what repairs each.

Checks: shown a pole passed on the left half the time and on the right the other half, a regression
policy drives into it only about one time in five, because as soon as the robot is off the centre line its
position gives the side away; copying the nearest demonstrated action, or fitting the two groups apart,
never hits it; on a track with a small steady push the cloned policy leaves the demonstrated region,
and a few rounds of asking the expert there (DAgger) repair it.
"""
import sys

import numpy as np
from sklearn.neighbors import KNeighborsRegressor
from sklearn.neural_network import MLPRegressor

rng = np.random.default_rng(0)
def demo(side, y0):
    """An expert that swings one metre wide of a pole at (3, 0) on its chosen side; states and headings."""
    x = np.linspace(0, 6, 61); y = y0 * np.exp(-x) + side * np.exp(-((x - 3) / 1.0) ** 2); return np.column_stack([x[:-1], y[:-1]]), np.diff(y)[:, None] / 0.1
D = [(s, *demo(s, rng.normal(0, 0.1))) for s in np.repeat([-1, 1], 50)]; X = np.vstack([d[1] for d in D]); U = np.vstack([d[2] for d in D])
def closest(act, n=100):
    """Share of runs that touch the pole, radius 0.3 m, from fresh starts."""
    hits = 0
    for i in range(n):
        p = np.array([0.0, rng.normal(0, 0.1)]); near = 9.0
        for _ in range(60): p = p + 0.1 * np.array([1.0, act(p, i)]); near = min(near, np.hypot(p[0] - 3, p[1]))
        hits += near < 0.3
    return hits / n
net = lambda X, U: MLPRegressor(hidden_layer_sizes=(64, 64), max_iter=400, random_state=0).fit(X, U.ravel())
mean = net(X, U); parts = {s: net(np.vstack([d[1] for d in D if d[0] == s]), np.vstack([d[2] for d in D if d[0] == s])) for s in (-1, 1)}; nn = KNeighborsRegressor(1).fit(X, U.ravel())
H = {"regression": closest(lambda p, i: mean.predict(p[None])[0]), "one network a mode": closest(lambda p, i: parts[1 - 2 * (i % 2)].predict(p[None])[0]), "nearest neighbour": closest(lambda p, i: nn.predict(p[None])[0])}
print("runs that hit the pole:", {k: f"{v:.0%}" for k, v in H.items()})

def expert(s): return np.clip(-3 * s[:, 0] - 2 * s[:, 1] + 0.8 * np.sin(4 * s[:, 0]), -2, 2)       # hold a cart at zero: position, speed
def roll(policy, push, n=60, T=100):
    s, seen = rng.normal(0, 0.05, (n, 2)), []
    for _ in range(T): seen.append(s.copy()); a = policy(s) + push; s = s + 0.05 * np.column_stack([s[:, 1], a])
    return np.vstack(seen), np.abs(s[:, 0]).mean()
S, _ = roll(expert, 0.0); A = expert(S); fit = lambda S, A: (lambda m: (lambda s: m.predict(s)))(MLPRegressor(hidden_layer_sizes=(32, 32), max_iter=300, random_state=0).fit(S, A))
target = roll(expert, 1.0)[1]; policy = fit(S, A); errs = [roll(policy, 1.0)[1]]
for _ in range(3): V, _ = roll(policy, 1.0); S, A = np.vstack([S, V]), np.r_[A, expert(V)]; policy = fit(S, A); errs.append(roll(policy, 1.0)[1])
print(f"under a steady push the expert settles {target:.2f} m off; the clone {errs[0]:.2f} m, and after each round of DAgger", [f"{e:.2f}" for e in errs[1:]])
ok = 0.1 < H["regression"] < 0.4 and H["one network a mode"] < 0.05 and H["nearest neighbour"] < 0.1 and abs(errs[0] - target) > 5 * abs(errs[-1] - target)
print("PASS" if ok else "FAIL"); sys.exit(not ok)
