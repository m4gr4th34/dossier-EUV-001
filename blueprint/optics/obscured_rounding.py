#!/usr/bin/env python3
"""How much wavefront error does the printed precision of the NA 0.5 table itself allow?

Every radius is printed to 1 um and every aspheric coefficient to six
significant figures. Perturb each within half of its last printed digit, at
random, refocus, and see how far the RMS wavefront error moves. If the spread
is comparable with the gap between this trace (0.08 waves) and the patent's
figure (0.044), rounding alone can account for the gap. Run from this directory."""
import sys, math, copy
import numpy as np
sys.argv = [sys.argv[0], __file__.rsplit('/', 1)[0] + '/zeiss_us8004755_table2.json']
import raytrace as rt
S = rt.STOP; M0 = copy.deepcopy(rt.M); Z0 = list(rt.zv); ZI = rt.Z_IMG
_aim = rt.aim
rt.aim = lambda y, tx, ty, pert={}, x0=0.0, guess=None: _aim(y, tx, ty, pert, x0, guess if guess is not None else [0.0, 0.13])
c = rt.aim(52.0, 0, 0); rstop = abs(rt.trace(52.0, c[0] + 0.125, c[1])[3][S][0]); rin = 0.35 * rstop
def rms_refocused():
    out = []
    for y in (52.0, 54.0, 56.0):
        rt._cache.clear(); out.append(rt.wavefront(y, rstop, rin=rin, rings=4, spokes=10, defocus=True)[0] / rt.LAM)
    return float(np.mean(out))
def half_digit(x):                       # half a unit in the sixth significant figure
    return 0.0 if x == 0 else 0.5 * 10 ** (math.floor(math.log10(abs(x))) - 5)
if __name__ == "__main__":
    base = rms_refocused(); print("as relayed, focus term removed: mean RMS over the field %.4f waves" % base)
    rng = np.random.default_rng(3); vals = []
    for trial in range(24):
        for m, m0 in zip(rt.M, M0):
            m["R"] = m0["R"] + rng.uniform(-0.0005, 0.0005)
            for k in "ABCDE": m[k] = m0[k] + rng.uniform(-1, 1) * half_digit(m0[k])
        for i in range(8): rt.zv[i] = Z0[i] + rng.uniform(-0.0005, 0.0005)
        vals.append(rms_refocused())
    vals = np.array(vals)
    print("24 random roundings within the printed precision: min %.4f  median %.4f  max %.4f waves" % (vals.min(), np.median(vals), vals.max()))
    # which coefficients matter most: one at a time, + half a digit
    for m, m0 in zip(rt.M, M0): m.update(m0)
    for i in range(8): rt.zv[i] = Z0[i]
    print("change in RMS (waves) from +half a digit on one coefficient:")
    for m, m0 in zip(rt.M, M0):
        row = []
        for k in "ABCDE":
            m[k] = m0[k] + half_digit(m0[k]); row.append(rms_refocused() - base); m[k] = m0[k]
        print("  %s " % m["name"] + " ".join("%+.4f" % x for x in row))
