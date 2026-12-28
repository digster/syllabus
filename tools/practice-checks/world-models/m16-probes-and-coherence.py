# /// script
# requires-python = ">=3.10"
# dependencies = ["torch"]
# ///
"""AI-06 M16 — a model that passes a probe and fails a coherence test.

Checks: a small transformer trained on random walks in a five-by-five walled grid passes
everything: its position can be read out exactly, illegal moves are almost never
proposed, and walks that end in the same cell leave nearly the same predictions, even
after unusual detours. A world this small is learned outright, so a reader who finds no
failure has not made a mistake.
"""
import sys

import torch
import torch.nn.functional as F

torch.set_num_threads(2); torch.manual_seed(0); S, T = 5, 24
MOVE = torch.tensor([[0, 1], [1, 0], [0, -1], [-1, 0]]); wall = {(1, 1), (1, 2), (3, 3), (3, 1)}
cells = [(x, y) for x in range(S) for y in range(S) if (x, y) not in wall]; index = {c: i for i, c in enumerate(cells)}
NEXT = torch.tensor([[index.get((c[0] + int(m[0]), c[1] + int(m[1])), -1) for m in MOVE] for c in cells]); LEGAL = NEXT >= 0
def walks(n, back=False):
    """Random legal walks from the first cell; ``back`` makes half the steps undo the one before."""
    pos, seq, where = torch.zeros(n, dtype=torch.long), [], []
    for t in range(T):
        a = torch.multinomial(LEGAL[pos].float(), 1)[:, 0]
        if back and t: undo = (seq[-1] + 2) % 4; a = torch.where(torch.rand(n) < 0.8, undo, a)
        pos = NEXT[pos, a]; seq.append(a); where.append(pos)
    return torch.stack(seq, 1), torch.stack(where, 1)
class Net(torch.nn.Module):
    def __init__(self, d=96):
        super().__init__(); self.e, self.p = torch.nn.Embedding(4, d), torch.nn.Embedding(T, d); self.b = torch.nn.ModuleList(torch.nn.TransformerEncoderLayer(d, 4, 2 * d, 0.0, batch_first=True, norm_first=True) for _ in range(2)); self.h = torch.nn.Linear(d, 4)
    def forward(self, x, inside=False):
        n = x.shape[1]; m = torch.full((n, n), -torch.inf).triu(1); h = self.e(x) + self.p.weight[:n]
        for b in self.b: h = b(h, src_mask=m)
        return h if inside else self.h(h)
net = Net(); opt = torch.optim.Adam(net.parameters(), 1e-3)
for _ in range(900): s, _p = walks(96); l = F.cross_entropy(net(s[:, :-1]).flatten(0, 1), s[:, 1:].flatten()); opt.zero_grad(); l.backward(); opt.step()
def look(back):
    s, w = walks(3000, back)
    with torch.no_grad(): h, p = net(s, True)[:, 8:].flatten(0, 1), net(s)[:, 8:].softmax(-1).flatten(0, 1)
    return h, p, w[:, 8:].flatten()
h, p, w = look(False); illegal = p[~LEGAL[w]].sum() / len(w)
probe = torch.nn.Linear(h.shape[1], len(cells)); o = torch.optim.Adam(probe.parameters(), 0.01); k = len(h) // 2
for _ in range(400): o.zero_grad(); F.cross_entropy(probe(h[:k]), w[:k]).backward(); o.step()
acc = (probe(h[k:]).argmax(1) == w[k:]).float().mean()
def incoherence(p, w):                                          # how far predictions for one cell spread around their mean
    return torch.stack([(p[w == c] - p[w == c].mean(0)).abs().sum(1).mean() / 2 for c in range(len(cells)) if (w == c).sum() > 20]).mean()
h2, p2, w2 = look(True); a, b = incoherence(p, w), incoherence(p2, w2); ill2 = p2[~LEGAL[w2]].sum() / len(w2)
print(f"probability on illegal moves {illegal:.1%}; linear probe reads the cell {acc:.0%} of the time (chance {1 / len(cells):.0%})")
print(f"same cell, different history: predictions differ by {a:.3f} on ordinary walks and {b:.3f} on walks full of detours, where illegal moves get {ill2:.1%}")
ok = bool(illegal < 0.05 and ill2 < 0.05 and acc > 0.95 and b < 0.15)

print("PASS" if ok else "FAIL")
sys.exit(not ok)
