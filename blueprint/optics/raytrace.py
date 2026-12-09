#!/usr/bin/env python3
"""Independent sequential ray trace of a published six-mirror EUV ring-field design.

Reads a prescription (rotationally symmetric even aspheres on a common axis),
traces real rays from mask to wafer, and reports: stop radius, magnification,
RMS wavefront error per field point, mirror footprints, and the sensitivity of
image position to small tilts and shifts of each mirror.

Convention (as in the patent's lens listing): all surfaces share the global z
axis; a thickness is the signed z distance to the next vertex; a radius is
positive when the centre of curvature lies at larger z. Sag:
  z = c u / (1 + sqrt(1 - (1+K) c^2 u)) + A u^2 + B u^3 + C u^4 + D u^5 + E u^6,  u = x^2 + y^2.
No optical-design software is used. Run: python3 raytrace.py [prescription.json]
"""
import json, sys, math
import numpy as np

P = json.load(open(sys.argv[1] if len(sys.argv) > 1 else __file__.rsplit('/', 1)[0] + '/hudyma_us6033079_emb1.json'))
LAM = P["wavelength_nm"] * 1e-6          # mm
M = P["mirrors"]
zv, z = [], P["object_to_M1"]
for m in M:
    zv.append(z); z += m["t"]
Z_IMG = z
STOP = P.get("stop_index", 1)        # index of the mirror that carries the aperture stop (M2 in the six-mirror designs)

def sag(m, u):
    c = 1.0 / m["R"]; s = math.sqrt(1 - (1 + m["K"]) * c * c * u)
    F = m.get("F", 0.0); G = m.get("G", 0.0)   # optional 14th- and 16th-order terms
    return (c * u / (1 + s) + m["A"] * u**2 + m["B"] * u**3 + m["C"] * u**4 + m["D"] * u**5 + m["E"] * u**6 + F * u**7 + G * u**8,
            c / (2 * s) + 2 * m["A"] * u + 3 * m["B"] * u**2 + 4 * m["C"] * u**3 + 5 * m["D"] * u**4 + 6 * m["E"] * u**5 + 7 * F * u**6 + 8 * G * u**7)

def rot(a):                               # rotation about x by angle a
    c, s = math.cos(a), math.sin(a)
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])

def roty(b):                              # rotation about y by angle b
    c, s = math.cos(b), math.sin(b)
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])

def hit(i, p, d, pert):
    """Intersect and reflect at mirror i. pert[i] = (tilt_x rad, dy mm, dz mm), or with the two
    out-of-plane freedoms (tilt_x, dy, dz, tilt_y rad, dx mm). A three-number entry behaves exactly as before."""
    m = M[i]; pr = pert.get(i, (0.0, 0.0, 0.0)); a, dy, dz = pr[0], pr[1], pr[2]
    b, dx = (pr[3], pr[4]) if len(pr) > 3 else (0.0, 0.0)
    v = np.array([dx, dy, zv[i] + dz]); R = rot(a) if b == 0.0 else rot(a) @ roty(b)
    pl, dl = R.T @ (p - v), R.T @ d
    t = -pl[2] / dl[2]
    for _ in range(50):
        q = pl + t * dl; u = q[0]**2 + q[1]**2
        s, s1 = sag(m, u)
        F = q[2] - s; dF = dl[2] - 2 * s1 * (q[0] * dl[0] + q[1] * dl[1])
        dt = F / dF; t -= dt
        if abs(dt) < 1e-13: break
    q = pl + t * dl; u = q[0]**2 + q[1]**2; _, s1 = sag(m, u)
    n = np.array([-2 * s1 * q[0], -2 * s1 * q[1], 1.0]); n /= np.linalg.norm(n)
    dr = dl - 2 * (dl @ n) * n
    return v + R @ q, R @ dr, t, q

def trace(y0, l, mm, pert={}, x0=0.0):
    p = np.array([x0, y0, 0.0]); d = np.array([l, mm, math.sqrt(1 - l * l - mm * mm)])
    opl, hits = 0.0, []
    for i in range(len(M)):
        p, d, t, q = hit(i, p, d, pert); opl += abs(t); hits.append(q)
    return p, d, opl, hits

def aim(y0, tx, ty, pert={}, x0=0.0, guess=None):
    """Find the direction from the object point that lands on the stop mirror at (tx, ty)."""
    lm = np.array(guess if guess is not None else [-x0 / zv[0] * 0.0, -y0 / (zv[0] + 630) * 0.0])
    for _ in range(12):
        f = lambda v: np.array(trace(y0, v[0], v[1], pert, x0)[3][STOP][:2]) - np.array([tx, ty])
        f0 = f(lm); h = 1e-7
        J = np.column_stack([(f(lm + [h, 0]) - f0) / h, (f(lm + [0, h]) - f0) / h])
        step = np.linalg.solve(J, f0); lm = lm - step
        if np.abs(step).max() < 1e-15: break
    return lm

