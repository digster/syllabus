# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""CS-01 M06 — four-node Tendermint-style agreement, and what the precommit lock prevents.

A simulation with adversarial message loss. Checks: with one node down the others decide;
with two down nothing is decided and nothing conflicts; and over thousands of random
schedules no two honest nodes disagree, while removing only the lock rule produces forks.
The unlocking rule is left out, so with heavy loss many runs stall: safety is what is tested.
"""
import random
import sys

def run(seed, dead=(), lock=True, loss=0.0, rounds=12, n=4):
    rnd = random.Random(seed); live = [i for i in range(n) if i not in dead]; locked, decided = {i: None for i in live}, {}; quorum = 2 * n // 3 + 1
    for r in range(rounds):
        got = lambda: rnd.random() >= loss
        lead = r % n; value = None
        if lead in live: value = locked[lead][0] if lock and locked[lead] else f"block-{r}"
        prevote = {}
        for i in live:
            v = value if value is not None and (i == lead or got()) else None
            if lock and locked[i] and v != locked[i][0]: v = None              # a locked node votes only for what it locked on
            prevote[i] = v
        precommit = {}
        for i in live:
            seen = [prevote[j] for j in live if j == i or got()]; precommit[i] = None
            for v in {x for x in seen if x}:
                if seen.count(v) >= quorum: precommit[i] = v; locked[i] = (v, r)
        for i in live:
            seen = [precommit[j] for j in live if j == i or got()]
            for v in {x for x in seen if x}:
                if seen.count(v) >= quorum and i not in decided: decided[i] = v
    return decided
a, b = run(0, dead=(3,)), run(0, dead=(2, 3)); print(f"one node down: {len(a)} of 3 decided, on {set(a.values())}; two down: {len(b)} decided")
fork = {k: sum(len(set(run(s, lock=k, loss=0.35).values())) > 1 for s in range(6000)) for k in (True, False)}; done = sum(len(run(s, loss=0.35)) == 4 for s in range(2000)) / 2000
print(f"random message loss, 6,000 schedules: {fork[True]} disagreements with the lock, {fork[False]} without it; all four decide within twelve rounds in {done:.0%}"); ok = len(a) == 3 and len(set(a.values())) == 1 and not b and fork[True] == 0 and fork[False] > 0

print("PASS" if ok else "FAIL")
sys.exit(not ok)
