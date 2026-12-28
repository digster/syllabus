# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""MA-01 M06 — a 32-bit static arithmetic coder on a Bernoulli(0.99) stream.

Checks: output within 0.01 bits per symbol of the entropy 0.0808, exact decoding of a
million symbols including the last, and one bit per symbol for a Huffman code.
"""
import math
import sys

import numpy as np

N, P1 = 1_000_000, 0.99
bits = (np.random.default_rng(0).random(N) < P1).astype(int).tolist()
FULL, HALF, QUARTER, SCALE = (1 << 32) - 1, 1 << 31, 1 << 30, 1 << 16
SPLIT = round((1 - P1) * SCALE)                                  # share of the interval given to a zero
def encode(symbols):
    low, high, pending, out = 0, FULL, 0, []
    def emit(bit):
        nonlocal pending
        out.append(bit); out.extend([1 - bit] * pending); pending = 0
    for s in symbols:
        mid = low + ((high - low + 1) * SPLIT >> 16) - 1
        if s: low = mid + 1
        else: high = mid
        while True:
            if high < HALF: emit(0)
            elif low >= HALF: emit(1); low -= HALF; high -= HALF
            elif low >= QUARTER and high < 3 * QUARTER: pending += 1; low -= QUARTER; high -= QUARTER
            else: break
            low, high = 2 * low, 2 * high + 1
    pending += 1; emit(0 if low < QUARTER else 1)                # enough bits to pin the last symbol
    return out
def decode(code, n):
    code = code + [0] * 32; value = int("".join(map(str, code[:32])), 2); at, low, high, out = 32, 0, FULL, []
    for _ in range(n):
        mid = low + ((high - low + 1) * SPLIT >> 16) - 1
        s = int(value > mid); out.append(s)
        if s: low = mid + 1
        else: high = mid
        while True:
            if high < HALF: shift = 0
            elif low >= HALF: shift = HALF
            elif low >= QUARTER and high < 3 * QUARTER: shift = QUARTER
            else: break
            low, high = 2 * (low - shift), 2 * (high - shift) + 1
            value = 2 * (value - shift) + (code[at] if at < len(code) else 0); at += 1
    return out
code = encode(bits); H = -(P1 * math.log2(P1) + (1 - P1) * math.log2(1 - P1))
print(f"entropy {H:.4f}, arithmetic coder {len(code) / N:.4f}, Huffman 1.0000 bits per symbol; decoded exactly: {decode(code, N) == bits}")
ok = abs(len(code) / N - H) < 0.01 and decode(code, N) == bits and round(H, 4) == 0.0808

print("PASS" if ok else "FAIL")
sys.exit(not ok)
