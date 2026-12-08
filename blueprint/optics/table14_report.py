#!/usr/bin/env python3
"""Report on the recovered NA 0.30 design (zeiss_us7375798_table14_recovered.json, from repair_table14.py)."""
import math, json, numpy as np, raytrace as rt, trace_table14 as T
d = json.load(open(__file__.rsplit('/', 1)[0] + '/zeiss_us7375798_table14_recovered.json')); T.setup(-12, -29); rt.M[:] = d["mirrors"]; rt._cache.clear()
print("changes to the transcription accepted by the image test:", "; ".join(d.get("changes", ["S6 E sign"])) or "none", "(plus S4 A exponent set to -12)")
print("field  mag        telecentricity mrad  NA      RMS fixed plane nm   RMS after refocus nm (waves at 13 nm)")
for y in (100.0, 102.0, 104.0, 106.0, 108.0):
    c = rt.aim(y, 0, 0); p, dd, _, _ = rt.trace(y, c[0], c[1]); Q = p + (rt.Z_IMG - p[2]) / dd[2] * dd
    lm = rt.aim(y, T.RSTOP, 0, guess=c); dm = rt.trace(y, lm[0], lm[1])[1]
    w0 = rt.wavefront(y, T.RSTOP, rings=5, spokes=12, defocus=False)[0] * 1e6; w1 = rt.wavefront(y, T.RSTOP, rings=5, spokes=12, defocus=True)[0] * 1e6
    print("%5.0f %9.6f %12.3f %14.4f %14.2f %16.3f (%.4f)" % (y, Q[1] / y, 1e3 * math.atan2(dd[1], dd[2]), math.sin(math.acos(min(1.0, dd @ dm))), w0, w1, w1 / 13.0))
print("mirror  parent diameter mm   (largest ray height x2 over fields 100-108)")
for i in range(6):
    r = 0.0
    for y in (100.0, 104.0, 108.0):
        c = rt.aim(y, 0, 0)
        for th in np.linspace(0, 2 * math.pi, 12, endpoint=False):
            lm = rt.aim(y, T.RSTOP * math.cos(th), T.RSTOP * math.sin(th), guess=c); q = rt.trace(y, lm[0], lm[1])[3][i]; r = max(r, math.hypot(q[0], q[1]))
    print("S%d %12.0f" % (i + 1, 2 * r))
print("track length object to image: %.1f mm" % T.zi)
