# /// script
# requires-python = ">=3.10"
# dependencies = ["torch"]
# ///
"""AI-03 M08 — reversing a sequence with and without attention.

Checks: a recurrent encoder-decoder whose whole input must pass through one vector gets
worse as sequences grow; the same model with attention does not; and the alignment it
learns runs along the anti-diagonal, because the task is reversal.
"""
import sys

import torch

torch.set_num_threads(1); V, S = 12, 10                         # symbols 0 to 9, a start mark and a pad
class Model(torch.nn.Module):
    def __init__(self, att, h=96):
        super().__init__(); self.att, self.e = att, torch.nn.Embedding(V, 32); self.enc, self.dec = torch.nn.GRU(32, h // 2, batch_first=True, bidirectional=True), torch.nn.GRUCell(32 + h * att, h); self.q, self.out = torch.nn.Linear(h, h), torch.nn.Linear(h + h * att, V)
    def forward(self, x, y=None):
        H, last = self.enc(self.e(x)); s = torch.cat([last[0], last[1]], 1); c = torch.zeros(len(x), H.shape[2] * self.att); t = torch.full((len(x),), S); out, A = [], []
        for i in range(x.shape[1]):
            s = self.dec(torch.cat([self.e(t), c], 1), s)
            if self.att: a = (H @ self.q(s)[:, :, None])[:, :, 0].softmax(1); c = (a[:, None] @ H)[:, 0]; A.append(a)
            o = self.out(torch.cat([s, c], 1)); out.append(o); t = y[:, i] if y is not None else o.argmax(1)
        return torch.stack(out, 1), torch.stack(A, 1) if A else None
def fit(att, steps=1500):
    torch.manual_seed(0); m = Model(att); o = torch.optim.Adam(m.parameters(), 2e-3)
    for _ in range(steps): n = int(torch.randint(3, 21, (1,))); x = torch.randint(0, 10, (64, n)); y = x.flip(1); l = torch.nn.functional.cross_entropy(m(x, y)[0].flatten(0, 1), y.flatten()); o.zero_grad(); l.backward(); torch.nn.utils.clip_grad_norm_(m.parameters(), 1); o.step()
    acc = {}
    with torch.no_grad():
        for n in (5, 10, 15, 20): x = torch.randint(0, 10, (400, n)); y, A = m(x); acc[n] = (y.argmax(2) == x.flip(1)).float().mean().item()
        diag = None if A is None else (A.argmax(2) == torch.arange(19, -1, -1)).float().mean().item()
    return acc, diag
no, (yes, diag) = fit(0)[0], fit(1)
for n in no: print(f"length {n:2}: symbols right {no[n]:.0%} without attention, {yes[n]:.0%} with it")
print(f"strongest alignment is on the anti-diagonal for {diag:.0%} of positions"); ok = no[5] > 0.9 and no[20] < no[5] - 0.2 and yes[20] > 0.95 and diag > 0.8

print("PASS" if ok else "FAIL")
sys.exit(not ok)
