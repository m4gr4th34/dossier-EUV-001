#!/usr/bin/env python3
"""Stage 1: re-optimise the traced public six-mirror design (NA 0.25) for NA 0.33.

A vectorised ray tracer (same conventions as raytrace.py) and a damped
least-squares optimisation of the mirror shapes only (radius, conic and even
asphere terms; spacings fixed). Merit: optical path difference of each ray
against the ideal image point (object height / 4 on the fixed image plane) at
five field heights, which penalises wavefront error, distortion and defocus
together. Also reports beam clearances in the meridional plane.
Writes hudyma_reopt_na033.json. Run: python3 design033.py"""
import json, math, sys, copy
import numpy as np
from scipy.optimize import least_squares

HERE = __file__.rsplit('/', 1)[0]
P = json.load(open(HERE + '/hudyma_us6033079_emb1.json'))
NA_IMG = float(sys.argv[1]) if len(sys.argv) > 1 else 0.33
NAO = NA_IMG / 4
FIELDS = np.array([116.0, 118.0, 120.0, 122.0, 124.0])
KEYS = ["R", "K", "A", "B", "C", "D", "E"]
HREF = [130.0, 105.0, 115.0, 395.0, 60.0, 165.0]
zv, z = [], P["object_to_M1"]
for m in P["mirrors"]:
    zv.append(z); z += m["t"]
Z_IMG = z

def sag(m, u):
    c = 1.0 / m["R"]; s = np.sqrt(1 - (1 + m["K"]) * c * c * u)
    return (c * u / (1 + s) + m["A"] * u**2 + m["B"] * u**3 + m["C"] * u**4 + m["D"] * u**5 + m["E"] * u**6,
            c / (2 * s) + 2 * m["A"] * u + 3 * m["B"] * u**2 + 4 * m["C"] * u**3 + 5 * m["D"] * u**4 + 6 * m["E"] * u**5)

def trace(M, p, d, upto=6):
    opl = np.zeros(len(p)); hits = []
    for i in range(upto):
        m = M[i]; t = (zv[i] - p[:, 2]) / d[:, 2]
        for _ in range(40):
            q = p + t[:, None] * d; u = q[:, 0]**2 + q[:, 1]**2; s, s1 = sag(m, u)
            F = q[:, 2] - zv[i] - s; dF = d[:, 2] - 2 * s1 * (q[:, 0] * d[:, 0] + q[:, 1] * d[:, 1])
            dt = F / dF; t = t - dt
            if np.abs(dt).max() < 1e-13: break
        q = p + t[:, None] * d; u = q[:, 0]**2 + q[:, 1]**2; _, s1 = sag(m, u)
        n = np.stack([-2 * s1 * q[:, 0], -2 * s1 * q[:, 1], np.ones(len(q))], 1); n /= np.linalg.norm(n, axis=1)[:, None]
        d = d - 2 * (d * n).sum(1)[:, None] * n; opl += np.abs(t); p = q; hits.append(q)
    return p, d, opl, hits

def dirs(l, mm):
    return np.stack([l, mm, np.sqrt(1 - l * l - mm * mm)], 1)

def chief(M):
    mm = np.zeros(len(FIELDS)); p0 = np.stack([0 * FIELDS, FIELDS, 0 * FIELDS], 1)
    for _ in range(6):
        f = lambda v: trace(M, p0, dirs(0 * v, v), 2)[0][:, 1]
        f0 = f(mm); h = 1e-7; mm = mm - f0 / ((f(mm + h) - f0) / h)
    return mm

RINGS, SPOKES = 4, 10
PUP = [(0.0, 0.0)] + [(math.sqrt((k + 0.5) / RINGS) * math.cos(2 * math.pi * (j + 0.5 * (k % 2)) / SPOKES),
                       math.sqrt((k + 0.5) / RINGS) * math.sin(2 * math.pi * (j + 0.5 * (k % 2)) / SPOKES))
                      for k in range(RINGS) for j in range(SPOKES)]
PUP = np.array(PUP)

def rays(M):
    mc = chief(M); n = len(PUP)
    p = np.repeat(np.stack([0 * FIELDS, FIELDS, 0 * FIELDS], 1), n, 0)
    l = np.tile(PUP[:, 0], len(FIELDS)) * NAO; mm = np.repeat(mc, n) + np.tile(PUP[:, 1], len(FIELDS)) * NAO
    return p, dirs(l, mm), mc

