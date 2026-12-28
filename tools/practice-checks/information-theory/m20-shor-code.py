# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""MA-01 M20 — conditional entropy of a Bell pair, and the nine-qubit code.

Checks: S(A|B) = -1; all 27 single-qubit Pauli errors on Shor's code are corrected from
the syndrome alone. Phase errors on the three qubits of one block share a syndrome and
one correction serves all three, so "the right syndrome" does not name the qubit.
"""
import functools
import sys

import numpy as np

I, X, Z = np.eye(2), np.array([[0, 1], [1, 0]]), np.diag([1, -1]); P = {"X": X, "Y": X @ Z, "Z": Z}      # real Y, up to a phase
entropy = lambda r: -sum(p * np.log2(p) for p in np.linalg.eigvalsh(r) if p > 1e-12)
bell = np.array([1, 0, 0, 1]) / 2 ** 0.5; rho = np.outer(bell, bell); B = np.einsum("ijil->jl", rho.reshape(2, 2, 2, 2))
print(f"S(AB) = {abs(entropy(rho)):.0f}, S(A) = S(B) = {entropy(B):.0f}, S(A|B) = {entropy(rho) - entropy(B):.0f}")
def apply(op, q, v):
    return np.moveaxis(np.tensordot(op, v.reshape([2] * 9), (1, q)), 0, q).reshape(-1)
def on(kinds, v): return functools.reduce(lambda u, kq: apply(P[kq[0]], kq[1], u), kinds, v)
e = np.eye(8); plus, minus = (e[0] + e[7]) / 2 ** 0.5, (e[0] - e[7]) / 2 ** 0.5
zero, one = (functools.reduce(np.kron, [v] * 3) for v in (plus, minus)); psi = 0.6 * zero + 0.8 * one
checks = [[("Z", 3 * b + i), ("Z", 3 * b + i + 1)] for b in range(3) for i in (0, 1)] + [[("X", q) for q in range(3 * b, 3 * b + 6)] for b in (0, 1)]
syndrome = lambda v: tuple(int(round(v @ on(c, v))) for c in checks)
table, right = {}, 0
for k in "XZY":
    for q in range(9): table.setdefault(syndrome(on([(k, q)], psi)), (k, q))
for k in "XYZ":
    for q in range(9):
        bad = on([(k, q)], psi); right += abs(psi @ on([table[syndrome(bad)]], bad)) > 1 - 1e-9
print(f"{right} of 27 errors corrected using {len(table)} distinct syndromes")
ok = right == 27 and len(table) == 21 and abs(entropy(rho) - entropy(B) + 1) < 1e-9

print("PASS" if ok else "FAIL")
sys.exit(not ok)
