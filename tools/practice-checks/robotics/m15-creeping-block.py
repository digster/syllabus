# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "mujoco"]
# ///
"""RO-01 M15 — a slab that should not move, and what the contact model does to it.

Checks: on a 15 degree slope with friction 0.6 (it holds to 31 degrees) Coulomb friction says the
slab stays put; MuJoCo's default soft contact lets it creep steadily; raising impratio slows the
creep and the no-slip solver nearly stops it; past the friction angle it slides as theory says, for the
first second (faster, the slab chatters).
"""
import sys

import mujoco
import numpy as np

XML = """<mujoco><option timestep="{h}" gravity="{gx} 0 {gz}" cone="elliptic" impratio="{imp}" noslip_iterations="{ns}"/>
<worldbody><geom type="plane" size="50 5 .1" friction="{mu} 0.005 0.0001"/>
<body pos="0 0 .01"><freejoint/><geom type="box" size=".05 .05 .01" mass="1" friction="{mu} 0.005 0.0001"/></body></worldbody></mujoco>"""
def slide(deg, mu=0.6, imp=1, ns=0, h=0.002, seconds=5.0):
    """Distance slid between second 1 and the end, in millimetres, and the final speed in m/s."""
    a = np.radians(deg); m = mujoco.MjModel.from_xml_string(XML.format(h=h, gx=9.81 * np.sin(a), gz=-9.81 * np.cos(a), mu=mu, imp=imp, ns=ns)); d = mujoco.MjData(m)
    while d.time < 1: mujoco.mj_step(m, d)
    x = d.qpos[0]
    while d.time < seconds: mujoco.mj_step(m, d)
    return 1000 * (d.qpos[0] - x), d.qvel[0]
R = {"defaults": slide(15), "impratio 10": slide(15, imp=10), "impratio 100": slide(15, imp=100), "no-slip solver": slide(15, ns=5)}
for k, (mm, _) in R.items(): print(f"   15 deg slope, {k:<15} crept {mm:8.4f} mm in 4 s")
v = slide(40, seconds=1.0)[1]; theory = 9.81 * (np.sin(np.radians(40)) - 0.6 * np.cos(np.radians(40)))
print(f"   40 deg slope: {v:.2f} m/s after 1 s, Coulomb says {theory:.2f}")
d, ten, hundred, ns = (R[k][0] for k in R); print(f"   friction limit {np.degrees(np.arctan(0.6)):.0f} deg; a real slab at 15 deg moves 0")
ok = d > 1 and ten < d / 3 and hundred < ten / 3 and ns < d / 20 and abs(v / theory - 1) < 0.03
print("PASS" if ok else "FAIL"); sys.exit(not ok)
