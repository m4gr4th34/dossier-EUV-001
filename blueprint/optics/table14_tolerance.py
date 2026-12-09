#!/usr/bin/env python3
"""Blocked-light check and tolerances for the recovered NA 0.30 design (ledger D3).

Meridional clearance between every beam segment and every mirror it must miss;
angle of the chief ray at the mask; image shift per unit tilt, sideways shift and
axial shift of each mirror (rigid body, one at a time, uncompensated)."""
import math, json, numpy as np, raytrace as rt, trace_table14 as T
d = json.load(open(__file__.rsplit('/', 1)[0] + '/zeiss_us7375798_table14_recovered.json')); T.setup(-12, -29); rt.M[:] = d["mirrors"]; rt._cache.clear()
FIELDS = (102.0, 104.0, 106.0)
rays = []
for y in FIELDS:
    c = rt.aim(y, 0, 0)
    for r, th in [(0, 0)] + [(1, t) for t in np.linspace(0, 2 * math.pi, 16, endpoint=False)]:
        lm = rt.aim(y, T.RSTOP * r * math.cos(th), T.RSTOP * r * math.sin(th), guess=c)
        p, dd, _, hits = rt.trace(y, lm[0], lm[1])
        end = p + (rt.Z_IMG - p[2]) / dd[2] * dd
        rays.append([np.array([0.0, y, 0.0])] + [np.array(h) + np.array([0, 0, 0]) for h in hits] + [end])
# hits are in mirror-local coordinates (vertex at origin): convert to global z
for ray in rays:
    for i in range(6): ray[i + 1] = ray[i + 1] + np.array([0.0, 0.0, rt.zv[i]])
used = [(min(r[i + 1][1] for r in rays), max(r[i + 1][1] for r in rays)) for i in range(6)]
names = ["mask"] + ["S%d" % i for i in range(1, 7)] + ["wafer"]
worst = (1e9, "")
for k in range(7):
    for j in range(6):
        if j + 1 in (k, k + 1): continue
        ys = []
        for r in rays:
            a, b = r[k], r[k + 1]
            if (a[2] - rt.zv[j]) * (b[2] - rt.zv[j]) < 0: ys.append(a[1] + (rt.zv[j] - a[2]) / (b[2] - a[2]) * (b[1] - a[1]))
        if len(ys) < len(rays): continue
        gap = max(min(ys) - used[j][1], used[j][0] - max(ys))
        if gap < worst[0]: worst = (gap, "%s-%s beam passing S%d" % (names[k], names[k + 1], j + 1))
print("used heights on S1..S6 (mm):", "  ".join("%.0f..%.0f" % u for u in used))
print("smallest meridional clearance over object heights 102-106 mm: %.1f mm (%s)" % worst)
c = rt.aim(104.0, 0, 0); print("chief-ray angle at the mask: %.2f degrees" % math.degrees(math.asin(math.hypot(c[0], c[1]))))
p, dd, _, _ = rt.trace(104.0, c[0], c[1]); Q0 = p + (rt.Z_IMG - p[2]) / dd[2] * dd
print("mirror  image shift per nrad tilt (nm)   per nm sideways (nm)   per nm along the axis (nm)")
tl = []; dc = []
for i in range(6):
    s = []
    for pert in [(1e-7, 0, 0), (0, 1e-4, 0), (0, 0, 1e-4)]:
        rt._cache.clear(); cc = rt.aim(104.0, 0, 0, {i: pert}); p, dd, _, _ = rt.trace(104.0, cc[0], cc[1], {i: pert})
        Q = p + (rt.Z_IMG - p[2]) / dd[2] * dd; s.append((Q[1] - Q0[1]) * 1e6 / 100.0)
    tl.append(s[0]); dc.append(s[1]); print("S%d %22.3f %24.3f %24.3f" % (i + 1, *s))
share = 0.9 / math.sqrt(10); rt_ = math.sqrt(sum(v * v for v in tl)); rd = math.sqrt(sum(v * v for v in dc))
print("root-sum-square: tilt %.3f nm/nrad -> %.3f nrad each;  sideways %.3f nm/nm -> %.3f nm each" % (rt_, share / rt_, rd, share / rd))
