# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""CS-01 M09 — an EVM interpreter for a subset, and a storage slot computed by hand.

Checks: a hand-assembled loop sums one to ten and stores it; the same loop without an
exit halts on out-of-gas with its storage writes rolled back; a jump into push data is
refused; and the slot of a mapping entry matches a published example of Solidity's rule
(keccak of key and slot), which needs Keccak-256 and not SHA3-256.
"""
import sys

def keccak(data):                                               # Keccak-256 with the original padding, as Ethereum uses it
    M = (1 << 64) - 1; rot = lambda x, n: ((x << n) | (x >> (64 - n))) & M if n else x; A = [[0] * 5 for _ in range(5)]; q = bytearray(data) + b"\x01"; q += b"\0" * (-len(q) % 136); q[-1] |= 0x80
    for o in range(0, len(q), 136):
        for i in range(17): A[i % 5][i // 5] ^= int.from_bytes(q[o + 8 * i:o + 8 * i + 8], "little")
        R = 1
        for _ in range(24):
            C = [A[x][0] ^ A[x][1] ^ A[x][2] ^ A[x][3] ^ A[x][4] for x in range(5)]; D = [C[x - 1] ^ rot(C[(x + 1) % 5], 1) for x in range(5)]; A = [[A[x][y] ^ D[x] for y in range(5)] for x in range(5)]; x, y, cur = 1, 0, A[1][0]
            for t in range(24): x, y = y, (2 * x + 3 * y) % 5; cur, A[x][y] = A[x][y], rot(cur, (t + 1) * (t + 2) // 2 % 64)
            for y in range(5): T = [A[x][y] for x in range(5)]; [A[x].__setitem__(y, T[x] ^ (~T[(x + 1) % 5] & T[(x + 2) % 5] & M)) for x in range(5)]
            for j in range(7):
                R = ((R << 1) ^ ((R >> 7) * 0x71)) % 256
                if R & 2: A[0][0] ^= 1 << ((1 << j) - 1)
    return b"".join(A[i % 5][i // 5].to_bytes(8, "little") for i in range(4))
COST = {0x01: 3, 0x03: 3, 0x15: 3, 0x51: 3, 0x52: 3, 0x54: 2100, 0x55: 22100, 0x56: 8, 0x57: 10, 0x5B: 1, 0x80: 3, 0x81: 3, 0x90: 3, 0x50: 2, 0x00: 0}
def run(code, gas):
    dests, i = set(), 0
    while i < len(code): dests |= {i} if code[i] == 0x5B else set(); i += 1 + (code[i] - 0x5F if 0x60 <= code[i] <= 0x7F else 0)
    st, mem, store, pc, W = [], {}, {}, 0, 1 << 256
    while pc < len(code):
        op = code[pc]; gas -= 3 if 0x60 <= op <= 0x7F else COST[op]
        if gas < 0: return "out of gas", {}, 0                   # everything this call wrote is undone
        if op == 0: break
        if 0x60 <= op <= 0x7F: n = op - 0x5F; st.append(int.from_bytes(code[pc + 1:pc + 1 + n], "big")); pc += n
        elif op == 0x01: st.append((st.pop() + st.pop()) % W)
        elif op == 0x03: a = st.pop(); st.append((a - st.pop()) % W)
        elif op == 0x15: st.append(int(st.pop() == 0))
        elif op == 0x50: st.pop()
        elif op == 0x51: st.append(mem.get(st.pop(), 0))
        elif op == 0x52: a = st.pop(); mem[a] = st.pop()
        elif op == 0x54: st.append(store.get(st.pop(), 0))
        elif op == 0x55: a = st.pop(); store[a] = st.pop()
        elif op == 0x80: st.append(st[-1])
        elif op == 0x81: st.append(st[-2])
        elif op == 0x90: st[-1], st[-2] = st[-2], st[-1]
        elif op in (0x56, 0x57):
            to = st.pop(); go = op == 0x56 or st.pop()
            if go:
                if to not in dests: return "bad jump", {}, 0
                pc = to; continue
        pc += 1
    return "stopped", store, gas
loop = bytes.fromhex("600a 6000 5b 81 01 90 6001 90 03 90 81 6004 57 6000 55 00".replace(" ", ""))        # n = 10, total = 0; add n, decrease n, repeat while n is not zero
forever = bytes.fromhex("6001 6000 55 5b 6005 56".replace(" ", "")); inside = bytes.fromhex("6004 56 61 5b5b 00".replace(" ", ""))
a, b, c = run(loop, 100_000), run(forever, 100_000), run(inside, 100_000); print("loop:", a); print("endless loop:", b); print("jump into push data:", c)
empty, slot = keccak(b"").hex(), keccak((1).to_bytes(32, "big") + (0).to_bytes(32, "big")).hex(); print("keccak of nothing", empty[:16], "| slot of mapping[1] at slot 0:", slot[:16])
ok = a[0] == "stopped" and a[1] == {0: 55} and b == ("out of gas", {}, 0) and c[0] == "bad jump" and empty.startswith("c5d2460186f7233c") and slot.startswith("ada5013122d395ba")

print("PASS" if ok else "FAIL")
sys.exit(not ok)
