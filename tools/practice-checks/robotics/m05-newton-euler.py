# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "pin"]
# ///
"""RO-01 M05 — recursive Newton-Euler by hand, checked against Pinocchio, then integrated.

Checks: a thirty-line inverse dynamics agrees with the library; the mass matrix read off it
one column at a time is symmetric and positive definite; a passive swing keeps its energy
under RK4, while at the same 1 ms step both Euler methods drift by a tenth or more in 40 s. The
semi-implicit one is no rescue here: it conserves energy when the mass matrix is constant.
"""
import sys

import numpy as np
import pinocchio as pin

model = pin.buildSampleModelManipulator(); data = model.createData(); n = model.nv; g = np.array([0, 0, -9.81])
AXIS = {"JointModelRX": 0, "JointModelRY": 1, "JointModelRZ": 2}; axes = [np.eye(3)[AXIS[model.joints[i + 1].shortname()]] for i in range(n)]
place = [(model.jointPlacements[i + 1].rotation, model.jointPlacements[i + 1].translation) for i in range(n)]
body = [(model.inertias[i + 1].mass, model.inertias[i + 1].lever, model.inertias[i + 1].inertia) for i in range(n)]
assert [model.parents[i + 1] for i in range(n)] == list(range(n)), "a serial chain is assumed"
def turn(a, t):
    K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]]); return np.eye(3) + np.sin(t) * K + (1 - np.cos(t)) * K @ K
def rnea(q, v, a, gravity=g):
    """Outward: velocities and accelerations. Inward: forces. One pass each, linear in the joints."""
    w, dw, acc, F, N, Rs = np.zeros(3), np.zeros(3), -gravity, [], [], []
    for i in range(n):
        R = place[i][0] @ turn(axes[i], q[i]); p = place[i][1]; Rs.append(R)
        acc = R.T @ (acc + np.cross(dw, p) + np.cross(w, np.cross(w, p))); w0 = R.T @ w
        dw = R.T @ dw + np.cross(w0, axes[i] * v[i]) + axes[i] * a[i]; w = w0 + axes[i] * v[i]
        m, c, I = body[i]; ac = acc + np.cross(dw, c) + np.cross(w, np.cross(w, c))
        F.append(m * ac); N.append(I @ dw + np.cross(w, I @ w) + np.cross(c, m * ac))
    tau, f, t = np.zeros(n), np.zeros(3), np.zeros(3)
    for i in reversed(range(n)):
        f, t = f + F[i], t + N[i]; tau[i] = axes[i] @ t; f = Rs[i] @ f; t = Rs[i] @ t + np.cross(place[i][1], f)
    return tau
rng = np.random.default_rng(0); worst = 0
for _ in range(200):
    q, v, a = rng.uniform(-3, 3, (3, n)); worst = max(worst, np.abs(rnea(q, v, a) - pin.rnea(model, data, q, v, a)).max())
mass = lambda q: np.array([rnea(q, np.zeros(n), e, np.zeros(3)) for e in np.eye(n)]).T
M = mass(q); sym, low = np.abs(M - M.T).max(), np.linalg.eigvalsh((M + M.T) / 2).min()
print(f"Newton-Euler against Pinocchio, 200 random states: worst torque differs by {worst:.1e} Nm")
print(f"mass matrix from {n} calls: asymmetry {sym:.1e}, smallest eigenvalue {low:.3f}")
acc = lambda q, v: pin.aba(model, data, q, v, np.zeros(n)); energy = lambda q, v: pin.computeMechanicalEnergy(model, data, q, v)
def swing(method, h=1e-3, seconds=5):
    """Worst energy error over a passive swing, as a share of the peak kinetic energy."""
    q, v = np.full(n, 0.6), np.zeros(n); e0 = energy(q, v); worst = 0; scale = 0
    for _ in range(int(seconds / h)):
        if method == "explicit": q, v = q + h * v, v + h * acc(q, v)
        elif method == "semi-implicit": v = v + h * acc(q, v); q = q + h * v
        else:
            k1 = (v, acc(q, v)); k2 = (v + h / 2 * k1[1], acc(q + h / 2 * k1[0], v + h / 2 * k1[1])); k3 = (v + h / 2 * k2[1], acc(q + h / 2 * k2[0], v + h / 2 * k2[1])); k4 = (v + h * k3[1], acc(q + h * k3[0], v + h * k3[1]))
            q, v = q + h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]), v + h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        worst = max(worst, abs(energy(q, v) - e0)); scale = max(scale, pin.computeKineticEnergy(model, data, q, v))
    return worst / scale
drift = {m: [swing(m, seconds=s) for s in (5, 40)] for m in ("explicit", "semi-implicit", "rk4")}
print("worst energy error of a passive swing at 1 ms, over 5 s and over 40 s:", {k: " -> ".join(f"{x:.1e}" for x in v) for k, v in drift.items()})
ok = worst < 1e-8 and sym < 1e-10 and low > 0 and drift["rk4"][1] < 1e-4 and drift["explicit"][1] > 3 * drift["explicit"][0] and min(drift["explicit"][1], drift["semi-implicit"][1]) > 0.05
print("PASS" if ok else "FAIL"); sys.exit(not ok)
