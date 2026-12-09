#!/usr/bin/env python3
"""Third rung: independent ray trace of a published eight-mirror, obscured NA 0.5 design.

Prescription: US 8,004,755 (Zeiss), FIG. 11, Tables 2A/2B, as relayed by an
automated page reader (see the JSON for provenance). Rotationally symmetric
aspheres on one axis, so the six-mirror tracer is reused; the pupil is an
annulus because the last two mirrors have holes. Reports magnification, NA,
RMS wavefront error over the annular pupil, mirror sizes, the mask angle, and
the obscuration found by asking which pupil rays fall into the holes.
Run from this directory: python3 trace_obscured.py"""
import sys, math
import numpy as np
sys.argv = [sys.argv[0], __file__.rsplit('/', 1)[0] + '/zeiss_us8004755_table2.json'] if len(sys.argv) < 2 else sys.argv
import raytrace as rt
P, M = rt.P, rt.M; S = rt.STOP

def chief(y0): return rt.aim(y0, 0, 0, guess=[0.0, 0.13])

if __name__ == "__main__":
    yc = P["object_heights_mm"][1]; c = chief(yc)
    rstop = abs(rt.trace(yc, c[0] + P["NA_object"], c[1])[3][S][0])
    print("track %.3f mm; stop on %s, radius %.2f mm; chief ray leaves the mask at %.2f deg to the axis" % (rt.Z_IMG, M[S]["name"], rstop, math.degrees(math.asin(math.hypot(*c)))))
    # which pupil rays fall into the holes of M7 and M8?
    pts = []
    for y0 in P["object_heights_mm"]:
        cc = chief(y0)
        for rho in np.linspace(0.02, 1.0, 50):
            for th in np.linspace(0, 2 * math.pi, 24, endpoint=False):
                lm = rt.aim(y0, rho * rstop * math.cos(th), rho * rstop * math.sin(th), guess=cc)
                p, d, opl, hits = rt.trace(y0, lm[0], lm[1])
                # global positions of the hits on M6, M7, M8
                g = [np.array([h[0], h[1], rt.zv[i] + rt.sag(M[i], h[0] ** 2 + h[1] ** 2)[0]]) for i, h in enumerate(hits)]
                a = g[5] + (rt.zv[7] - g[5][2]) / (g[6][2] - g[5][2]) * (g[6] - g[5])      # M6->M7 beam where it crosses M8's plane
                b = g[7] + (rt.zv[6] - g[7][2]) / d[2] * d                                 # M8->wafer beam where it crosses M7's plane
                pts.append((rho, math.hypot(a[0], a[1]), math.hypot(hits[7][0], hits[7][1]), math.hypot(b[0], b[1]), math.hypot(hits[6][0], hits[6][1])))
    pts = np.array(pts)
    best = None
    for rho_in in np.linspace(0.10, 0.60, 51):
        use = pts[pts[:, 0] >= rho_in]
        hole8, hole7 = use[:, 1].max(), use[:, 3].max()            # holes must pass the used beam
        if use[:, 2].min() >= hole8 and use[:, 4].min() >= hole7:   # and used rays must reflect outside the holes
            best = (rho_in, hole8, hole7); break
    print("smallest inner pupil radius for which no used ray falls in a hole: %s" % ("%.0f%% of the pupil radius (hole in M8 %.0f mm radius, in M7 %.0f mm)" % (100 * best[0], best[1], best[2]) if best else "none found up to 60%"))
    rin = (best[0] if best else 0.36) * rstop
    print("field   mag         image y (mm)   telecentricity (mrad)   RMS WFE nm (waves)    with focus removed")
    for y0 in P["object_heights_mm"]:
        rt._cache.clear(); w, Q = rt.wavefront(y0, rstop, rin=rin, rings=8, spokes=24); wf, _ = rt.wavefront(y0, rstop, rin=rin, rings=8, spokes=24, defocus=True)
        cc = chief(y0); d = rt.trace(y0, cc[0], cc[1])[1]
        print("%6.1f %10.6f %12.6f %18.3f %16.3f (%.4f) %12.3f (%.4f)" % (y0, Q[1] / y0, Q[1], 1e3 * math.atan2(d[1], d[2]), w * 1e6, w / rt.LAM, wf * 1e6, wf / rt.LAM))
    dch = rt.trace(yc, c[0], c[1])[1]; lm = rt.aim(yc, rstop, 0, guess=c); dm = rt.trace(yc, lm[0], lm[1])[1]
    print("image-side NA from the marginal ray: %.4f" % math.sin(math.acos(min(1.0, dch @ dm))))
    print("mirror   used radial zone (mm)    parent diameter (mm)   largest angle of incidence (deg)")
    for i, m in enumerate(M):
        rr, ang = [], []
        for y0 in P["object_heights_mm"]:
            cc = chief(y0)
            for rho in (rin / rstop, 1.0):
                for th in np.linspace(0, 2 * math.pi, 16, endpoint=False):
                    lm = rt.aim(y0, rho * rstop * math.cos(th), rho * rstop * math.sin(th), guess=cc)
                    p = np.array([0.0, y0, 0.0]); d = np.array([lm[0], lm[1], math.sqrt(1 - lm[0] ** 2 - lm[1] ** 2)])
                    for j in range(i + 1):
                        d_in = d; p, d, t, q = rt.hit(j, p, d, {})
                    rr.append(math.hypot(q[0], q[1])); ang.append(0.5 * math.degrees(math.acos(max(-1.0, min(1.0, -(d_in @ d))))) if True else 0)
        print("%-6s %10.1f - %-10.1f %14.0f %24.1f" % (m["name"], min(rr), max(rr), 2 * max(rr), 90 - max(abs(90 - a) for a in ang) if False else max(ang)))
