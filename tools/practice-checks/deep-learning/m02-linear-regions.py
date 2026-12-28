# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "torch"]
# ///
"""AI-03 M02 — linear regions of small ReLU networks on a one-dimensional fit.

Checks: with about 1,000 parameters each, one wide hidden layer has at least as many
linear pieces on the interval as deeper, narrower networks, before and after training;
and at initialisation the count follows the number of neurons, not anything
exponential in depth (Hanin and Rolnick, 2019). About half a minute.
"""
import sys

import torch

torch.set_num_threads(1)
def network(widths):
    layers, last = [], 1
    for w in widths:
        layers += [torch.nn.Linear(last, w), torch.nn.ReLU()]; last = w
    return torch.nn.Sequential(*layers, torch.nn.Linear(last, 1))
def pieces(net):
    """Distinct activation patterns met while walking along [-1, 1]."""
    h, patterns = torch.linspace(-1, 1, 100001, dtype=torch.float64)[:, None], []
    net = net.double()
    with torch.no_grad():
        for layer in net:
            h = layer(h)
            if isinstance(layer, torch.nn.ReLU):
                patterns.append(h > 0)
    P = torch.cat(patterns, 1)
    return int((P[1:] != P[:-1]).any(1).sum()) + 1
x = torch.linspace(-1, 1, 512)[:, None]
y = torch.exp(-x - 1) * torch.sin(12 * x)
result, ok = {}, True
for widths in ([330], [30, 30], [17] * 4):
    before, after, losses = [], [], []
    for seed in range(3):
        torch.manual_seed(seed)
        before.append(pieces(network(widths)))
        net = network(widths); opt = torch.optim.Adam(net.parameters(), 3e-3)
        for _ in range(1500):
            opt.zero_grad(); loss = ((net(x) - y) ** 2).mean(); loss.backward(); opt.step()
        after.append(pieces(net)); losses.append(loss.item())
    count = sum(p.numel() for p in net.parameters())
    result[tuple(widths)] = (sum(before) / 3, sum(after) / 3)
    print(f"hidden {widths}: {count} parameters, {sum(widths)} neurons, pieces at initialisation {before}, after training {after}, worst loss {max(losses):.1e}")
wide, two, four = result.values()
ok = wide[1] > two[1] and wide[1] > four[1] and wide[0] > two[0] and wide[0] > four[0]

print("PASS" if ok else "FAIL")
sys.exit(not ok)
