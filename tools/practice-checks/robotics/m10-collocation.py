# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "casadi"]
# ///
"""RO-01 M10 — a cart-pole swing-up by trapezoidal collocation, replayed blind and re-planned.

Checks: the plan satisfies its own equations at the grid points and misses in between, by an
amount that falls about four-fold when the grid doubles; replayed open loop on the exact model a
coarse plan misses the top; with a pole 10% heavier the blind replay fails and re-planning every
50 ms still gets there.
"""
import sys

import casadi as ca
import numpy as np

M, L, G, T, LIMIT = 1.0, 0.5, 9.81, 2.0, 20.0                              # Kelly's cart-pole; pole mass is an argument
def f(s, u, m, lib=np):
    """State: position, angle from hanging, and their rates."""
    S, C = lib.sin(s[1]), lib.cos(s[1]); d = M + m * S * S
    return [s[2], s[3], (L * m * S * s[3] ** 2 + u + m * G * C * S) / d, -(L * m * C * S * s[3] ** 2 + u * C + (M + m) * G * S) / (L * d)]
def rk4(s, u, m, h):
    F = lambda z: np.array(f(z, u, m)); k1 = F(s); k2 = F(s + h / 2 * k1); k3 = F(s + h / 2 * k2); return s + h / 6 * (k1 + 2 * k2 + 2 * k3 + F(s + h * k3))
GOAL = np.array([1.0, np.pi, 0, 0])
def plan(s0, horizon, N, guess=None, m=0.3):
    """Minimise the integral of squared force; the dynamics hold at the knots by the trapezoid rule."""
    o = ca.Opti(); X, U, h = o.variable(4, N + 1), o.variable(1, N + 1), horizon / N
    o.minimize(h * sum((U[k] ** 2 + U[k + 1] ** 2) / 2 for k in range(N))); D = [ca.vertcat(*f(ca.vertsplit(X[:, k]), U[k], m, ca)) for k in range(N + 1)]
    for k in range(N): o.subject_to(X[:, k + 1] - X[:, k] == h / 2 * (D[k] + D[k + 1]))
    o.subject_to(X[:, 0] == s0); o.subject_to(X[:, N] == GOAL); o.subject_to(o.bounded(-LIMIT, U, LIMIT)); o.subject_to(o.bounded(-2, X[0, :], 2))
    line = np.linspace(s0, GOAL, N + 1).T if guess is None else guess[0]; o.set_initial(X, line); o.set_initial(U, 0 if guess is None else guess[1])
    o.solver("ipopt", {"print_time": 0, "error_on_fail": False}, {"print_level": 0, "max_iter": 200, "sb": "yes"})
    try: s = o.solve()
    except RuntimeError: return None
    return s.value(X), np.atleast_1d(s.value(U))
def replay(U, m, sub=40):
    """Apply the planned force, linear between knots, with no feedback."""
    N = len(U) - 1; h = T / N / sub; s = np.zeros(4)
    for k in range(N):
        for j in range(sub): s = rk4(s, U[k] + (U[k + 1] - U[k]) * (j + 0.5) / sub, m, h)
    return np.degrees(abs(s[1] - np.pi))
plans = {N: plan(np.zeros(4), T, N) for N in (10, 20, 40, 80, 160)}
miss = {N: replay(p[1], 0.3) for N, p in plans.items()}; print("open-loop replay on the exact model, degrees from upright at the end, by grid size:", {k: round(v, 1) for k, v in miss.items()})
heavy = replay(plans[80][1], 0.33)
s, t, guess = np.zeros(4), 0.0, None                                       # re-plan over the time that is left
while t < T - 0.3:
    p = plan(s, T - t, 30, guess)
    if p is not None: held, grid, t0, guess = p[1], np.linspace(t, T, 31), t, None
    for _ in range(50): s = rk4(s, np.interp(t, grid, held), 0.33, 1e-3); t += 1e-3
while t < T: s = rk4(s, np.interp(t, grid, held), 0.33, 1e-3); t += 1e-3
replanned = np.degrees(abs(s[1] - np.pi)); print(f"pole 10% heavier than the model: blind replay ends {heavy:.0f} deg from upright, re-planning every 50 ms {replanned:.0f} deg")
ok = miss[10] > 20 and miss[160] < 2 and 2.5 < miss[40] / miss[80] < 6 and heavy > 3 * replanned
print("PASS" if ok else "FAIL"); sys.exit(not ok)
