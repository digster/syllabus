# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""EF-01 M13 — does a 0.5% slippage limit make a sandwich unprofitable?

On a constant-product pool with a 0.3% fee the attacker front-runs until the victim's
limit binds. Checks, over trade sizes: a loose limit is profitable for any sizeable swap;
0.5% removes the profit for small swaps and only shrinks it for large ones; and on a
0.05% pool the same limit leaves far more of it.
"""
import sys

def swap(x, y, dx, f): out = y * dx * (1 - f) / (x + dx * (1 - f)); return x + dx, y - out, out
def best(size, limit, f, R=1e7, gas=5.0):
    fair = swap(R, R, size, f)[2]; top = (-gas, 0.0, 0.0); lo, hi = 0.0, R
    for _ in range(60):                                         # largest front-run the victim's limit still allows
        m = (lo + hi) / 2; x, y, _o = swap(R, R, m, f); got = swap(x, y, size, f)[2]; lo, hi = (m, hi) if got >= fair * (1 - limit) else (lo, m)
    for k in range(1, 41):
        a = lo * k / 40; x, y, b = swap(R, R, a, f); x, y, got = swap(x, y, size, f); back = swap(y, x, b, f)[2]; top = max(top, (back - a - gas, a, 1 - got / fair))
    return top
T = {}
for f in (0.003, 0.0005):
    print(f"pool fee {f:.2%}")
    for size in (2e3, 2e4, 1e5, 1e6):
        T[f, size] = [best(size, s, f)[0] for s in (0.05, 0.005, 0.001)]; print(f"  swap of ${size:>9,.0f}: attacker's best profit ${T[f, size][0]:>9,.0f} at a 5% limit, ${T[f, size][1]:>8,.0f} at 0.5%, ${T[f, size][2]:>7,.0f} at 0.1%")
ok = T[0.003, 2e4][1] <= 0 and T[0.003, 1e6][1] > 0 and T[0.003, 1e6][0] > 3 * T[0.003, 1e6][1] and T[0.0005, 1e5][1] > T[0.003, 1e5][1]

print("PASS" if ok else "FAIL")
sys.exit(not ok)
