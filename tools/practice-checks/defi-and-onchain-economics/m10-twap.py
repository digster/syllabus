# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""EF-01 M10 — what it costs to hold a pool's price 20% off for thirty minutes.

For a constant-product pool with $5m on each side and arbitrageurs who restore the price
every block. Checks: moving the spot price for one instant costs only fees; holding it
through a TWAP window costs the manipulator a fixed sum per block, over a hundred times
more in total; and whether that is profitable depends on how much could be borrowed.
"""
import sys

R, fee, up, blocks = 5e6, 0.003, 1.2, 150                       # dollars a side, 30 minutes of 12-second blocks
push = R * (up ** 0.5 - 1); tokens = R * (1 - up ** -0.5)       # dollars paid in, dollars' worth of token (at the true price) taken out
instant = push * fee / (1 - fee) + tokens * fee / (1 - fee)
per_block = push / (1 - fee) - tokens                           # the attacker buys above the market and arbitrageurs sell back at once
hold = per_block * blocks; print(f"capital to move the spot price 20%: ${push / 1e6:.2f}m; cost if undone in the same transaction ${instant:,.0f}")
print(f"held against arbitrage: ${per_block:,.0f} a block, ${hold / 1e6:.2f}m for {blocks} blocks, {hold / instant:.0f} times as much")
for collateral in (1e6, 10e6, 100e6): gain = collateral * 0.8 * (up - 1); print(f"  with ${collateral / 1e6:.0f}m of the token as collateral at 80% loan-to-value the extra borrowing is ${gain / 1e6:.2f}m: spot oracle {'pays' if gain > instant else 'does not pay'}, TWAP {'pays' if gain > hold else 'does not pay'}")
ok = 0.45e6 < push < 0.5e6 and hold > 100 * instant and 1e6 * 0.16 > instant and 10e6 * 0.16 < hold < 100e6 * 0.16

print("PASS" if ok else "FAIL")
sys.exit(not ok)
