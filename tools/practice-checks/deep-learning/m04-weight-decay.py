# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "torch"]
# ///
"""AI-03 M04 — L2 penalty inside Adam against decoupled weight decay.

Checks: at the same nominal strength the two are different algorithms. Decoupled decay
shrinks the weights steadily, the L2 version barely touches the weights whose
gradients are large, and the validation curves separate.
"""
import sys

import numpy as np
import torch

torch.set_num_threads(1)
g = torch.Generator().manual_seed(0)
teacher = torch.randn(10, 40, generator=g)
def data(n):
    X = torch.randn(n, 40, generator=g) * torch.logspace(0.5, -1.5, 40)          # features on very different scales
    return X, (X @ teacher.T + 1.0 * torch.randn(n, 10, generator=g)).argmax(1)
(X, y), (V, v) = data(1500), data(4000)
def run(decay, seed):
    torch.manual_seed(seed)
    net = torch.nn.Sequential(torch.nn.Linear(40, 256), torch.nn.ReLU(), torch.nn.Linear(256, 256), torch.nn.ReLU(), torch.nn.Linear(256, 10))
    opt = (torch.optim.AdamW if decay == "decoupled" else torch.optim.Adam)(net.parameters(), 1e-3, weight_decay=0.0 if decay == "none" else 0.1)
    curve = []
    for step in range(800):
        i = torch.randint(0, len(X), (128,))
        loss = torch.nn.functional.cross_entropy(net(X[i]), y[i]); opt.zero_grad(); loss.backward(); opt.step()
        if step % 200 == 199:
            with torch.no_grad(): curve.append(torch.nn.functional.cross_entropy(net(V), v).item())
    return curve, sum(p.norm().item() ** 2 for p in net.parameters()) ** 0.5
out = {}
for decay in ("none", "L2 in the loss", "decoupled"):
    runs = [run(decay, s) for s in range(3)]
    out[decay] = (np.mean([r[0] for r in runs], 0), np.mean([r[1] for r in runs]), np.std([r[0][-1] for r in runs]))
    print(f"{decay:15} validation loss {out[decay][0].round(3)}  final weight norm {out[decay][1]:.2f}")
gap = abs(out["L2 in the loss"][0][-1] - out["decoupled"][0][-1])
print(f"final gap {gap:.3f}, spread between seeds {max(o[2] for o in out.values()):.3f}")
ok = gap > 3 * max(out[k][2] for k in ("L2 in the loss", "decoupled")) and abs(out["L2 in the loss"][1] / out["decoupled"][1] - 1) > 0.2

print("PASS" if ok else "FAIL")
sys.exit(not ok)
