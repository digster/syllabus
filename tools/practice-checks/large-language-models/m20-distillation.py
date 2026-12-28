# /// script
# requires-python = ">=3.10"
# dependencies = ["torch"]
# ///
"""AI-04 M20 — distilling from text, from the teacher's probabilities, and on-policy.

A trained teacher and a much smaller student on synthetic sequences. Checks: at equal
steps and few sequences, matching probabilities gets closer to the teacher than copying
sampled text; and training on the student's own generations, scored by the teacher,
lowers the divergence measured where the student actually goes.
"""
import sys

import torch

torch.set_num_threads(1); V, L = 16, 24; F = torch.nn.functional; torch.manual_seed(0); T2 = torch.distributions.Dirichlet(torch.full((V,), 0.15)).sample((V, V))
def source(n):                                                   # a second-order Markov chain
    x = torch.randint(0, V, (n, 2))
    for _ in range(L - 2): x = torch.cat([x, torch.multinomial(T2[x[:, -2], x[:, -1]], 1)], 1)
    return x
class LM(torch.nn.Module):
    def __init__(s, h): super().__init__(); s.e, s.r, s.o = torch.nn.Embedding(V, h), torch.nn.GRU(h, h, batch_first=True), torch.nn.Linear(h, V)
    def forward(s, x): return s.o(s.r(s.e(x))[0])
@torch.no_grad()
def sample(m, n):
    x = torch.randint(0, V, (n, 1)); h, last = None, x
    for _ in range(L - 1): z, h = m.r(m.e(last), h); last = torch.multinomial(m.o(z[:, -1]).softmax(1), 1); x = torch.cat([x, last], 1)
    return x
def fit(m, loss, steps, lr=3e-3):
    o = torch.optim.Adam(m.parameters(), lr)
    for t in range(steps): l = loss(t); o.zero_grad(); l.backward(); torch.nn.utils.clip_grad_norm_(m.parameters(), 1); o.step()
    return m
ce = lambda m, x: F.cross_entropy(m(x[:, :-1]).flatten(0, 1), x[:, 1:].flatten())
teacher = LM(128); fit(teacher, lambda t: ce(teacher, source(128)), 900)
kl = lambda p, q: (p.softmax(-1) * (p.log_softmax(-1) - q.log_softmax(-1))).sum(-1).mean(); data = sample(teacher, 300); batch = lambda: data[torch.randint(300, (64,))]
def student(kind, steps=700):
    torch.manual_seed(1); m = LM(20)
    if kind == "text": return fit(m, lambda t: ce(m, batch()), steps)
    if kind == "probabilities": return fit(m, lambda t: (lambda x: kl(teacher(x[:, :-1]).detach(), m(x[:, :-1])))(batch()), steps)
    fit(m, lambda t: (lambda x: kl(teacher(x[:, :-1]).detach(), m(x[:, :-1])))(batch()), steps // 2); return fit(m, lambda t: (lambda x: kl(m(x[:, :-1]), teacher(x[:, :-1]).detach()))(sample(m, 64)), steps - steps // 2)
R = {}
with torch.no_grad(): test = sample(teacher, 1500)
for k in ("text", "probabilities", "on-policy"):
    m = student(k)
    with torch.no_grad(): own = sample(m, 1500); R[k] = (kl(teacher(test[:, :-1]), m(test[:, :-1])).item(), kl(m(own[:, :-1]), teacher(own[:, :-1])).item())
    print(f"{k:14}: divergence on the teacher's text {R[k][0]:.3f}, on the student's own text {R[k][1]:.3f}")
ok = R["probabilities"][0] < 0.9 * R["text"][0] and R["on-policy"][1] < 0.8 * R["probabilities"][1]

print("PASS" if ok else "FAIL")
sys.exit(not ok)
