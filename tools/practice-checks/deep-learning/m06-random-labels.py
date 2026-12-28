# /// script
# requires-python = ">=3.10"
# dependencies = ["torch", "scikit-learn"]
# ///
"""AI-03 M06 — a network that learns real labels also memorises random ones.

Checks: the same network reaches full training accuracy on true, half-shuffled and fully
shuffled labels, more slowly the more noise there is, with test accuracy falling to
chance; and dropout with weight decay slows memorisation without preventing it at the
strengths people use.
"""
import sys

import torch
from sklearn.datasets import load_digits

torch.set_num_threads(1); D = load_digits(); g = torch.Generator().manual_seed(0); perm = torch.randperm(1797, generator=g); X = torch.tensor(D.data).float()[perm].view(-1, 1, 8, 8) / 16; Y = torch.tensor(D.target)[perm]; tr, te = slice(0, 1000), slice(1000, None)
def run(noise, wd=0.0, drop=0.0, limit=400):
    torch.manual_seed(0); y = Y[tr].clone(); k = int(1000 * noise); y[:k] = y[:k][torch.randperm(k)]
    n = torch.nn.Sequential(torch.nn.Conv2d(1, 32, 3, padding=1), torch.nn.ReLU(), torch.nn.Conv2d(32, 64, 3, padding=1, stride=2), torch.nn.ReLU(), torch.nn.Flatten(), torch.nn.Dropout(drop), torch.nn.Linear(1024, 128), torch.nn.ReLU(), torch.nn.Dropout(drop), torch.nn.Linear(128, 10)); o = torch.optim.AdamW(n.parameters(), 1e-3, weight_decay=wd); hit = None
    for ep in range(1, limit + 1):
        n.train(); p = torch.randperm(1000)
        for i in range(0, 1000, 100): b = p[i:i + 100]; l = torch.nn.functional.cross_entropy(n(X[tr][b]), y[b]); o.zero_grad(); l.backward(); o.step()
        if ep % 5 == 0:
            n.eval()
            with torch.no_grad(): a = (n(X[tr]).argmax(1) == y).float().mean().item()
            if a > 0.995: hit = ep; break
    n.eval()
    with torch.no_grad(): return a, hit, (n(X[te]).argmax(1) == Y[te]).float().mean().item()
R = {k: run(*v) for k, v in {"true labels": (0,), "half shuffled": (0.5,), "all shuffled": (1.0,), "all shuffled, dropout 0.3 and decay 0.1": (1.0, 0.1, 0.3)}.items()}
for k, (a, h, t) in R.items(): print(f"{k:40} training accuracy {a:.1%} after {h or '400+'} epochs, test accuracy {t:.0%}")
r = list(R.values()); ok = all(x[1] for x in r[:3]) and r[0][1] < r[1][1] <= r[2][1] and r[0][2] > 0.95 and r[2][2] < 0.2 and r[3][0] > 0.95 and (r[3][1] or 999) > r[2][1]

print("PASS" if ok else "FAIL")
sys.exit(not ok)
