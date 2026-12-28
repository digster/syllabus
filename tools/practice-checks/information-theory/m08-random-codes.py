# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""MA-01 M08 — random codebooks on a binary symmetric channel with p = 0.1.

Checks: below capacity (0.531) block error falls as the length grows, above it the
error rises, and at n = 20 neither is close to zero or one.
"""
import math
import sys

import numpy as np

rng = np.random.default_rng(0)
def block_error(n, rate, trials=3000):
    m, wrong = 2 ** round(n * rate), 0
    book = rng.integers(0, 2, (m, n), dtype=np.int8)
    for _ in range(trials // 100):
        sent = rng.integers(0, m, 100)
        seen = book[sent] ^ (rng.random((100, n)) < 0.1)
        dist = (seen[:, None, :] != book[None, :, :]).sum(2) if m <= 1024 else np.stack([(book != r).sum(1) for r in seen])
        wrong += (dist.argmin(1) != sent).sum()
    return wrong / (trials // 100 * 100)
C = 1 + 0.1 * math.log2(0.1) + 0.9 * math.log2(0.9)
low, high = [block_error(n, 0.25) for n in (12, 20, 28, 40)], [block_error(n, 0.7, 1500) for n in (10, 14, 20)]
print(f"capacity {C:.3f}\nrate 0.25 at n = 12, 20, 28, 40: {np.round(low, 3)}\nrate 0.70 at n = 10, 14, 20:     {np.round(high, 3)}")
ok = low[-1] < low[0] / 3 and high[-1] > high[0] - 0.03 and 0.02 < low[1] < 0.3 and 0.5 < high[-1] < 0.98

print("PASS" if ok else "FAIL")
sys.exit(not ok)
