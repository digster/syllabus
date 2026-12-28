# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""AI-06 M18 — a world model learned from an expert who can see something it cannot.

Checks: trained on the expert's recordings the model says stepping forward is safe; on
interventional data it learns the true slip rate; about a hundred interventions per
state are enough to correct it when they are not outvoted by the recordings.
"""
import sys

import numpy as np

rng, ICE = np.random.default_rng(0), 0.3
def record(n, expert):
    icy = rng.random(n) < ICE                                    # hidden from the recording
    forward = ~icy if expert else rng.random(n) < 0.5
    return forward, forward & icy
f, s = record(20_000, True); print(f"expert recordings: predicted chance of slipping on a step forward {s[f].mean():.3f}, true {ICE}")
ok = s[f].mean() < 0.01
for n in (100, 1000, 10_000):
    g, t = record(n, False); alone, pooled = t[g].mean(), np.r_[s[f], t[g]].mean()
    print(f"{n:6} random steps: estimate from them alone {alone:.3f}, pooled with the recordings {pooled:.3f}")
ok &= abs(np.mean([(lambda r: r[1][r[0]].mean())(record(200, False)) for _ in range(500)]) - ICE) < 0.02 and pooled < 0.15

print("PASS" if ok else "FAIL")
sys.exit(not ok)
