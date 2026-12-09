#!/usr/bin/env python3
"""Can the residual error of the traced NA 0.5 design be table rounding?

The patent prints vertex spacings to 1 um. Let every vertex and the image
plane move by at most +-1 um and ask how low the RMS wavefront error over the
ring field can go. Run from this directory."""
import sys, math
import numpy as np
from scipy.optimize import minimize
sys.argv = [sys.argv[0], __file__.rsplit('/', 1)[0] + '/zeiss_us8004755_table2.json']
import raytrace as rt
S = rt.STOP; Z0 = list(rt.zv); ZI = rt.Z_IMG
_aim = rt.aim
rt.aim = lambda y, tx, ty, pert={}, x0=0.0, guess=None: _aim(y, tx, ty, pert, x0, guess if guess is not None else [0.0, 0.13])
c = rt.aim(52.0, 0, 0); rstop = abs(rt.trace(52.0, c[0] + 0.125, c[1])[3][S][0]); rin = 0.35 * rstop
FIELDS = (52.0, 54.0, 56.0)
def rms(v, rings=4, spokes=10):
    for i in range(8): rt.zv[i] = Z0[i] + 1e-3 * math.tanh(v[i])         # each vertex within +-1 um
    rt.Z_IMG = ZI + 1e-3 * math.tanh(v[8])
    out = []
    for y in FIELDS:
        rt._cache.clear(); out.append(rt.wavefront(y, rstop, rin=rin, rings=rings, spokes=spokes)[0] / rt.LAM)
    return out
if __name__ == "__main__":
    print("as printed:            RMS waves at 52/54/56 mm:", ["%.4f" % x for x in rms(np.zeros(9), 6, 16)])
    r = minimize(lambda v: sum(x * x for x in rms(v)), np.zeros(9), method="Powell", options=dict(maxfev=700, xtol=1e-3, ftol=1e-4))
    print("vertices moved <= 1 um: RMS waves at 52/54/56 mm:", ["%.4f" % x for x in rms(r.x, 6, 16)])
    print("moves (um): mirrors", ["%+.2f" % math.tanh(x) for x in r.x[:8]], "image %+.2f" % math.tanh(r.x[8]))