def wavefront(y0, rstop, pert={}, x0=0.0, rings=6, spokes=16, defocus=False, rin=0.0):
    chief = aim(y0, 0, 0, pert, x0)
    p, d, opl0, _ = trace(y0, chief[0], chief[1], pert, x0)
    Q = p + (Z_IMG - p[2]) / d[2] * d
    rows, W = [], []
    for k in range(rings):
        r = math.sqrt(rin * rin + (rstop * rstop - rin * rin) * (k + 0.5) / rings)   # rin > 0: annular (obscured) pupil
        for j in range(spokes):
            th = 2 * math.pi * (j + 0.5 * (k % 2)) / spokes
            lm = aim(y0, r * math.cos(th), r * math.sin(th), pert, x0, guess=chief)
            p, d, opl, _ = trace(y0, lm[0], lm[1], pert, x0)
            W.append(opl + (Q - p) @ d - (opl0 + (Q - p0(y0, chief, pert, x0)[0]) @ p0(y0, chief, pert, x0)[1]))
            rows.append([1.0, d[0], d[1]] + ([d[2]] if defocus else []))
    A, W = np.array(rows), np.array(W)
    res = W - A @ np.linalg.lstsq(A, W, rcond=None)[0]
    return math.sqrt((res**2).mean()), Q

_cache = {}
def p0(y0, chief, pert, x0):
    key = (y0, x0, tuple(sorted(pert.items())))
    if key not in _cache:
        p, d, _, _ = trace(y0, chief[0], chief[1], pert, x0); _cache[key] = (p, d)
    return _cache[key]

if __name__ == "__main__":
    yc = P["object_heights_mm"][1]
    chief = aim(yc, 0, 0)
    rstop = abs(trace(yc, chief[0] + P["NA_object"], chief[1])[3][1][0])
    print("track length mask->wafer: %.3f mm; stop radius on M2: %.2f mm" % (Z_IMG, rstop))
    print("field  mag        chief-ray image y (mm)   telecentricity (mrad)   RMS WFE nm (waves)   with focus removed")
    for y0 in P["object_heights_mm"]:
        w, Q = wavefront(y0, rstop); wf, _ = wavefront(y0, rstop, defocus=True)
        c = aim(y0, 0, 0); d = trace(y0, c[0], c[1])[1]
        print("%6.1f %9.6f %12.6f %24.3f %14.3f (%.4f) %12.3f (%.4f)" % (y0, Q[1] / y0, Q[1], 1e3 * math.atan2(d[1], d[2]), w * 1e6, w / LAM, wf * 1e6, wf / LAM))
    # NA check at the image
    c = aim(yc, 0, 0); dch = trace(yc, c[0], c[1])[1]
    lm = aim(yc, rstop, 0, guess=c); dm = trace(yc, lm[0], lm[1])[1]
    print("image-side NA from the marginal ray: %.4f" % math.sin(math.acos(min(1.0, dch @ dm))))
    # footprints over the arc (chord 26 mm at the wafer = 104 mm at the mask)
    print("mirror  footprint centre height (mm)   beam diameter (mm)   used radial zone (mm)   parent diameter (mm)")
    half = math.asin(52.0 / yc)
    for i, m in enumerate(M):
        hs = []
        for y0 in P["object_heights_mm"]:
            cc = aim(y0, 0, 0)
            for th in np.linspace(0, 2 * math.pi, 12, endpoint=False):
                lm = aim(y0, rstop * math.cos(th), rstop * math.sin(th), guess=cc)
                q = trace(y0, lm[0], lm[1])[3][i]; hs.append(q)
        hs = np.array(hs); rr = np.hypot(hs[:, 0], hs[:, 1])
        cen = trace(yc, chief[0], chief[1])[3][i][1]
        print("%-6s %18.1f %24.1f %15.1f - %-8.1f %12.0f" % (m["name"], cen, hs[:, 1].max() - hs[:, 1].min(), rr.min(), rr.max(), 2 * rr.max()))
    # sensitivities of image position to each mirror
    _, Q0 = wavefront(yc, rstop, rings=1, spokes=4)
    print("mirror  image shift per nrad of tilt (nm)   per nm of sideways shift (nm)   per nm along the axis (nm)")
    out = {}
    for i, m in enumerate(M):
        s = []
        for pert in [(1e-7, 0, 0), (0, 1e-4, 0), (0, 0, 1e-4)]:
            _cache.clear(); c = aim(yc, 0, 0, {i: pert}); p, d, _, _ = trace(yc, c[0], c[1], {i: pert})
            Q = p + (Z_IMG - p[2]) / d[2] * d; s.append((Q[1] - Q0[1]) * 1e6)
        out[m["name"]] = (s[0] / 100.0, s[1] / 100.0, s[2] / 100.0)
        print("%-6s %22.3f %32.3f %28.3f" % (m["name"], *out[m["name"]]))
    share = 0.9 / math.sqrt(10)
    worst = max(abs(v[0]) for v in out.values())
    print("worst tilt sensitivity %.3f nm/nrad -> a %.3f nm share allows %.3f nrad on that mirror (equivalent lever arm %.2f m)" % (worst, share, share / worst, worst / 2))
