# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""RO-01 M20 — a symbolic plan that geometry refutes, and a planner that listens.

Checks: on a shelf reached from the front, a planner that knows only "pick, then place" returns a plan
that cannot be executed on about half of the problems once six cans stand on it; adding each geometric failure as
a constraint and planning again solves them, in a handful of rounds; replaying a correct
plan with a 90% reliable grasp fails about as often as the product of the steps says, and
checking after each step repairs that.
"""
import sys

import numpy as np

CAN, HAND, WIDE, DEEP = 0.035, 0.05, 0.6, 0.4                              # radii, shelf size (m)
def shelf(rng, n):
    out = []
    while len(out) < n:
        p = rng.uniform([CAN, CAN], [WIDE - CAN, DEEP - CAN])
        if all(np.linalg.norm(p - q) > 2 * CAN for q in out): out.append(p)
    return np.array(out)
def reach(cans, gone, i):
    """The first can, front to back, that the hand would hit on its way straight in to can i; None if clear."""
    hit = [j for j in range(len(cans)) if j != i and j not in gone and cans[j][1] < cans[i][1] and abs(cans[j][0] - cans[i][0]) < HAND + CAN]
    return min(hit, key=lambda j: cans[j][1]) if hit else None
def symbolic(target, before):
    """Order the picks so that every learned (first, then) constraint holds; front of the list first."""
    order, seen = [], set()
    def visit(i):
        if i in seen: return
        seen.add(i)
        for a, b in before:
            if b == i: visit(a)
        order.append(i)
    visit(target); return order
def solve(cans, target):
    before, rounds = set(), 0
    while True:
        rounds += 1; plan, gone, bad = symbolic(target, before), set(), None
        for i in plan:
            j = reach(cans, gone, i)
            if j is not None: bad = (j, i); break
            gone.add(i)
        if bad is None: return plan, rounds
        before.add(bad)
rng = np.random.default_rng(0); R = [solve(shelf(rng, 6), 0) for _ in range(500)]; first = np.mean([r == 1 for _, r in R]); most = max(r for _, r in R); steps = np.array([len(p) for p, _ in R])
print(f"first symbolic plan is executable on {first:.0%} of 500 shelves; with failures fed back all are solved, in {np.mean([r for _, r in R]):.1f} rounds on average and {most} at most")
long = [p for p, _ in R if len(p) >= 3]; blind = np.mean([rng.random(len(p)).min() > 0.1 for p in long for _ in range(20)]); product = np.mean([0.9 ** len(p) for p in long])
checked = np.mean([all((rng.random(3) < 0.9).any() for _ in p) for p in long for _ in range(20)])
print(f"plans of three picks or more ({len(long)}), each grasp 90% reliable: blind replay {blind:.0%} (product of steps {product:.0%}), up to three tries a step with a check {checked:.1%}")
ok = 0.4 < first < 0.65 and most <= 12 and abs(blind - product) < 0.03 and checked > 0.98
print("PASS" if ok else "FAIL"); sys.exit(not ok)
