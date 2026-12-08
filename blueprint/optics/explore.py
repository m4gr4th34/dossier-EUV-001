#!/usr/bin/env python3
"""Stage-1 explorations on the traced design (see raytrace.py):
 (a) open the stop from NA 0.25 to 0.30 and 0.33 and report the wavefront error;
 (b) image shift and wavefront change when one mirror's radius changes by one part
     in a billion (what a uniform 1 K warming does at 1 ppb/K expansion)."""
import math, numpy as np, raytrace as rt
P, M = rt.P, rt.M
yc = P["object_heights_mm"][1]
chief = rt.aim(yc, 0, 0)
r0 = abs(rt.trace(yc, chief[0] + P["NA_object"], chief[1])[3][1][0])
print("(a) stop opened beyond the design aperture: RMS wavefront error, nm, at the three field points (focus removed)")
for na in (0.25, 0.30, 0.33):
    rs = r0 * na / 0.25
    try:
        w = [rt.wavefront(y, rs, defocus=True)[0] * 1e6 for y in P["object_heights_mm"]]
        print("  NA %.2f: %s   worst = %.2f nm = %.3f waves" % (na, "  ".join("%.3f" % v for v in w), max(w), max(w) * 1e-6 / rt.LAM))
    except Exception as e:
        print("  NA %.2f: trace failed (%s)" % (na, e))
print("(b) one part per billion change of a mirror's radius of curvature")
_, Q0 = rt.wavefront(yc, r0, rings=1, spokes=4)
w0 = rt.wavefront(yc, r0, defocus=False)[0]
tot = 0.0
for m in M:
    R = m["R"]; m["R"] = R * (1 + 1e-6); rt._cache.clear()
    c = rt.aim(yc, 0, 0); p, d, _, _ = rt.trace(yc, c[0], c[1]); Q = p + (rt.Z_IMG - p[2]) / d[2] * d
    w1 = rt.wavefront(yc, r0, defocus=False)[0]
    dy = (Q[1] - Q0[1]) * 1e6 / 1000.0            # nm per ppb
    dw = math.sqrt(abs(w1**2 - w0**2)) * 1e6 / 1000.0
    tot += dy * dy
    print("  %-3s image shift %8.4f nm per ppb;  added wavefront error about %.4f nm per ppb (mostly focus)" % (m["name"], dy, dw))
    m["R"] = R; rt._cache.clear()
print("  root-sum-square image shift, all six: %.4f nm per ppb -> a 0.285 nm share allows %.2f ppb each" % (math.sqrt(tot), 0.285 / math.sqrt(tot)))
