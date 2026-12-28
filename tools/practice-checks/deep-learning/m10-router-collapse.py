# /// script
# requires-python = ">=3.10"
# dependencies = ["torch"]
# ///
"""AI-03 M10 — a mixture-of-experts router with and without a balancing loss.

Checks: trained without the auxiliary loss, a top-2 router over 32 experts abandons
some of them and gives others several times their share; with it none is abandoned.
Total collapse onto two or three experts does not happen in a model this small, and
with only eight experts neither run loses one.
"""
import sys

import torch
import torch.nn.functional as F

torch.set_num_threads(1)
E, D = 32, 32
class MoE(torch.nn.Module):
    def __init__(self):
        super().__init__()
        self.router = torch.nn.Linear(D, E, bias=False)
        self.a, self.b = torch.nn.Parameter(torch.randn(E, D, 64) / D ** 0.5), torch.nn.Parameter(torch.randn(E, 64, D) / 8)
    def forward(self, x):
        p = self.router(x).softmax(-1); top, idx = p.topk(2, -1)
        y = torch.einsum("beh,ehd->bed", torch.einsum("bd,edh->beh", x, self.a).relu(), self.b)
        out = (y.gather(1, idx[..., None].expand(-1, -1, D)) * (top / top.sum(-1, keepdim=True))[..., None]).sum(1)
        used = torch.zeros_like(p).scatter(1, idx, 1.0).mean(0) / 2                  # share of routing slots per expert
        return out, E * (p.mean(0) * used).sum(), used                               # Switch-style balance term, 1 when even
def run(weight, seed):
    torch.manual_seed(seed)
    centres, maps = 2 * torch.randn(16, D), torch.randn(16, D, D) / D ** 0.5            # sixteen kinds of token, each with its own target map
    layer, head = MoE(), torch.nn.Linear(D, D); opt = torch.optim.Adam([*layer.parameters(), *head.parameters()], 3e-3)
    share = torch.ones(16) / torch.arange(1, 17)                                       # some kinds are much commoner than others
    for _ in range(700):
        c = torch.multinomial(share, 256, replacement=True); x = centres[c] + torch.randn(256, D)
        out, aux, used = layer(x)
        loss = F.mse_loss(head(out), torch.einsum("bd,bde->be", x, maps[c])) + weight * aux
        opt.zero_grad(); loss.backward(); opt.step()
    return used.detach().sort(descending=True).values
ok = True
for weight in (0.0, 0.1):
    for seed in range(3):
        used = run(weight, seed)
        dead = int((used < 0.01 / E).sum())
        print(f"balance weight {weight}: busiest expert has {used[0] * E:.1f} times its even share, {dead} of {E} abandoned")
        ok &= dead >= 1 and used[0] * E > 4 if weight == 0 else dead == 0

print("PASS" if ok else "FAIL")
sys.exit(not ok)
