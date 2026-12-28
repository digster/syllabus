# /// script
# requires-python = ">=3.10"
# dependencies = ["torch", "scikit-learn"]
# ///
"""AI-03 M22 — six bugs planted one at a time, and what each does to the curves.

Checks which of the six announce themselves in the training loss: the gradients never
cleared, the shuffled labels and the huge learning rate do. The two evaluation bugs leave
the training loss untouched and show only in the validation number, one of them by less
than two points. The broadcasting error trains smoothly to a constant prediction.
"""
import sys

import torch
from sklearn.datasets import load_digits

torch.set_num_threads(1); D = load_digits(); perm = torch.randperm(1797, generator=torch.Generator().manual_seed(0)); X = torch.tensor(D.data).float()[perm] / 16; Y = torch.tensor(D.target)[perm]; mse = torch.nn.functional.mse_loss
def run(bug=None, steps=800):
    torch.manual_seed(0); n = torch.nn.Sequential(torch.nn.Linear(64, 128), torch.nn.BatchNorm1d(128), torch.nn.ReLU(), torch.nn.Dropout(0.5), torch.nn.Linear(128, 10)); o = torch.optim.SGD(n.parameters(), 0.1 * (100 if bug == "rate x100" else 1), momentum=0.9); y = Y[:1300].clone(); aug = lambda x: x + 0.5 * torch.randn_like(x); L = []
    if bug == "labels shuffled": y = y[torch.randperm(1300)]
    for t in range(steps):
        i = torch.randint(1300, (64,)); l = torch.nn.functional.cross_entropy(n(aug(X[i])), y[i])
        if bug != "no zero_grad": o.zero_grad()
        l.backward(); o.step(); L.append(l.item())
    if bug != "still in train mode": n.eval()
    with torch.no_grad(): v = X[1300:]; v = aug(v) if bug == "validation augmented" else v; b = v if bug != "still in train mode" else v; a = (n(b).argmax(1) == Y[1300:]).float().mean().item()
    return sum(L[-100:]) / 100, max(L), a
base = run(); R = {b: run(b) for b in ("no zero_grad", "still in train mode", "labels shuffled", "validation augmented", "rate x100")}
print(f"{'working script':22} final loss {base[0]:.2f}, validation accuracy {base[2]:.1%}")
for b, (l, m, a) in R.items(): print(f"{b:22} final loss {l:.2f} (highest {m:.3g}), validation accuracy {a:.1%}")
def regress(wrong):                                             # predictions (n, 1) against targets (n,): the difference is an n by n table
    torch.manual_seed(0); x = torch.randn(512, 3); t = x @ torch.tensor([1.0, -2.0, 0.5]); n = torch.nn.Linear(3, 1); o = torch.optim.Adam(n.parameters(), 0.03)
    for _ in range(600): p = n(x); l = ((p - (t if wrong else t[:, None])) ** 2).mean(); o.zero_grad(); l.backward(); o.step()
    return l.item(), n(x).std().item(), t.var().item()
good, bad = regress(False), regress(True); print(f"broadcasting error: loss settles at {bad[0]:.2f} (the variance of the target is {bad[2]:.2f}) with predictions spread {bad[1]:.3f}; correct loss {good[0]:.1e}")
ok = R["labels shuffled"][0] > 2 and R["still in train mode"][0] == base[0] and R["validation augmented"][0] == base[0] and R["still in train mode"][2] < base[2] and R["validation augmented"][2] < base[2] and abs(bad[0] - bad[2]) < 0.1 and bad[1] < 0.05

print("PASS" if ok else "FAIL")
sys.exit(not ok)
