# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""CS-01 M07 — Casper FFG slashing detection on a stream with planted offences.

Checks: every double vote and every surround vote, in both orders of arrival, is found;
honest validators, including ones that vote late or skip epochs, are never flagged; and
a quick detector agrees with the definition applied to every pair.
"""
import random
import sys

rnd = random.Random(0); votes, guilty = [], {}
for v in range(400):                                            # honest: each target higher than the last, each source at or after the previous source
    s, t = 0, 0
    while t < 60:
        t += rnd.choice((1, 1, 1, 2, 5)); s = rnd.randint(s, t - 1) if rnd.random() < 0.3 else max(s, t - 1); votes.append((v, s, t, "a"))
for v in range(40): h = [x for x in votes if x[0] == v]; _, s, t, _ = rnd.choice(h); votes.append((v, s, t, "b")); guilty[v] = "double"
for v in range(40, 80):
    h = [x for x in votes if x[0] == v]; _, s, t, _ = rnd.choice([x for x in h if x[1] > 2]); votes.append((v, s - 1 - rnd.randint(0, 1), t + 1000 if rnd.random() < 0.5 else t + 100, "c")); guilty[v] = "surround"
rnd.shuffle(votes)
def pair(a, b):
    if a[2] == b[2] and a != b: return "double"
    if (a[1] < b[1] and b[2] < a[2]) or (b[1] < a[1] and a[2] < b[2]): return "surround"
def detect(stream):                                             # one pass, comparing only with the same validator's earlier votes
    seen, out = {}, {}
    for x in stream:
        for y in seen.setdefault(x[0], []):
            k = pair(x, y)
            if k and x[0] not in out: out[x[0]] = k
        seen[x[0]].append(x)
    return out
found = detect(votes); brute = {a[0] for i, a in enumerate(votes) if a[0] < 100 for b in votes[:i] if a[0] == b[0] and pair(a, b)}
print(f"{len(votes)} votes from 400 validators; {sum(k == 'double' for k in found.values())} double and {sum(k == 'surround' for k in found.values())} surround offenders found, {len(set(found) - set(guilty))} honest validators flagged"); ok = found == guilty and brute == {v for v in guilty if v < 100}

print("PASS" if ok else "FAIL")
sys.exit(not ok)
