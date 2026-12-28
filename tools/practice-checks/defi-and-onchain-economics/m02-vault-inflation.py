# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""EF-01 M02 — the ERC-4626 inflation attack, and what virtual shares do to it.

Checks, in the integer arithmetic a contract uses: a first depositor with one share and a
donation takes a later deposit whole; virtual shares alone leave the victim losing a
third, and with an offset of three decimals the attacker loses over a thousand times
what the victim does; and rounding one conversion the wrong way lets four hundred small
withdrawals burn 25 shares instead of 425.
"""
import random
import sys

class Vault:
    def __init__(s, offset=None, careless=False): s.assets = s.shares = 0; s.o, s.bad = offset, careless
    def to_shares(s, a, up=False):
        n, d = (s.shares + 10 ** s.o, s.assets + 1) if s.o is not None else (s.shares, s.assets)
        return a if s.o is None and s.shares == 0 else (a * n + (d - 1 if up else 0)) // d
    def to_assets(s, q): n, d = (s.assets + 1, s.shares + 10 ** s.o) if s.o is not None else (s.assets, s.shares); return q * n // d if d else 0
    def deposit(s, a): q = s.to_shares(a); s.assets += a; s.shares += q; return q
    def redeem(s, q): a = s.to_assets(q); s.assets -= a; s.shares -= q; return a
    def withdraw(s, a): q = s.to_shares(a, up=not s.bad); s.assets -= a; s.shares -= q; return q
WEI, victim = 10 ** 18, 10 ** 18
def attack(offset):
    v = Vault(offset); mine = v.deposit(1); v.assets += victim; got = v.deposit(victim); back = v.redeem(mine); return got, (back - 1 - victim) / WEI, (v.redeem(got) - victim) / WEI
res = {o: attack(o) for o in (None, 0, 3, 6)}
for o, (q, a, b) in res.items(): print(f"{'no protection' if o is None else f'virtual shares, offset {o}':28}: victim gets {q} shares; attacker {a:+.4f}, victim {b:+.4f}")
def drain(careless):
    random.seed(0); v = Vault(0, careless); v.deposit(1000); v.assets += 999; stock = v.deposit(50); gain = 0
    for _ in range(400):
        if v.assets < 2: break
        gain += 1; stock -= v.withdraw(1)
    return gain, 50 - stock
a, b = drain(True), drain(False); print(f"400 withdrawals of one unit: shares burned {a[1]} when rounded in the user's favour, {b[1]} when rounded in the vault's"); ok = res[None][0] == 0 and res[None][1] > 0.4 and res[None][2] < -0.99 and res[3][1] < -1000 * abs(res[3][2]) and abs(res[6][2]) < 1e-3 and a[1] < 40 and b[1] >= 400

print("PASS" if ok else "FAIL")
sys.exit(not ok)
