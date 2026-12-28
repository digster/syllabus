# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "torch"]
# ///
"""AI-06 M14 — latent actions from frames, in the style of LAPO.

Checks: with a clean scene eight codes recover the hidden action, four sometimes merge
two of them; with a brighter object moving at random beside the agent the codes follow
that object and say nothing about the agent; and with fully connected networks the
probe reads chance although prediction is good, because the same code means a
different action in each place.
"""
import sys

import numpy as np
import torch

torch.set_num_threads(1); S, MOVES = 6, torch.tensor([[0, 1], [1, 0], [0, -1], [-1, 0]])
def frames(n, distractor, g):
    """One-hot pictures of an agent (and a brighter distractor) on a wrapping grid, before and after a step."""
    pos, act = torch.randint(0, S, (n, 2), generator=g), torch.randint(0, 4, (n,), generator=g)
    dpos, dact = torch.randint(0, S, (n, 2), generator=g), torch.randint(0, 4, (n,), generator=g)
    def draw(p, q):
        x = torch.zeros(n, 2 * S * S); x[torch.arange(n), p[:, 0] * S + p[:, 1]] = 1
        if distractor: x[torch.arange(n), S * S + q[:, 0] * S + q[:, 1]] = distractor
        return x
    return draw(pos, dpos), draw((pos + MOVES[act]) % S, (dpos + MOVES[dact]) % S), act, dact
def conv(i, o, width=24):                                    # wrapping convolutions treat every position alike
    c = lambda a, b: torch.nn.Conv2d(a, b, 3, padding=1, padding_mode="circular")
    return torch.nn.Sequential(c(i, width), torch.nn.ReLU(), c(width, o))
def run(codes, distractor, seed, shared=True):
    torch.manual_seed(seed); g = torch.Generator().manual_seed(seed); pic = lambda v: v.view(-1, 2, S, S)
    if shared: inv, fwd = conv(4, codes), conv(2 + codes, 2)
    else:
        mlp = lambda i, o: torch.nn.Sequential(torch.nn.Linear(i, 256), torch.nn.ReLU(), torch.nn.Linear(256, o)); inv, fwd = mlp(4 * S * S, codes), mlp(2 * S * S + codes, 2 * S * S)
    def logits(x, y): return inv(torch.cat([pic(x), pic(y)], 1)).amax((2, 3)) if shared else inv(torch.cat([x, y], 1))
    def predict(x, h): return fwd(torch.cat([pic(x), h[:, :, None, None].expand(-1, -1, S, S)], 1)).flatten(1) if shared else fwd(torch.cat([x, h], 1))
    opt = torch.optim.Adam([*inv.parameters(), *fwd.parameters()], 4e-3)
    for t in range(700):
        x, y, _, _ = frames(64, distractor, g); hot = torch.nn.functional.gumbel_softmax(logits(x, y), max(0.5, 2 - t / 300), hard=True)
        loss = ((predict(x, hot) - y) ** 2).sum(1).mean(); opt.zero_grad(); loss.backward(); opt.step()
    x, y, a, b = frames(20_000, distractor, g)
    with torch.no_grad(): c = logits(x, y).argmax(1)
    def probe(target):                                          # read the action off each code from 1% of the labels
        vote = torch.zeros(codes, 4).index_put_((c[:200], target[:200]), torch.ones(200), accumulate=True).argmax(1)
        return (vote[c[200:]] == target[200:]).float().mean().item()
    return probe(a), probe(b), loss.item()
out = {}
for distractor in (0.0, 1.5):
    for codes in (4, 8, 32):
        out[distractor, codes] = np.mean([run(codes, distractor, s) for s in range(1 if codes == 8 else 2)], 0)
        print(f"distractor {'moving' if distractor else 'absent'}, {codes:2} codes: agent's action read off the code {out[distractor, codes][0]:.2f}, distractor's {out[distractor, codes][1]:.2f} (chance 0.25)")
plain = np.mean([run(8, 0.0, s, shared=False) for s in range(2)], 0); print(f"fully connected networks, no distractor, 8 codes: {plain[0]:.2f}, although the prediction error is {plain[2]:.2f}: each place has its own code for 'up'")
ok = out[0.0, 8][0] > 0.85 and all(out[1.5, k][0] < 0.4 and out[1.5, k][1] > 0.7 for k in (4, 8, 32)) and plain[0] < 0.4 and plain[2] < 0.1

print("PASS" if ok else "FAIL")
sys.exit(not ok)
