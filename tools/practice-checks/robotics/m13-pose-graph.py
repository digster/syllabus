# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "gtsam"]
# ///
"""RO-01 M13 — what a loop closure repairs, and what one false one destroys.

Checks: odometry round a square drifts by metres; ten true loop closures cut the error several-fold;
one wrong closure among them makes least squares worse than no closures at all; a robust cost
started from the drifted guess throws the true ones out with the false one; graduated
non-convexity rejects only the false one.
"""
import sys

import gtsam
import numpy as np

SIDE, STEP = 25, 1.0; rng = np.random.default_rng(1)
truth = [gtsam.Pose2(0, 0, 0)]                                              # two laps of a 25 m square
for k in range(8 * SIDE - 1): truth.append(truth[-1].compose(gtsam.Pose2(STEP, 0, np.pi / 2 if (k + 1) % SIDE == 0 else 0)))
noise = np.array([0.03, 0.03, np.radians(0.6)]); model = gtsam.noiseModel.Diagonal.Sigmas(noise)
odo = [truth[i].between(truth[i + 1]).compose(gtsam.Pose2(*(noise * rng.normal(size=3)))) for i in range(len(truth) - 1)]
lap = 4 * SIDE; loops = [(i, i + lap, truth[i].between(truth[i + lap]).compose(gtsam.Pose2(*(noise * rng.normal(size=3))))) for i in range(0, lap, 10)]
false = (12, 63, gtsam.Pose2(0, 0, 0))                                       # two corridors that look alike
def solve(closures, how="least squares"):
    g, v, pose = gtsam.NonlinearFactorGraph(), gtsam.Values(), truth[0]; g.add(gtsam.PriorFactorPose2(0, pose, gtsam.noiseModel.Isotropic.Sigma(3, 1e-4))); v.insert(0, pose)
    for i, o in enumerate(odo): g.add(gtsam.BetweenFactorPose2(i, i + 1, o, model)); pose = pose.compose(o); v.insert(i + 1, pose)
    robust = gtsam.noiseModel.Robust.Create(gtsam.noiseModel.mEstimator.GemanMcClure.Create(1.0), model) if how == "Geman-McClure" else model
    for i, j, z in closures: g.add(gtsam.BetweenFactorPose2(i, j, z, robust))
    if how == "GNC":
        p = gtsam.GncLMParams(gtsam.LevenbergMarquardtParams()); p.setKnownInliers(list(range(len(odo) + 1))); r = gtsam.GncLMOptimizer(g, v, p).optimize()
    else: r = gtsam.LevenbergMarquardtOptimizer(g, v).optimize()
    return np.sqrt(np.mean([np.sum((r.atPose2(i).translation() - t.translation()) ** 2) for i, t in enumerate(truth)]))
E = {"odometry only": solve([]), "with 10 true closures": solve(loops), "plus one false, least squares": solve(loops + [false]),
     "plus one false, Geman-McClure": solve(loops + [false], "Geman-McClure"), "plus one false, GNC": solve(loops + [false], "GNC")}
for k, v in E.items(): print(f"   {k:<32} RMS position error {v:6.2f} m")
a, b, c, d, e = E.values(); ok = a > 1 and b < 0.3 * a and c > a and d > 0.9 * a and e < 1.2 * b
print("PASS" if ok else "FAIL"); sys.exit(not ok)
