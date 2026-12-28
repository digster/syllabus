# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""EF-01 M04 — a naive market maker with a fixed spread, with and without jumps.

Checks: quoting a fixed spread around the last price earns money while the price only
diffuses; a jump every five hundred steps, seen first by informed traders, takes most of
that profit back; and what is lost on the jumps is their gain and not bad luck, because
it is there in every run.
"""
import sys

import numpy as np

def run(seed, jumps, half=0.05, n=20_000, vol=0.01):
    rng = np.random.default_rng(seed); p = quote = 100.0; inv = cash = 0.0; toxic = 0.0
    for t in range(n):
        p += vol * rng.normal() + (rng.choice((-1, 1)) * rng.uniform(0.5, 1.5) if jumps and rng.random() < 0.002 else 0)
        if abs(p - quote) > half:                               # informed traders hit the stale quote before it moves
            side = np.sign(p - quote); cash += side * (quote + side * half) * 5; inv -= side * 5; toxic += 5 * (abs(p - quote) - half)
        if rng.random() < 0.3: side = rng.choice((-1, 1)); cash += side * (p + side * half); inv -= side       # an uninformed customer pays the spread
        quote = p
    return cash + inv * p, toxic
calm, rough = np.array([run(s, False) for s in range(30)]), np.array([run(s, True) for s in range(30)])
for k, r in (("diffusion only", calm), ("with jumps", rough)): print(f"{k:15}: profit {r[:, 0].mean():8.0f} on average, positive in {np.mean(r[:, 0] > 0):.0%} of runs; paid to informed traders {r[:, 1].mean():6.0f}")
ok = np.mean(calm[:, 0] > 0) > 0.9 and rough[:, 1].min() > 0 and rough[:, 0].mean() < 0.5 * calm[:, 0].mean()

print("PASS" if ok else "FAIL")
sys.exit(not ok)
