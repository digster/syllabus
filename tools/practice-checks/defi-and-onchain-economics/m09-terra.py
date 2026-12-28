# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""EF-01 M09 — the UST/LUNA mint-and-burn loop under a run.

Checks: a small sale is absorbed; a large one collapses LUNA because each dollar
redeemed mints more of it into a falling market; and capping daily redemptions swaps
the collapse of LUNA for a lasting depeg of UST instead of preventing the run.
"""
import sys

def run(leave, cap=1.0, days=60, ust=18e9, luna=350e6, price=80.0, exit_share=0.1):
    """Each day a share of the holders who want out redeem $1 of LUNA per UST and sell it; price falls with market value sold."""
    want, supply0 = leave * ust, luna
    for _ in range(days):
        r = min(want * exit_share if want > 1e8 else want, cap * ust)
        if r < 1e5: break
        worth = luna * price; minted = r / price; luna += minted
        if price < 1e-9: price = 1e-9; break
        price = max(worth - 2.0 * r, worth * 0.05) / luna        # sellers move the market by more than they take out
        ust -= r; want -= r
        if ust > 0 and luna * price < ust: want = ust            # once LUNA is worth less than UST, everyone wants out
    return price, luna / supply0, ust, want
ok = True
for name, k in (("5% leave", dict(leave=0.05)), ("40% leave", dict(leave=0.4)), ("60% leave", dict(leave=0.6)), ("60% leave, redemptions capped at 0.5% a day", dict(leave=0.6, cap=0.005))):
    p, s, u, w_ = run(**k); print(f"{name}: LUNA ${p:.6f}, supply x{s:,.1f}, UST left ${u / 1e9:.1f}bn, still queueing ${w_ / 1e9:.1f}bn")
    if name.startswith("5%"): ok &= p > 70
    elif "capped" in name: ok &= w_ > 3e9 and p > 1
    elif name.startswith("60%"): ok &= p < 0.01 and s > 100

print("PASS" if ok else "FAIL")
sys.exit(not ok)
