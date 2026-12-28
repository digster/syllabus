# /// script
# requires-python = ">=3.10"
# dependencies = ["torch"]
# ///
"""AI-04 M06 — a restart that is bit-identical to an uninterrupted run.

Checks: saving weights alone does not reproduce the run; saving optimiser, schedule,
random state and data position as well reproduces it to the last bit on one machine.
"""
import copy
import sys

import torch

torch.set_num_threads(1); torch.use_deterministic_algorithms(True)
data = torch.randint(0, 50, (20_000,), generator=torch.Generator().manual_seed(1))
def fresh():
    torch.manual_seed(0)
    m = torch.nn.Sequential(torch.nn.Embedding(50, 32), torch.nn.Dropout(0.1), torch.nn.Linear(32, 64), torch.nn.GELU(), torch.nn.Linear(64, 50))
    o = torch.optim.AdamW(m.parameters(), 1e-3); return m, o, torch.optim.lr_scheduler.CosineAnnealingLR(o, 200)
def train(m, o, s, start, stop):
    for t in range(start, stop):
        i = torch.randint(0, 19_000, (32,), generator=torch.Generator().manual_seed(1000 + t))        # data order is a function of the step
        loss = torch.nn.functional.cross_entropy(m(data[i]), data[i + 1]); o.zero_grad(); loss.backward(); o.step(); s.step()
        if t == 99: snap.update(m=copy.deepcopy(m.state_dict()), o=copy.deepcopy(o.state_dict()), s=copy.deepcopy(s.state_dict()), r=torch.get_rng_state())
    return torch.cat([p.detach().flatten() for p in m.parameters()])
snap = {}; whole = train(*fresh(), 0, 200)
def resume(keys):
    m, o, s = fresh(); m.load_state_dict(snap["m"])
    if "o" in keys: o.load_state_dict(copy.deepcopy(snap["o"]))
    if "s" in keys: s.load_state_dict(snap["s"])
    if "r" in keys: torch.set_rng_state(snap["r"])
    return train(m, o, s, 100, 200)
for name, keys in (("weights only", ""), ("+ optimiser", "o"), ("+ schedule", "os"), ("+ random state", "osr")):
    diff = (resume(keys) - whole).abs().max().item(); print(f"{name:16} largest difference from the uninterrupted run {diff:.2e}")
    ok = diff == 0 if keys == "osr" else diff > 0
    if not ok: break

print("PASS" if ok else "FAIL")
sys.exit(not ok)
