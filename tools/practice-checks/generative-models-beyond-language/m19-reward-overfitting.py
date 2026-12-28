# /// script
# requires-python = ">=3.10"
# dependencies = ["torch"]
# ///
"""AI-05 M19 — tuning a generator on a reward by rejection sampling, round after round.

A flow-matching model of eight modes; the reward prefers one direction slightly. Checks:
the reward rises every round while the number of modes and the spread fall, and the
samples end in one corner of the data that the reward was only a little fonder of.
"""
import sys

import torch

torch.set_num_threads(1)
def ring(n, g, k=8):
    """Eight narrow Gaussians on a circle of radius 2."""
    c = torch.randint(0, k, (n,), generator=g); a = 2 * torch.pi * c / k
    return torch.stack([2 * a.cos(), 2 * a.sin()], 1) + 0.1 * torch.randn(n, 2, generator=g), c
CENTRES = torch.stack([2 * (2 * torch.pi * torch.arange(8) / 8).cos(), 2 * (2 * torch.pi * torch.arange(8) / 8).sin()], 1)
def modes(x, near=0.4):
    """How many of the eight modes hold at least 2% of the samples, and the share of samples near any mode."""
    d = torch.cdist(x, CENTRES); hit = d.min(1).values < near
    return int((torch.bincount(d.argmin(1)[hit], minlength=8) > 0.02 * len(x)).sum()), hit.float().mean().item()
def mlp(i, o, h=128): return torch.nn.Sequential(torch.nn.Linear(i, h), torch.nn.SiLU(), torch.nn.Linear(h, h), torch.nn.SiLU(), torch.nn.Linear(h, o))

def fit(net, data, steps, lr=1e-3):
    o = torch.optim.Adam(net.parameters(), lr)
    for _ in range(steps): x = data(256); t = torch.rand(256, 1); e = torch.randn(256, 2); l = ((net(torch.cat([(1 - t) * e + t * x, t], 1)) - (x - e)) ** 2).mean(); o.zero_grad(); l.backward(); o.step()
@torch.no_grad()
def sample(net, n):
    y = torch.randn(n, 2)
    for i in range(40): y = y + net(torch.cat([y, torch.full((n, 1), i / 40)], 1)) / 40
    return y
torch.manual_seed(0); g = torch.Generator().manual_seed(0); net = mlp(3, 2, 128); fit(net, lambda n: ring(n, g)[0], 3500); reward = lambda x: 0.3 * x[:, 0] + 0.05 * torch.randn(len(x)); log = []
for r in range(7):
    x = sample(net, 6000); m, near = modes(x); log.append((reward(x).mean().item(), m, x.std(0).norm().item())); print(f"round {r}: mean reward {log[-1][0]:+.2f}, modes covered {m}, spread {log[-1][2]:.2f}, samples near a mode {near:.0%}")
    keep = x[reward(x).topk(3000).indices]; fit(net, lambda n: keep[torch.randint(3000, (n,))], 500, 5e-4)     # keep the better half and train on it
R, M, S = zip(*log); ok = R[-1] > R[0] + 0.3 and M[0] == 8 and M[-1] <= 3 and S[-1] < 0.5 * S[0]

print("PASS" if ok else "FAIL")
sys.exit(not ok)
