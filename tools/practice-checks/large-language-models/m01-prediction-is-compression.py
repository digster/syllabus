# /// script
# requires-python = ">=3.10"
# dependencies = ["torch"]
# ///
"""AI-04 M01 — three language models used as compressors.

Checks: driving an arithmetic coder with each model gives files whose sizes match the
models' cross-entropy to within a few percent, in the same order (the coder gives every
symbol a floor, which helps the n-gram with symbols it thought almost impossible). The transformer
is trained on the first part of Python's own library and all three code the rest.
"""
import collections
import math
import os
import pathlib
import sys

import torch
import torch.nn.functional as F

torch.set_num_threads(4); torch.manual_seed(0)
raw = b"".join(p.read_bytes() for p in sorted(pathlib.Path(os.__file__).parent.glob("*.py")))[:1_200_000]; raw = bytes(c for c in raw if c < 128)
train, test, T, V = raw[:-6000], raw[-6000:], 48, 128
def ngram(k):                                                   # interpolated back-off: each order leans on the one below
    counts = [collections.defaultdict(collections.Counter) for _ in range(k + 1)]
    for j in range(k + 1):
        for i in range(len(train) - j): counts[j][train[i:i + j]][train[i + j]] += 1
    def probs(past):
        p = [1 / V] * V
        for j in range(k + 1):
            c = counts[j].get(past[len(past) - j:])
            if c: n, m = sum(c.values()), len(c); p = [(c.get(s, 0) + m * p[s]) / (n + m) for s in range(V)]
        return p
    return probs
class Net(torch.nn.Module):
    def __init__(self, d=128):
        super().__init__(); self.e, self.p = torch.nn.Embedding(V, d), torch.nn.Embedding(T, d)
        self.b = torch.nn.ModuleList(torch.nn.TransformerEncoderLayer(d, 4, 2 * d, 0.0, "gelu", batch_first=True, norm_first=True) for _ in range(2)); self.h = torch.nn.Linear(d, V)
    def forward(self, x):
        n = x.shape[1]; m = torch.full((n, n), -math.inf).triu(1); h = self.e(x) + self.p.weight[:n]
        for b in self.b: h = b(h, src_mask=m)
        return self.h(h)
data, net = torch.tensor(list(train)), Net(); opt = torch.optim.AdamW(net.parameters(), 2e-3)
for step in range(700):
    i = torch.randint(0, len(data) - T - 1, (48,)); x = torch.stack([data[j:j + T + 1] for j in i])
    loss = F.cross_entropy(net(x[:, :-1]).flatten(0, 1), x[:, 1:].flatten()); opt.zero_grad(); loss.backward(); opt.step()
def neural(past):
    with torch.no_grad(): return net(torch.tensor([list(past[-T:])]))[0, -1].softmax(-1).tolist()
def code(probs):
    """Real arithmetic coder over 32-bit integers; returns (ideal bits, bytes written)."""
    low, high, pending, bits, ideal = 0, 2 ** 32 - 1, 0, 0, 0.0
    for i in range(T, len(test)):
        p = probs(test[max(0, i - T):i]); c = [0]
        for v in p: c.append(c[-1] + 1 + int(v * (2 ** 16 - V - 1)))          # every symbol keeps a non-zero share
        s, span = test[i], high - low + 1; ideal -= math.log2(p[s]); low, high = low + span * c[s] // c[-1], low + span * c[s + 1] // c[-1] - 1
        while True:
            if high < 2 ** 31: bits += 1 + pending; pending = 0
            elif low >= 2 ** 31: bits += 1 + pending; pending = 0; low -= 2 ** 31; high -= 2 ** 31
            elif low >= 2 ** 30 and high < 3 * 2 ** 30: pending += 1; low -= 2 ** 30; high -= 2 ** 30
            else: break
            low, high = 2 * low, 2 * high + 1
    return ideal, math.ceil((bits + 2) / 8)
rows = {}
for name, m in (("bigram", ngram(1)), ("5-gram with back-off", ngram(4)), ("small transformer", neural)):
    ideal, size = code(m); n = len(test) - T; rows[name] = (ideal / n, size); print(f"{name:21} loss {ideal / n * math.log(2):.3f} nats = {ideal / n:.3f} bits per byte; file {size} bytes = {8 * size / n:.3f} bits per byte")
ok = sorted(rows, key=lambda k: rows[k][0]) == sorted(rows, key=lambda k: rows[k][1]) and all(abs(8 * s / (len(test) - T) / b - 1) < 0.05 for b, s in rows.values())

print("PASS" if ok else "FAIL")
sys.exit(not ok)
