#!/usr/bin/env python3
"""Reconstruct and test the NA 0.30 six-mirror design of US 7,375,798, Table 14.

The machine-readable patent text is scrambled. The layout is RECONSTRUCTED here
from the numbers an automated reader returned, on one hypothesis: the table's
extra rows are the planes of other mirrors that the beam crosses (the same
thicknesses recur with opposite signs). Two exponents are plainly corrupt in the
text and are treated as unknowns. The ray trace is the test: only a correct
prescription forms a sharp, telecentric, correctly scaled image."""
import math, sys, itertools, numpy as np, raytrace as rt
t = dict(obj_to_plane=103.2808, s1_back=219.3042, s2_to_s3=219.3042 + 131.2051, s3_to_s4=-(131.2051 + 247.5850),
         s4_to_s5=378.7901 + 134.4001 + 348.5086, s5_to_s6=-348.5086, s6_to_img=348.5086 + 36.1195)
z1 = t["obj_to_plane"] + t["s1_back"]; z2 = z1 - t["s1_back"]; z3 = z2 + t["s2_to_s3"]; z4 = z3 + t["s3_to_s4"]
z5 = z4 + t["s4_to_s5"]; z6 = z5 + t["s5_to_s6"]; zi = z6 + t["s6_to_img"]
ZV = [z1, z2, z3, z4, z5, z6]
CURV = [-0.00061615, 0.00066911, 0.00140031, 0.00143731, 0.00378996, 0.00246680]
ASP = [(-5.19402e-09, 1.09614e-13, -3.44621e-18, 1.58573e-22, -7.07209e-27, 0.0),
       (1.69112e-08, 2.39908e-12, 2.89763e-16, 1.00572e-19, None, 0.0),          # E exponent suspect
       (-8.71271e-10, -1.47622e-15, -3.40869e-20, 4.32196e-24, -2.23484e-28, 0.0),
       (None, 2.65405e-17, -2.01757e-22, 1.14856e-28, 1.49857e-32, -8.61043e-38),  # A exponent corrupt
       (8.54406e-08, 2.25929e-12, 3.36372e-16, 1.92565e-20, 5.75469e-24, 0.0),
       (-3.61754e-12, -8.29704e-16, -1.53440e-20, -2.24433e-25, 5.91279e-30, 0.0)]
RSTOP = 67.2659 / 2

def setup(a4_exp, e2_exp):
    M = []
    for i in range(6):
        A, B, C, D, E, F = ASP[i]
        if i == 3: A = 2.18165 * 10.0 ** a4_exp
        if i == 1: E = 1.84514 * 10.0 ** e2_exp
        M.append(dict(name="S%d" % (i + 1), R=1 / CURV[i], K=0.0, A=A, B=B, C=C, D=D, E=E, F=F))
    rt.M[:] = M; rt.zv[:] = ZV; rt.Z_IMG = zi; rt._cache.clear()

def probe(y0):
    c = rt.aim(y0, 0, 0); p, d, _, _ = rt.trace(y0, c[0], c[1]); Q = p + (rt.Z_IMG - p[2]) / d[2] * d
    w = rt.wavefront(y0, RSTOP, rings=4, spokes=10, defocus=False)[0]
    lm = rt.aim(y0, RSTOP, 0, guess=c); dm = rt.trace(y0, lm[0], lm[1])[1]
    return Q[1] / y0, 1e3 * math.atan2(d[1], d[2]), math.sin(math.acos(min(1.0, d @ dm))), w * 1e6

if __name__ == "__main__":
    print("mirror vertex positions from the object plane (mm):", " ".join("%.4f" % z for z in ZV), "| image at %.4f" % zi)
    best = None
    for a4, e2 in itertools.product((-10, -11, -12, -13, -14), (-22, -23, -24, -25, -29)):
        setup(a4, e2); res = []
        for y0 in (96, 100, 104, 108, 112):
            try: res.append((y0,) + probe(y0))
            except Exception: pass
        if not res: continue
        r = min(res, key=lambda v: v[4])
        if best is None or r[4] < best[2][4]: best = (a4, e2, r)
        print("A4=2.18165e%d E2=1.84514e%d: best field y=%3d mm  mag %.5f  telecentricity %8.3f mrad  NA %.4f  RMS wavefront %10.3f nm" % (a4, e2, r[0], r[1], r[2], r[3], r[4]))
    a4, e2, _ = best; setup(a4, e2)
    print("best hypothesis: A4 exponent %d, E2 exponent %d; field scan:" % (a4, e2))
    for y0 in np.arange(92, 117, 2.0):
        try: print("  y=%5.1f  mag %.6f  tele %7.3f mrad  NA %.4f  RMS %8.3f nm (%.4f waves at 13 nm)" % ((y0,) + probe(y0) + (probe(y0)[3] / 13.0,)))
        except Exception as e: print("  y=%5.1f  trace failed" % y0)
