# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scikit-learn"]
# ///
"""AI-02 M15 — where a Gaussian process admits ignorance.

Checks: inside the data the band is close to the noise; well outside it returns to the
prior's width; and the learned noise level is the part that never shrinks.
"""
import sys
import warnings

import numpy as np
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import RBF, ConstantKernel, WhiteKernel

warnings.filterwarnings("ignore"); rng = np.random.default_rng(0)
x = np.sort(rng.uniform(-3, 3, 20)); y = np.sin(1.5 * x) + 0.15 * rng.normal(size=20)
gp = GaussianProcessRegressor(ConstantKernel(1) * RBF(1) + WhiteKernel(0.1), n_restarts_optimizer=5, random_state=0).fit(x[:, None], y)
noise = gp.kernel_.k2.noise_level ** 0.5; sd = lambda p: gp.predict(np.atleast_2d(p).T, return_std=True)[1]
inside, outside = sd(np.linspace(-2, 2, 50)).mean(), sd(np.array([8.0, 12.0])).mean(); print(f"noise learned {noise:.2f} (true 0.15); standard deviation inside the data {inside:.2f}, far outside {outside:.2f}")
ok = 0.08 < noise < 0.25 and inside < 1.6 * noise and outside > 4 * inside

print("PASS" if ok else "FAIL")
sys.exit(not ok)
