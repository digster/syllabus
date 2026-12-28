# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""CS-01 M02 — ECDSA by hand, a key recovered from a reused nonce, and Merkle proof size.

Checks: signatures verify and altered messages do not; two signatures with one nonce give
the private key by two divisions; and an inclusion proof is ten hashes for a thousand
leaves and twenty for a million.
"""
import hashlib
import random
import sys

p, n = 2 ** 256 - 2 ** 32 - 977, 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
G = (0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798, 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8); inv = lambda a, m: pow(a, -1, m)
def add(a, b):
    if a is None or b is None: return a or b
    if a[0] == b[0] and (a[1] + b[1]) % p == 0: return None
    s = 3 * a[0] ** 2 * inv(2 * a[1], p) if a == b else (b[1] - a[1]) * inv(b[0] - a[0], p); x = (s * s - a[0] - b[0]) % p; return x, (s * (a[0] - x) - a[1]) % p
def mul(k, P):
    R = None
    while k: R = add(R, P) if k & 1 else R; P = add(P, P); k >>= 1
    return R
z = lambda m: int.from_bytes(hashlib.sha256(m).digest(), "big") % n
def sign(d, m, k): r = mul(k, G)[0] % n; return r, inv(k, n) * (z(m) + r * d) % n
def verify(Q, m, sig): r, s = sig; w = inv(s, n); return add(mul(z(m) * w % n, G), mul(r * w % n, Q))[0] % n == r
rnd = random.Random(0); d, k = rnd.randrange(1, n), rnd.randrange(1, n); Q = mul(d, G); a, b = sign(d, b"pay Ann 1", k), sign(d, b"pay Bob 2", k); good, bad = verify(Q, b"pay Ann 1", a), verify(Q, b"pay Ann 9", a)
k2 = (z(b"pay Ann 1") - z(b"pay Bob 2")) * inv(a[1] - b[1], n) % n; d2 = (a[1] * k2 - z(b"pay Ann 1")) * inv(a[0], n) % n; print(f"signature verifies: {good}; altered message verifies: {bad}; equal r values gave the nonce away and recovered the key: {d2 == d}")
H = lambda x: hashlib.sha256(x).digest()
def tree(leaves):
    L = [[H(x) for x in leaves]]
    while len(L[-1]) > 1: r = L[-1] + L[-1][-1:] * (len(L[-1]) % 2); L.append([H(r[i] + r[i + 1]) for i in range(0, len(r), 2)])
    return L
def prove(L, i):
    out = []
    for r in L[:-1]: r = r + r[-1:] * (len(r) % 2); out.append(r[i ^ 1]); i //= 2
    return out
def check(root, x, i, pr):
    h = H(x)
    for s in pr: h = H(s + h) if i & 1 else H(h + s); i //= 2
    return h == root
leaves = [b"%d" % i for i in range(1000)]; T = tree(leaves); proofs = [prove(T, i) for i in (0, 511, 999)]; fine = all(check(T[-1][0], leaves[i], i, q) for i, q in zip((0, 511, 999), proofs)) and not check(T[-1][0], b"x", 511, proofs[1]); size, m = 0, 1_000_000
while m > 1: m = (m + 1) // 2; size += 1
print(f"1,000 leaves: proof of {len(proofs[0])} hashes, {32 * len(proofs[0])} bytes; 1,000,000 leaves: {size} hashes, {32 * size} bytes"); ok = good and not bad and d2 == d and fine and len(proofs[0]) == 10 and size == 20

print("PASS" if ok else "FAIL")
sys.exit(not ok)
