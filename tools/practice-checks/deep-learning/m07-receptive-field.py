# /// script
# requires-python = ">=3.10"
# dependencies = ["torch", "numpy"]
# ///
"""AI-03 M07 — convolution three ways, and the field a unit really looks at.

Checks: loops, im2col and the framework agree; no gradient falls outside the calculated
receptive field; and 95% of the gradient sits in a smaller square, with the
middle of the field moving the output about a hundred times more than a corner.
"""
import sys

import numpy as np
import torch

torch.manual_seed(0); rng = np.random.default_rng(0); x, k = rng.normal(size=(3, 12, 12)), rng.normal(size=(5, 3, 3, 3))
a = np.zeros((5, 10, 10))
for o in range(5):
    for i in range(10):
        for j in range(10): a[o, i, j] = (x[:, i:i + 3, j:j + 3] * k[o]).sum()
cols = np.stack([x[:, i:i + 3, j:j + 3].ravel() for i in range(10) for j in range(10)]); b = (cols @ k.reshape(5, -1).T).T.reshape(5, 10, 10); c = torch.nn.functional.conv2d(torch.tensor(x)[None], torch.tensor(k))[0].numpy(); err = max(abs(a - b).max(), abs(a - c).max()); print(f"three convolutions agree to {err:.0e}")
L = 10; net = torch.nn.Sequential(*[m for i in range(L) for m in (torch.nn.Conv2d(1 if i == 0 else 16, 16, 3, padding=1), torch.nn.ReLU())]); field = 2 * L + 1; img = torch.randn(300, 1, 41, 41, requires_grad=True); net(img)[:, :, 20, 20].sum().backward(); G = img.grad.abs().mean((0, 1)); half = field // 2; inside = G[20 - half:21 + half, 20 - half:21 + half]; rest = G.clone(); rest[20 - half:21 + half, 20 - half:21 + half] = 0; out = rest.max().item()
s = next(r for r in range(half + 1) if G[20 - r:21 + r, 20 - r:21 + r].sum() > 0.95 * G.sum()); side = 2 * s + 1
print(f"theoretical field {field}x{field}; gradient outside it {out:.1g}; 95% of the gradient lies in {side}x{side}, {side ** 2 / field ** 2:.0%} of the area")
with torch.no_grad(): base = net(img)[:, :, 20, 20]; corner = img.clone(); corner[:, :, 10:14, 10:14] = 0; mid = img.clone(); mid[:, :, 18:22, 18:22] = 0; e1, e2 = (net(corner)[:, :, 20, 20] - base).abs().mean().item(), (net(mid)[:, :, 20, 20] - base).abs().mean().item()
print(f"blanking a 4x4 patch moves the output {e2 / max(e1, 1e-12):.0f} times more in the middle than in a corner of the field"); ok = err < 1e-10 and out == 0 and side < field and e2 > 20 * e1

print("PASS" if ok else "FAIL")
sys.exit(not ok)
