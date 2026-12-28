# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""AI-04 M02 — byte-pair encoding from scratch, and what it does to numbers and scripts.

Trained on Python's own source files and documentation, which are English and code.
Checks: encoding is reversible; the same sentence costs several times more tokens in a
script the training text hardly contained; and numbers of one length split in different
ways, which a learned merge explains.
"""
import collections
import glob
import os
import re
import sys

files = sorted(glob.glob(os.path.join(os.path.dirname(os.__file__), "*.py")))[:90]; text = "\n".join(open(f, encoding="utf8", errors="ignore").read() for f in files)[:1_200_000]
split = re.compile(r" ?[^\W\d_]+| ?\d+|\s+|[^\w\s]+|_+"); words = collections.Counter(split.findall(text)); seqs = {w: tuple(bytes([b]) for b in w.encode()) for w in words}
pairs, where = collections.Counter(), collections.defaultdict(set)
for w, s in seqs.items():
    for p in zip(s, s[1:]): pairs[p] += words[w]; where[p].add(w)
merges = {}
def join(s, p):
    out, i = [], 0
    while i < len(s):
        if i + 1 < len(s) and (s[i], s[i + 1]) == p: out.append(s[i] + s[i + 1]); i += 2
        else: out.append(s[i]); i += 1
    return tuple(out)
for k in range(1500):
    p = max(pairs, key=lambda q: (pairs[q], q)); merges[p] = k
    for w in list(where[p]):
        old = seqs[w]; new = join(old, p)
        for q in zip(old, old[1:]): pairs[q] -= words[w]
        for q in zip(new, new[1:]): pairs[q] += words[w]; where[q].add(w)
        seqs[w] = new
    del pairs[p]
def encode(t):
    out = []
    for w in split.findall(t):
        s = tuple(bytes([b]) for b in w.encode())
        while len(s) > 1:
            p = min(zip(s, s[1:]), key=lambda q: merges.get(q, 1e9))
            if p not in merges: break
            s = join(s, p)
        out += s
    return out
S = {"English": "The committee will meet again on Thursday to discuss the results of the second trial.", "Greek": "Η επιτροπή θα συναντηθεί ξανά την Πέμπτη για να συζητήσει τα αποτελέσματα της δεύτερης δοκιμής.", "Hindi": "समिति दूसरे परीक्षण के परिणामों पर चर्चा करने के लिए गुरुवार को फिर से मिलेगी।", "code": "for i in range(len(self.values)): if self.values[i] is None: return False"}
rate = {}
for k, t in S.items(): e = encode(t); rate[k] = len(e) / len(t); print(f"{k:8}: {len(e):3} tokens for {len(t)} characters, {rate[k]:.2f} a character"); assert b"".join(e).decode() == t
shape = collections.Counter(tuple(len(x) for x in encode(str(n))) for n in range(1000, 2001)); print("four-digit numbers 1000 to 2000 split as", dict(shape.most_common(6))); ex = {n: [x.decode() for x in encode(str(n))] for n in (1234, 1235, 1900, 1999, 2000)}; print("for example", ex); d = [a + b for (a, b) in merges if (a + b).isdigit()]; print("digit merges learned, in order:", [x.decode() for x in d[:12]])
ok = rate["Greek"] > 3 * rate["English"] and rate["Hindi"] > 3 * rate["English"] and len(shape) >= 3 and len(d) > 3

print("PASS" if ok else "FAIL")
sys.exit(not ok)
