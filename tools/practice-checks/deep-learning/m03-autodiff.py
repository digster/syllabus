# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""AI-03 M03 — a scalar autodiff engine, checked, with forward mode timed against reverse.

Checks: reverse-mode gradients agree with central differences for every operation; the
engine learns two interleaved half-moons; and the ratio of forward-mode to reverse-mode
time for a full gradient grows in proportion to the number of parameters.
"""
import math
import random
import sys
import time

class V:
    __slots__ = ("x", "g", "p", "d")
    def __init__(s, x, p=(), d=()): s.x, s.g, s.p, s.d = x, 0.0, p, d
    def __add__(s, o): o = o if isinstance(o, V) else V(o); return V(s.x + o.x, (s, o), (1.0, 1.0))
    def __mul__(s, o): o = o if isinstance(o, V) else V(o); return V(s.x * o.x, (s, o), (o.x, s.x))
    def __pow__(s, k): return V(s.x ** k, (s,), (k * s.x ** (k - 1),))
    def tanh(s): t = math.tanh(s.x); return V(t, (s,), (1 - t * t,))
    def back(s):
        order, seen, stack = [], set(), [(s, False)]
        while stack:
            n, done = stack.pop()
            if done: order.append(n)
            elif id(n) not in seen: seen.add(id(n)); stack.append((n, True)); stack.extend((q, False) for q in n.p)
        s.g = 1.0
        for n in reversed(order):
            for q, d in zip(n.p, n.d): q.g += d * n.g
class Dual:                                                     # forward mode: a value and one directional derivative
    __slots__ = ("x", "t")
    def __init__(s, x, t=0.0): s.x, s.t = x, t
    def __add__(s, o): return Dual(s.x + o.x, s.t + o.t) if isinstance(o, Dual) else Dual(s.x + o, s.t)
    def __mul__(s, o): return Dual(s.x * o.x, s.t * o.x + s.x * o.t) if isinstance(o, Dual) else Dual(s.x * o, s.t * o)
    def tanh(s): t = math.tanh(s.x); return Dual(t, (1 - t * t) * s.t)
def net(w, x, h):                                               # 2 inputs, h hidden units, one output: 4h + 1 parameters
    out = w[-1]
    for i in range(h): out = out + (w[4 * i] * x[0] + w[4 * i + 1] * x[1] + w[4 * i + 2]).tanh() * w[4 * i + 3]
    return out
random.seed(0); worst = 0
for f in (lambda a, b: a + b, lambda a, b: a * b, lambda a, b: (a * a + 1.0) ** 0.7, lambda a, b: (a * b).tanh()):
    a, b = random.uniform(0.3, 1), random.uniform(0.3, 1); u, v = V(a), V(b); f(u, v).back(); e = 1e-6; num = [(f(V(a + e), V(b)).x - f(V(a - e), V(b)).x) / (2 * e), (f(V(a), V(b + e)).x - f(V(a), V(b - e)).x) / (2 * e)]; worst = max(worst, abs(num[0] - u.g), abs(num[1] - v.g))
print(f"largest disagreement with central differences {worst:.1e}")
data = []
for i in range(60): t = random.random() * math.pi; s = i % 2; data.append(((math.cos(t) + s * 1 - 0.5 + random.gauss(0, 0.08), (math.sin(t) if not s else -math.sin(t) + 0.5) - 0.25 + random.gauss(0, 0.08)), 1 - 2 * s))
w = [random.gauss(0, 1) for _ in range(4 * 12 + 1)]; m = [0.0] * len(w); r = [0.0] * len(w)
for step in range(1, 251):
    p = [V(z) for z in w]; loss = V(0.0)
    for x, y in random.sample(data, 20): loss = loss + (net(p, x, 12) + (-y)) ** 2
    loss.back()
    for i, q in enumerate(p): m[i] = 0.9 * m[i] + 0.1 * q.g; r[i] = 0.99 * r[i] + 0.01 * q.g ** 2; w[i] -= 0.05 * m[i] / (1 - 0.9 ** step) / ((r[i] / (1 - 0.99 ** step)) ** 0.5 + 1e-8)
acc = sum((net([V(z) for z in w], x, 12).x > 0) == (y > 0) for x, y in data) / len(data); print(f"half-moons fitted: {acc:.0%}"); ratio = {}
for h in (2, 25, 250):
    n = 4 * h + 1; w = [random.gauss(0, 1) for _ in range(n)]; k = max(1, 2000 // n); t0 = time.perf_counter()
    for _ in range(k): p = [V(z) for z in w]; net(p, (0.3, 0.7), h).back()
    rev = (time.perf_counter() - t0) / k; dirs = min(n, 20); t0 = time.perf_counter()
    for i in range(dirs): fw = net([Dual(z, float(j == i)) for j, z in enumerate(w)], (0.3, 0.7), h).t; assert abs(fw - p[i].g) < 1e-9
    fwd = (time.perf_counter() - t0) / dirs * n; ratio[n] = fwd / rev; print(f"{n:5} parameters: reverse {rev * 1e3:7.3f} ms, forward (one pass a parameter) {fwd * 1e3:9.3f} ms, ratio {ratio[n]:.1f}")
r1, r2, r3 = ratio.values(); ok = worst < 1e-6 and acc > 0.95 and r1 < r2 < r3 and 4 < r3 / r2 < 25

print("PASS" if ok else "FAIL")
sys.exit(not ok)
