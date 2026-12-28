# /// script
# requires-python = ">=3.10"
# dependencies = ["torch"]
# ///
"""AI-03 M09 — what happens without the square root of d.

Checks: with PyTorch's default initialisation a small character model still trains
without the scaling, only worse, and the damage grows with the size of the head; with
unit-variance queries and keys the first softmax is close to an argmax. About a minute
and a half. Usage: m09-attention-scaling.py [steps]
"""
import math
import os
import pathlib
import sys

import torch
import torch.nn.functional as F

torch.set_num_threads(4)
STEPS = int(sys.argv[1]) if len(sys.argv) > 1 else 250
# Python's own standard library is a text corpus every reader has.
text = "".join(p.read_text(errors="ignore") for p in sorted(pathlib.Path(os.__file__).parent.glob("*.py")))[:2_000_000]
text = "".join(c for c in text if ord(c) < 128)
vocab = sorted(set(text)); ids = torch.tensor([vocab.index(c) for c in text[:1_000_000]]); cut = int(0.9 * len(ids))
T = 64
class Block(torch.nn.Module):
    def __init__(self, d, scaled):
        super().__init__()
        self.scaled, self.qkv, self.out = scaled, torch.nn.Linear(d, 3 * d, bias=False), torch.nn.Linear(d, d)
        self.n1, self.n2 = torch.nn.LayerNorm(d), torch.nn.LayerNorm(d)
        self.ff = torch.nn.Sequential(torch.nn.Linear(d, 2 * d), torch.nn.GELU(), torch.nn.Linear(2 * d, d))
    def forward(self, x):
        q, k, v = self.qkv(self.n1(x)).chunk(3, -1)
        if not self.scaled:
            q = q * math.sqrt(x.shape[-1])                                   # undoes the division inside the kernel
        x = x + self.out(F.scaled_dot_product_attention(q, k, v, is_causal=True))
        return x + self.ff(self.n2(x))
class Model(torch.nn.Module):
    def __init__(self, d, scaled):
        super().__init__()
        self.tok, self.pos = torch.nn.Embedding(len(vocab), d), torch.nn.Embedding(T, d)
        self.blocks, self.norm, self.head = torch.nn.Sequential(*[Block(d, scaled) for _ in range(2)]), torch.nn.LayerNorm(d), torch.nn.Linear(d, len(vocab))
    def forward(self, x):
        return self.head(self.norm(self.blocks(self.tok(x) + self.pos.weight[: x.shape[1]])))
def batch(lo, hi, g):
    i = torch.randint(lo, hi - T - 1, (32,), generator=g)
    X = torch.stack([ids[j : j + T + 1] for j in i])
    return X[:, :-1], X[:, 1:]
def train(d, scaled):
    torch.manual_seed(0); g = torch.Generator().manual_seed(0)
    m = Model(d, scaled); opt = torch.optim.AdamW(m.parameters(), 1e-3)
    for _ in range(STEPS):
        a, b = batch(0, cut, g); loss = F.cross_entropy(m(a).flatten(0, 1), b.flatten()); opt.zero_grad(); loss.backward(); opt.step()
    g.manual_seed(1)
    with torch.no_grad():
        return sum(F.cross_entropy(m(a).flatten(0, 1), b.flatten()).item() for a, b in (batch(cut, len(ids), g) for _ in range(20))) / 20
def top_weight(d, std, scaled):
    """Largest attention weight over 64 random keys, for queries and keys of the given standard deviation."""
    torch.manual_seed(0); q, k = std * torch.randn(1000, 1, d), std * torch.randn(1000, 64, d)
    return torch.softmax((q @ k.transpose(1, 2)).squeeze(1) / (math.sqrt(d) if scaled else 1), -1).max(-1).values.mean().item()
gaps = {}
for d in (64, 128, 384):
    a, b = train(d, True), train(d, False); gaps[d] = b - a
    print(f"head size {d}: validation loss {a:.3f} scaled, {b:.3f} unscaled; largest of 64 weights at initialisation "
          f"{top_weight(d, 3 ** -0.5, True):.2f} scaled, {top_weight(d, 3 ** -0.5, False):.2f} unscaled, {top_weight(d, 1, False):.2f} with unit-variance inputs", flush=True)
ok = 0 < gaps[128] < 0.6 and gaps[384] > gaps[64] and top_weight(128, 1, False) > 0.7

print("PASS" if ok else "FAIL")
sys.exit(not ok)
