# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""EF-01 M07 — loss-versus-rebalancing of a constant-product pool against sigma squared over eight.

Checks: without fees the loss to arbitrage matches sigma^2/8 of pool value a year at three
volatilities; it is the same whether the price ends where it began or not, unlike
impermanent loss; and with a 0.3% fee the pool's loss before fees hardly depends on the
block time, while the part arbitrageurs keep after paying the fee shrinks as blocks get
faster.
"""
import sys

import numpy as np

def lvr(sig, fee=0.0, steps=100_000, years=1.0, seed=0, paths=20):
    rng = np.random.default_rng(seed); out, il = [], []
    for _ in range(paths):
        z = np.exp(np.cumsum(sig * np.sqrt(years / steps) * rng.normal(size=steps) - sig ** 2 / 2 * years / steps)); pool, loss, fees, g = 1.0, 0.0, 0.0, 1 - fee
        if fee == 0:
            q = np.concatenate([[1.0], z]); x = 1 / np.sqrt(q); y = np.sqrt(q); loss = (((x[:-1] - x[1:]) * q[1:] - (y[1:] - y[:-1])) / (2 * np.sqrt(q[1:]))).sum(); il.append(1 - 2 * np.sqrt(z[-1]) / (1 + z[-1])); out.append(loss / years); continue
        for p in z:                                             # arbitrage only as far as the fee leaves a profit
            t = p * g if pool < p * g else p / g if pool > p / g else pool
            if t != pool: dy = np.sqrt(t) - np.sqrt(pool); gross = abs((1 / np.sqrt(pool) - 1 / np.sqrt(t)) * p - dy); paid = abs(dy) * fee; loss += gross / (2 * np.sqrt(p)); fees += paid / (2 * np.sqrt(p)); pool = t
        out.append((loss / years, (loss - fees) / years))
    return (np.mean(out), il) if fee == 0 else np.mean(out, axis=0)
ok = True
for s in (0.3, 0.6, 1.0): v, il = lvr(s); print(f"volatility {s:.0%}: loss {v:.4f} of pool value a year, formula {s * s / 8:.4f}; impermanent loss ranges from {min(il):.4f} to {max(il):.4f} over the same paths"); ok &= abs(v / (s * s / 8) - 1) < 0.05 and min(il) < 0.1 * v
blocks = {n: lvr(0.8, 0.003, n, 1 / 12, 1, 8) for n in (2000, 10_000, 50_000, 200_000)}
for n, (g, k) in blocks.items(): print(f"0.3% fee, {n:6} blocks a month: the pool loses {g:.4f} a year before fees, of which arbitrageurs keep {k:.4f}")
G, K = zip(*blocks.values()); ok &= max(G) / min(G) < 1.05 and K[0] > K[1] > K[2] > K[3] and K[3] < 0.5 * K[0]

print("PASS" if ok else "FAIL")
sys.exit(not ok)
