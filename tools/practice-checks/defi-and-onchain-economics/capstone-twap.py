# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""EF-01 capstone — a flash loan moves a spot price and not a time-weighted one.

Checks: a price multiplied by 100 and restored inside one transaction leaves a
30-minute TWAP unchanged, so the first version of the capstone must read the spot
price; holding the price for one 12-second block does move the average, and costs the
attacker the arbitrage against the pool, because a flash loan cannot span blocks.
"""
import sys

def twap(prices, window=1800, block=12):
    """prices: price in force during each block, newest last; earlier blocks were at 1."""
    n = window // block
    held = ([1.0] * n + prices)[-n:]
    return sum(held) / n
x, y, fee = 1000.0, 1_000_000.0, 0.003                          # ETH and dollar reserves of a constant-product pool
loan = 9_000_000.0
got = x - x * y / (y + loan * (1 - fee)); spot = (y + loan) / (x - got) / (y / x)
back = (y + loan) - (x - got) * (y + loan) / ((x - got) + got * (1 - fee))
print(f"flash loan of ${loan:,.0f}: spot price multiplied by {spot:.0f} inside the transaction, round trip costs ${loan - back:,.0f}")
print(f"30-minute TWAP after a same-transaction round trip: {twap([1.0]):.2f}; after one block held at 100x: {twap([100.0]):.2f}; after five: {twap([100.0] * 5):.2f}")
ok = spot > 90 and twap([1.0]) == 1.0 and 1.6 < twap([100.0]) < 1.7

print("PASS" if ok else "FAIL")
sys.exit(not ok)
