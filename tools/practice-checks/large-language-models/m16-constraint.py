# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""AI-04 M16 — forcing a grammar at each step is not the same as conditioning on it.

A toy model writes a label and then a closing token. Checks: with token-level masking the
output always parses, and its distribution over labels differs from the model's own
distribution among valid outputs, enough to change the most likely answer; rejection
sampling, which is slower, keeps it.
"""
import sys

import numpy as np

rng = np.random.default_rng(0); first = {"yes": 0.50, "no": 0.40, "It": 0.10}; close = {"yes": 0.30, "no": 0.90}      # chance of stopping right after the label, instead of starting an explanation
valid = {k: first[k] * close[k] for k in close}; Z = sum(valid.values()); true = {k: v / Z for k, v in valid.items()}; mask = {k: first[k] / (first["yes"] + first["no"]) for k in close}
def free(): k = rng.choice(list(first), p=list(first.values())); return k if k in close and rng.random() < close[k] else None
got, calls = [], 0
while len(got) < 20_000:
    calls += 1; x = free()
    if x: got.append(x)
rej = {k: got.count(k) / len(got) for k in close}; print(f"unconstrained output parses {Z:.0%} of the time"); print("model's answer among outputs that parse:", {k: round(v, 3) for k, v in true.items()}); print("token-level masking gives:               ", {k: round(v, 3) for k, v in mask.items()}); print("rejection sampling gives:                ", {k: round(v, 3) for k, v in rej.items()}, f"at {calls / len(got):.1f} attempts an answer")
ok = max(true, key=true.get) == "no" and max(mask, key=mask.get) == "yes" and abs(rej["no"] - true["no"]) < 0.01

print("PASS" if ok else "FAIL")
sys.exit(not ok)
