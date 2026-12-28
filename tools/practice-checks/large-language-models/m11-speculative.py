# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""AI-04 M11 — speculative decoding gives the target's distribution exactly, and when it pays.

A small Markov target model and drafts of different quality. Checks: the output matches
direct sampling from the target within sampling error whatever the draft; the acceptance
rate equals one minus the distance between the two models; and with a draft costing a
fifth of the target the speed-up falls from about 2.5 at 94% accepted to nothing at 48%.
"""
import sys

import numpy as np

rng = np.random.default_rng(0); V = 12; P = rng.dirichlet(np.ones(V) * 0.5, V); ok = True
def stat(M): w, v = np.linalg.eig(M.T); p = np.real(v[:, np.argmax(np.real(w))]); return p / p.sum()
def spec(Q, K, n):
    cP, cQ = P.cumsum(1), Q.cumsum(1); R = np.maximum(P - Q, 0); R = R / np.maximum(R.sum(1, keepdims=True), 1e-300); cR = R.cumsum(1); s, out, calls, prop, acc = 0, [], 0, 0, 0; pick = lambda c: min(int(np.searchsorted(c, rng.random())), V - 1)
    while len(out) < n:
        calls += 1; ctx = s; good = True
        for _ in range(K):
            x = pick(cQ[ctx]); prop += 1
            if rng.random() < P[ctx, x] / Q[ctx, x]: out.append(x); ctx = x; acc += 1
            else: x = pick(cR[ctx]); out.append(x); ctx = x; good = False; break
        if good: x = pick(cP[ctx]); out.append(x); ctx = x                            # the free extra token when everything was accepted
        s = ctx
    return np.array(out[:n]), calls, acc / prop
n = 60_000; pi = stat(P); want = pi[:, None] * P
for name, mix in (("close draft", 0.1), ("middling draft", 0.45), ("poor draft", 0.9)):
    Q = (1 - mix) * P + mix * rng.dirichlet(np.ones(V) * 0.5, V); Q = np.maximum(Q, 1e-4); Q /= Q.sum(1, keepdims=True); out, calls, acc = spec(Q, 4, n); got = np.zeros((V, V)); np.add.at(got, (out[:-1], out[1:]), 1 / (n - 1)); tv = 0.5 * np.abs(got - want).sum(); exp_ = (pi @ np.minimum(P, Q).sum(1)); per = n / calls; speed = per / (1 + 4 * 0.2)
    print(f"{name:15}: accepted {acc:.0%} of proposals (one minus the distance is {exp_:.0%}); pairs differ from the target's by {tv:.3f}; {per:.2f} tokens a call, speed-up {speed:.2f}"); ok &= tv < 0.02 and abs(acc - exp_) < 0.05; last = speed; first = speed if name == "close draft" else first
s, d = 0, []
for _ in range(n): s = min(int(np.searchsorted(P[s].cumsum(), rng.random())), V - 1); d.append(s)
d = np.array(d); g = np.zeros((V, V)); np.add.at(g, (d[:-1], d[1:]), 1 / (n - 1)); print(f"direct sampling differs from the exact pair frequencies by {0.5 * np.abs(g - want).sum():.3f}, which is the noise level"); ok &= first > 2 and last < 1.15

print("PASS" if ok else "FAIL")
sys.exit(not ok)