def opd(M):
    p, d, mc = rays(M); n = len(PUP)
    q, dd, opl, hits = trace(M, p, d)
    Q = np.stack([0 * p[:, 1], p[:, 1] / 4, 0 * p[:, 1] + Z_IMG], 1)
    W = (opl + ((Q - q) * dd).sum(1)).reshape(len(FIELDS), n)
    W = (W - W.mean(1, keepdims=True)) * 1e6                      # nm
    tele = np.arctan2(dd[::n, 1], dd[::n, 2]) * 1e6               # chief-ray angle at wafer, urad
    return W, tele, hits, p, d

def build(x, M0):
    M = copy.deepcopy(M0); k = 0
    for i, m in enumerate(M):
        m["R"] = M0[i]["R"] * (1 + 1e-3 * x[k]); m["K"] = M0[i]["K"] + 1e-1 * x[k + 1]; k += 2
        for j, key in enumerate(["A", "B", "C", "D", "E"]):
            m[key] = M0[i][key] + x[k] * 1e-3 / HREF[i] ** (4 + 2 * j); k += 1
    return M

def resid(x, M0):
    try:
        W, tele, _, _, _ = opd(build(x, M0))
    except Exception:
        return np.full(len(FIELDS) * len(PUP) + len(FIELDS), 1e3)
    r = np.concatenate([W.ravel(), tele * 0.02])
    return np.where(np.isfinite(r), r, 1e3)

def report(tag, M):
    W, tele, hits, p, d = opd(M)
    rms = np.sqrt((W**2).mean(1))
    print("%s  RMS OPD vs ideal image point, nm, at fields %s: %s  (worst %.3f nm = %.4f waves); telecentricity <= %.1f urad"
          % (tag, FIELDS.astype(int).tolist(), " ".join("%.3f" % v for v in rms), rms.max(), rms.max() / (P["wavelength_nm"]), np.abs(tele).max()))
    return hits, p, d

def clearance(M, hits, p0):
    """Meridional check: does any beam pass through the used part of a mirror it should miss?"""
    pts = [p0] + hits + [None]
    worst = (1e9, "")
    used = [(h[:, 1].min(), h[:, 1].max()) for h in hits]
    q6, d6 = hits[5], None
    segs = [(p0, hits[0], "mask-M1")] + [(hits[i], hits[i + 1], "M%d-M%d" % (i + 1, i + 2)) for i in range(5)]
    p, d, _, _ = trace(M, *rays(M)[:2]); end = p + ((Z_IMG - p[:, 2]) / d[:, 2])[:, None] * d
    segs.append((hits[5], end, "M6-wafer"))
    for a, b, name in segs:
        for j in range(6):
            if ("M%d" % (j + 1)) in name: continue
            za, zb = a[:, 2], b[:, 2]
            if not ((np.minimum(za, zb) < zv[j]) & (np.maximum(za, zb) > zv[j])).all(): continue
            y = a[:, 1] + (zv[j] - za) / (zb - za) * (b[:, 1] - a[:, 1])
            gap = max(y.min() - used[j][1], used[j][0] - y.max())
            if gap < worst[0]: worst = (gap, "%s beam passing M%d" % (name, j + 1))
    return worst

if __name__ == "__main__":
    M0 = P["mirrors"]
    print("target image-side NA %.2f (object-side %.4f)" % (NA_IMG, NAO))
    hits, p, d = report("start (patent shapes) ", M0)
    g, where = clearance(M0, hits, p); print("   smallest meridional clearance: %.1f mm (%s)" % (g, where))
    sol = least_squares(resid, np.zeros(42), args=(M0,), x_scale='jac', diff_step=1e-5, xtol=1e-14, ftol=1e-12, gtol=1e-14, max_nfev=400, verbose=0)
    M1 = build(sol.x, M0)
    hits, p, d = report("after re-optimisation ", M1)
    g, where = clearance(M1, hits, p); print("   smallest meridional clearance: %.1f mm (%s)" % (g, where))
    print("   optimiser: %s; evaluations %d; largest shape change: radius %.3f%%" % (sol.message[:40], sol.nfev, 100 * max(abs(M1[i]["R"] / M0[i]["R"] - 1) for i in range(6))))
    out = dict(P); out["mirrors"] = M1; out["NA_image"] = NA_IMG; out["NA_object"] = NAO
    out["source"] = "DERIVED by blueprint/optics/design033.py from US 6,033,079 embodiment 1: mirror shapes re-optimised for NA %.2f, spacings unchanged. This dossier's own design; not from any patent; not checked for manufacturability." % NA_IMG
    json.dump(out, open(HERE + '/hudyma_reopt_na%03d.json' % round(NA_IMG * 100), 'w'), indent=1)
