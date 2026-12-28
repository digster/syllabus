# /// script
# requires-python = ">=3.10"
# dependencies = ["torch"]
# ///
"""AI-06 M04 — a learned pendulum model judged on old data and on the policy's own states.

Checks: the model's one-step error is several times larger on the states its own planner
visits than on held-out recordings, and disagreement between ensemble members ranks that
error well. Imagined return was not inflated here at any plan length: a planner exploits
a model only when the errors happen to lie in the direction it wants, so do not take a
clean result on an easy task as evidence that the model is sound.
"""
import sys

import torch

torch.set_num_threads(1)
def mlp(i, o, h=96): return torch.nn.Sequential(torch.nn.Linear(i, h), torch.nn.SiLU(), torch.nn.Linear(h, h), torch.nn.SiLU(), torch.nn.Linear(h, o))

def real(s, a):                                                 # pendulum, state = angle from upright, speed
    v = (s[:, 1] + (15 * s[:, 0].sin() + 3 * a.clamp(-2, 2)) * 0.05).clamp(-8, 8); return torch.stack([s[:, 0] + v * 0.05, v], 1)
def reward(s, a): t = torch.remainder(s[:, 0] + torch.pi, 2 * torch.pi) - torch.pi; return -(t ** 2 + 0.1 * s[:, 1] ** 2 + 0.001 * a ** 2)
feat = lambda s, a: torch.stack([s[:, 0] - torch.pi, s[:, 1] / 4, a / 2], 1)       # raw angle: nothing tells the network that gravity is periodic
def data(n, near):                                              # recorded around the hanging position only
    s = torch.stack([torch.pi + near * torch.randn(n), near * 1.5 * torch.randn(n)], 1); a = 4 * torch.rand(n) - 2; return s, a, real(s, a)
torch.manual_seed(0); S, A, N = data(2000, 0.35); nets = [mlp(3, 2) for _ in range(5)]
for k, n in enumerate(nets):
    o = torch.optim.Adam(n.parameters(), 2e-3); own = torch.randint(2000, (2000,))
    for _ in range(1500): i = own[torch.randint(2000, (256,))]; l = ((n(feat(S[i], A[i])) - (N[i] - S[i]) * 10) ** 2).mean(); o.zero_grad(); l.backward(); o.step()
def model(s, a, k=None): p = torch.stack([s + n(feat(s, a)) / 10 for n in (nets if k is None else [nets[k]])]); return p.mean(0), p.std(0).sum(1) if k is None else None
@torch.no_grad()
def plan(s, step, H, n=400):                                    # cross-entropy planning for one state
    m, sd = torch.zeros(H), torch.full((H,), 2.0)
    for _ in range(4):
        a = (m + sd * torch.randn(n, H)).clamp(-2, 2); x, R = s.expand(n, 2), torch.zeros(n)
        for t in range(H): x = step(x, a[:, t]); R += reward(x, a[:, t])
        top = a[R.topk(40).indices]; m, sd = top.mean(0), top.std(0) + 0.05
    return m
@torch.no_grad()
def main():
    s2, a2, n2 = data(2000, 0.35); p, _ = model(s2, a2, 0); old = (p - n2).norm(dim=1).mean().item(); gaps, on, dis = {}, [], []
    for H in (5, 20, 60):
        diff = []
        for seed in range(6):
            torch.manual_seed(seed); s = torch.tensor([[torch.pi + 0.3 * seed / 6, 0.0]]); a = plan(s, lambda x, u: model(x, u, 0)[0], H); x = y = s; im = re = 0.0
            for t in range(H):
                u = a[t:t + 1]; q, dd = model(x, u); on.append((model(x, u, 0)[0] - real(x, u)).norm().item()); dis.append(dd.item()); x = model(x, u, 0)[0]; y = real(y, u); im += reward(x, u).item(); re += reward(y, u).item()
            diff.append((im - re) / H)
        gaps[H] = sum(diff) / 6; print(f"plan of {H:2} steps: imagined return exceeds the real one by {gaps[H]:.3f} a step")
    on, dis = torch.tensor(on), torch.tensor(dis); c = torch.corrcoef(torch.stack([on.argsort().argsort().float(), dis.argsort().argsort().float()]))[0, 1].item()
    print(f"one-step error: {old:.4f} on held-out recordings, {on.mean():.4f} on the planner's own states; rank correlation of disagreement with error {c:.2f}")
    return on.mean() > 3 * old and c > 0.6
ok = main()

print("PASS" if ok else "FAIL")
sys.exit(not ok)
