#!/usr/bin/env python3
"""Chapter 2, imaging with everything in: both polarisations, the traced design's own wavefront, focus, flare, resist blur.

The mask comes from rcwa.py (rigorous, now TE and TM). The wavefront comes from the
independent ray tracer run on the 1 mm-ring prescription (ledger D7), fitted with
Zernike polynomials. Unpolarised light = the two polarisations added as intensities;
for TM the two beams' electric fields are not parallel at the wafer, so their
interference term is multiplied by the cosine of the angle between the beams.

Validation is printed first; nothing may quote this script unless every line says PASS."""
import sys, math
import numpy as np
HERE = __file__.rsplit('/', 1)[0] if '/' in __file__ else '.'
sys.path.insert(0, HERE + '/../optics')
import rcwa, focus
LAM = rcwa.LAM

# ---------------- Zernike polynomials (Noll numbering, orthonormal on the unit disc) ----------------
def noll(j):
    n = 0; j1 = j - 1
    while j1 > n: n += 1; j1 -= n
    m = (-1) ** j * ((n % 2) + 2 * int((j1 + ((n + 1) % 2)) / 2.0))
    return n, m
def zern(j, x, y):
    n, m = noll(j); a = abs(m); r = np.hypot(x, y); t = np.arctan2(y, x); R = np.zeros_like(r)
    for k in range((n - a) // 2 + 1):
        R = R + (-1) ** k * math.factorial(n - k) / (math.factorial(k) * math.factorial((n + a) // 2 - k) * math.factorial((n - a) // 2 - k)) * r ** (n - 2 * k)
    if m == 0: return math.sqrt(n + 1) * R
    return math.sqrt(2 * (n + 1)) * R * (np.cos(a * t) if m > 0 else np.sin(a * t))
def zsum(coef, j0=1):
    return lambda x, y: sum(c * zern(j0 + i, x, y) for i, c in enumerate(coef))

# ---------------- image ----------------
def setup(hp, NA, chief_deg, src, pols=("TE", "TM"), h=60.0):
    p = 2 * hp; d = LAM / (p * NA); sx, sy = np.asarray(src[0], float), np.asarray(src[1], float); out = []
    for pol in pols:
        cache = {}; A = np.zeros((3, len(sx)), complex)
        for i, x in enumerate(sx):
            key = round(float(x), 6)
            if key not in cache: cache[key] = rcwa.rigorous(math.sin(math.radians(chief_deg)) + x * NA / 4, 4 * p, h=h, pol=pol)
            A[0, i], A[1, i], A[2, i] = cache[key][0], cache[key][1], cache[key][-1]
        out.append((pol, A))
    return dict(p=p, d=d, NA=NA, sx=sx, sy=sy, pols=out, inp=np.hypot(sx + d, sy) <= 1.0, inm=np.hypot(sx - d, sy) <= 1.0)
def image(S, dz=0.0, wf=None, sign=1.0, flare=0.085, blur=0.0):
    """Contrast, steepness (NILS) and pattern position (nm). dz: focus error, nm. wf(x, y): wavefront error in nm over the
    unit pupil (x along the direction the pattern repeats in). blur: Gaussian sigma of the resist's blur, nm."""
    p, d, NA, sx, sy = S["p"], S["d"], S["NA"], S["sx"], S["sy"]
    def ph(x, y):
        r2 = np.clip(1 - NA * NA * (x * x + y * y), 0, None); f = 2 * math.pi / LAM * dz * np.sqrt(r2)
        return f + (sign * 2 * math.pi / LAM * wf(x, y) if wf is not None else 0.0)
    p0 = ph(sx, sy); pp = ph(sx + d, sy); pm = ph(sx - d, sy); Z = 0j; B = 0.0
    for pol, A in S["pols"]:
        gp = gm = 1.0
        if pol == "TM":
            t0 = np.arcsin(np.clip(NA * sx, -1, 1)); gp = np.cos(np.arcsin(np.clip(NA * (sx + d), -1, 1)) - t0); gm = np.cos(np.arcsin(np.clip(NA * (sx - d), -1, 1)) - t0)
        B += (np.abs(A[0]) ** 2).sum() + (np.abs(A[1][S["inp"]]) ** 2).sum() + (np.abs(A[2][S["inm"]]) ** 2).sum()
        Z += (np.conj(A[0]) * A[1] * np.exp(1j * (pp - p0)) * gp)[S["inp"]].sum() + (A[0] * np.conj(A[2]) * np.exp(-1j * (pm - p0)) * gm)[S["inm"]].sum()
    C = 2 * abs(Z) / B * (1 - flare) * math.exp(-2 * math.pi ** 2 * blur ** 2 / p ** 2)
    return C, math.pi * C, -math.atan2(Z.imag, Z.real) / (2 * math.pi) * p

# ---------------- the traced design's wavefront ----------------
def traced(y0, shift_image_mm=0.0, rings=10, spokes=24, nz=45):
    """Zernike fit (nm) of the wavefront of the 1 mm-ring prescription at object height y0, in the pupil coordinates the
    image code uses (x: along the plane of incidence at the mask, growing with the angle of incidence there)."""
    import tolerance_ring1mm as T
    rt = T.rt; rt._cache.clear(); z0 = rt.Z_IMG; rt.Z_IMG = z0 + shift_image_mm
    try:
        ch = rt.aim(y0, 0, 0); p, d, opl0, _ = rt.trace(y0, ch[0], ch[1]); Q = p + (rt.Z_IMG - p[2]) / d[2] * d; W = []; px = []; py = []
        NAo = rt.P["NA_object"]; sg = 1.0 if ch[1] > 0 else -1.0
        for k in range(rings):
            r = T.RSTOP * math.sqrt((k + 0.5) / rings)
            for j in range(spokes):
                th = 2 * math.pi * (j + 0.5 * (k % 2)) / spokes; lm = rt.aim(y0, r * math.cos(th), r * math.sin(th), guess=ch); q, dd, opl, _ = rt.trace(y0, lm[0], lm[1])
                W.append((opl + (Q - q) @ dd - (opl0 + (Q - p) @ d)) * 1e6); px.append(sg * (lm[1] - ch[1]) / NAo); py.append((lm[0] - ch[0]) / NAo)
        away = d[2] > 0                                         # True: the light travels towards +z at the wafer, so +shift moves the wafer away from the last mirror
    finally:
        rt.Z_IMG = z0
    px, py, W = np.array(px), np.array(py), np.array(W); G = np.stack([zern(j, px, py) for j in range(1, nz + 1)], 1)
    c = np.linalg.lstsq(G, W, rcond=None)[0]; res = W - G @ c
    return c, math.sqrt((res ** 2).mean()), float(np.hypot(px, py).max()), away, math.degrees(math.asin(abs(ch[1])))

def validate():
    ok = rcwa.validate(); rng = np.random.default_rng(1)
    print("VALIDATION of system.py")
    # a. Zernike set orthonormal
    g = np.linspace(-1, 1, 801); X, Y = np.meshgrid(g, g); m = np.hypot(X, Y) <= 1; Zs = np.stack([zern(j, X[m], Y[m]) for j in range(1, 38)]); gram = Zs @ Zs.T / m.sum()
    ta = np.abs(gram - np.eye(37)).max() < 0.02; print("a. 37 Zernike polynomials orthonormal on the disc: largest deviation %.3f -> %s" % (np.abs(gram - np.eye(37)).max(), "PASS" if ta else "FAIL")); ok &= ta
    # b. reduces to focus.py for TE, no wavefront
    hp, NA, ang = 17.0, 0.25, 4.0; src = rcwa.poles("20% poles", hp, NA); S1 = setup(hp, NA, ang, src, pols=("TE",)); worst = 0.0
    for dz in (-80.0, 0.0, 60.0):
        a = image(S1, dz); b = focus.image(rcwa.rigorous, hp, NA, ang, src, dz); worst = max(worst, abs(a[1] - b[1]), abs(a[2] - b[2]))
    tb = worst < 1e-9; print("b. TE only, no wavefront: differs from focus.py by at most %.1e -> %s" % (worst, "PASS" if tb else "FAIL")); ok &= tb
    # c. one source point, one wavefront: the pattern must move by p/(2 pi) x the phase difference between the two beams
    S0 = setup(hp, NA, ang, (np.array([-0.8]), np.array([0.1])), pols=("TE",)); co = rng.normal(size=33) * 0.05; wf = zsum(co, 5)
    sh = image(S0, wf=wf)[2] - image(S0)[2]; dW = wf(np.array([-0.8 + S0["d"]]), np.array([0.1]))[0] - wf(np.array([-0.8]), np.array([0.1]))[0]; ex = -dW / LAM * S0["p"]
    tc = abs(sh - ex) < 1e-9; print("c. single source point: pattern moves %.6f nm; -(wavefront difference between the two beams)/wavelength x pitch = %.6f nm -> %s" % (sh, ex, "PASS" if tc else "FAIL")); ok &= tc
    # d. the tracer's own defocus, through the fit and the pupil mapping, must reproduce focus.py
    c0, r0, rmax, away, chief = traced(120.0); dzt = 100.0
    c1, r1, _, _, _ = traced(120.0, shift_image_mm=dzt * 1e-6); dd = c1 - c0; dd[:3] = 0; wfd = zsum(dd, 1); S2 = setup(hp, NA, ang, src, pols=("TE",))
    res = {}
    for sgn in (1.0, -1.0):
        a = image(S2, wf=wfd, sign=sgn); res[sgn] = min(max(abs(a[1] - image(S2, dz=s_ * dzt)[1]), abs((a[2] - image(S2)[2]) - (image(S2, dz=s_ * dzt)[2] - image(S2)[2]))) for s_ in ((1.0,) if away else (-1.0,)))
    sgn = min(res, key=res.get); td = res[sgn] < 2e-3 and res[-sgn] > 5 * res[sgn] and r0 < 0.002 and abs(rmax - math.sqrt(1 - 0.5 / 10)) < 0.01 and abs(chief - ang) < 0.3
    print("d. ray tracer's image plane moved %.0f nm %s the last mirror -> fitted wavefront -> image: steepness and position agree with focus.py's %+.0f nm to %.1e with sign %+.0f (%.1e with the other sign); fit residual %.4f nm; pupil radius reached %.3f; chief ray at the mask %.2f deg -> %s" % (dzt, "away from" if away else "towards", dzt if away else -dzt, res[sgn], sgn, res[-sgn], r0, rmax, chief, "PASS" if td else "FAIL")); ok &= td
    # e. Monte Carlo against a closed form: for independent Zernike coefficients the variance of the pattern shift at one source point is known exactly
    xa, ya = np.array([-0.8]), np.array([0.1]); xb = xa + S0["d"]; sj = 0.1 / math.sqrt(33)
    exact = S0["p"] / LAM * math.sqrt(sum((sj * (zern(j, xb, ya)[0] - zern(j, xa, ya)[0])) ** 2 for j in range(5, 38)))
    base = image(S0)[2]; mc = np.std([image(S0, wf=zsum(rng.normal(size=33) * sj, 5))[2] - base for _ in range(4000)])
    te = abs(mc / exact - 1) < 0.05; print("e. random wavefronts of 0.1 nm, one source point: pattern shift scatter %.4f nm by trial, %.4f nm by formula -> %s" % (mc, exact, "PASS" if te else "FAIL")); ok &= te
    return ok, sgn

if __name__ == "__main__":
    ok, SGN = validate(); print("ALL PASS" if ok else "VALIDATION FAILED - do not use")
    if ok:
        hp, NA, ang = 17.0, 0.25, 4.0; rng = np.random.default_rng(7)
        print("\n1. POLARISATION, in focus, perfect optics, 17 nm lines, mask at 4 deg (steepness; pattern position nm)")
        SS = {}
        for kind in ("matched poles", "20% poles"):
            src = rcwa.poles(kind, hp, NA); te = image(setup(hp, NA, ang, src, ("TE",))); tm = image(setup(hp, NA, ang, src, ("TM",))); SS[kind] = setup(hp, NA, ang, src); un = image(SS[kind])
            print("   %-13s TE %.2f, %+.2f | TM %.2f, %+.2f | unpolarised %.2f, %+.2f  (TE alone overstates by %.1f%%)" % (kind, te[1], te[2], tm[1], tm[2], un[1], un[2], 100 * (te[1] / un[1] - 1)))
        print("\n2. THE DESIGN'S OWN WAVEFRONT (1 mm-ring prescription), unpolarised")
        WF = {}
        for y0 in (118.0, 119.0, 120.0, 121.0, 122.0):
            c, r, _, _, _ = traced(y0); c = c.copy(); c[:3] = 0; WF[y0] = c
            print("   object height %.0f mm: wavefront %.3f nm RMS (focus term %+.3f, astigmatism %.3f, coma %.3f, spherical %+.3f, the rest %.3f)" % (y0, math.sqrt((c ** 2).sum()), c[3], math.hypot(c[4], c[5]), math.hypot(c[6], c[7]), c[10], math.sqrt((c[8:10] ** 2).sum() + (c[11:] ** 2).sum())))
        dzs = np.arange(-300, 301, 10.0); win = {}; WN = {}
        for kind in ("matched poles", "20% poles"):
            S = SS[kind]; ideal = [image(S, dz)[1] for dz in dzs]; rows = {}
            for y0 in WF:
                wf = zsum(WF[y0], 1); rows[y0] = [image(S, dz, wf=wf, sign=SGN) for dz in dzs]
            worstN = np.min([[r[1] for r in rows[y]] for y in rows], 0); WN[kind] = worstN; pos = np.array([[r[2] for r in rows[y]] for y in rows]); i0 = int(np.argmax(worstN))
            for bar in (2.0, 1.8):
                good = dzs[worstN >= bar]; gi = dzs[np.array(ideal) >= bar]; win[(kind, bar)] = (good.min(), good.max()) if len(good) else None
                print("   %-13s steepness at every field height >= %.1f: %s (perfect optics: %s)" % (kind, bar, ("%+.0f to %+.0f nm, %d nm wide" % (good.min(), good.max(), good.max() - good.min())) if len(good) else "nowhere", ("%d nm wide" % (gi.max() - gi.min())) if len(gi) else "nowhere"))
            j0 = int(np.argmin(np.abs(dzs - dzs[i0]))); p0 = image(S, dzs[i0])[2]
            print("                 at best focus (%+.0f nm): steepness %.2f (perfect optics %.2f); pattern position across the five field heights %s nm relative to perfect optics" % (dzs[i0], worstN[i0], max(ideal), " ".join("%+.3f" % (pos[k, i0] - p0) for k in range(len(WF)))))
        print("\n3. RESIST BLUR (an assumption, not a design value): steepness of 17 nm lines is multiplied by exp(-2 pi^2 sigma^2 / pitch^2)")
        print("   " + "; ".join("sigma %.0f nm: x%.3f" % (s, math.exp(-2 * math.pi ** 2 * s * s / 34.0 ** 2)) for s in (2, 3, 4, 5)))
        for kind in WN:
            out = []
            for sg in (2.0, 3.0):
                f = math.exp(-2 * math.pi ** 2 * sg * sg / 34.0 ** 2); good = dzs[WN[kind] * f >= 2.0]; g18 = dzs[WN[kind] * f >= 1.8]
                out.append("sigma %.0f nm: in focus %.2f, above 2.0 over %s, above 1.8 over %s" % (sg, WN[kind].max() * f, ("%d nm" % (good.max() - good.min())) if len(good) else "nothing", ("%d nm" % (g18.max() - g18.min())) if len(g18) else "nothing"))
            print("   %-13s with the design's wavefront, unpolarised: " % kind + "; ".join(out))
        print("\n4. HOW MUCH WAVEFRONT ERROR THE IMAGE TOLERATES: random wavefronts (33 Zernike terms from astigmatism up, equal weights), 400 trials each, unpolarised, in focus")
        for kind in ("matched poles", "20% poles"):
            S = SS[kind]; b = image(S); line = []
            for w in (0.1, 0.2, 0.3, 0.5):
                tr = [image(S, wf=zsum(c / math.sqrt((c ** 2).sum()) * w, 5)) for c in rng.normal(size=(400, 33))]
                line.append("%.1f nm: shift %.3f nm (1 sigma), steepness %.2f on average, %.2f at worst" % (w, np.std([t[2] - b[2] for t in tr]), np.mean([t[1] for t in tr]), np.min([t[1] for t in tr])))
            print("   %-13s " % kind + "; ".join(line))
