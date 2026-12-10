#!/usr/bin/env python3
"""Chapter 2, chain 6 run 8 (ledger E36): THE DRAFTER'S RERUNS OF TWO MAJOR FINDINGS OF THE EIGHTH REFEREE PASS.

Finding 3. pair17.py placed a 'coarse feature' by the local slope of the wavefront at the poles (two beams 0.04 of the pupil apart).
The referee said that is the image's fundamental, not where the feature's printed EDGES are. Here the edges are found: a clear slot
(675 nm and 135 nm wide, in a period of 1350 nm) is imaged through the same mirror maps, every diffraction order that enters the pupil
carrying the wavefront error at its own place in the pupil, intensities added over the source points; each edge is where the image
crosses the level it crosses at the nominal edge with perfect optics; the feature sits midway between its two edges.
Compared, machine for machine, with the slope model and with 17 nm lines (the two-beam formula of pair17.py, checked there against
the image model). The source is every sixth point of each pole, mirrored (the same subset for all three models).

Finding 1. The claimed pair prints 17 nm lines over contacts at a pitch of 54 nm, both with the lines' dipole. Here the contacts'
image is computed (thin mask, perfect optics, in focus): steepness (NILS, on the 27 nm opening) along the pole axis and across it.

Run: python3 edge17.py   (about ten minutes). Writes edge17.results.json."""
import sys, os, math, json, hashlib, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); D17 = HERE + '/direct17.py'
NA, LAM = 0.25, 13.5; PER = 1350.0; DC = LAM / (PER * NA); DF = LAM / (34.0 * NA); WIDTHS = (675.0, 135.0); NMAX = 50; STEP = 6
ORD = np.arange(-NMAX, NMAX + 1)
def amp(w): return (w / PER) * np.sinc(ORD * w / PER)                 # orders of a clear slot of width w in a period PER
XG = np.linspace(-12.0, 12.0, 481)
def edges_setup(w):
    xs = np.concatenate([-w / 2 + XG, w / 2 + XG]); return xs, np.exp(2j * np.pi * np.outer(ORD, xs) / PER)
def image(Wsn, inp, a, E):
    """Wsn[s, n]: wavefront error (nm) at the pupil point of order n for source point s; inp: inside the pupil. Returns I(x)."""
    C = np.where(inp, a * np.exp(2j * np.pi * Wsn / LAM), 0.0); A = C @ E; return (np.abs(A) ** 2).mean(0)
def centre(I, thr):
    """Mid-point shift of the two edges (nm): left edge rising, right edge falling through thr."""
    n = len(XG); l = np.interp(thr, I[:n], XG); r = np.interp(thr, I[n:][::-1], XG[::-1]); return 0.5 * (l + r)
def zern(n, x, y):
    r = np.hypot(x, y); t = np.arctan2(y, x); return math.sqrt(8) * ((3 * r ** 3 - 2 * r) * np.cos(t) if n == 8 else r ** 3 * np.cos(3 * t))
def contacts(sx, sy, pitch=54.0, cd=27.0, flare=0.0):
    """Thin-mask image of a square array of clear openings; returns NILS along x (the pole axis) and along y, on the opening's width."""
    d = LAM / (pitch * NA); o = np.arange(-3, 4); a1 = (cd / pitch) * np.sinc(o * cd / pitch)
    def I(x, y):
        tot = 0.0
        for s_x, s_y in zip(sx, sy):
            A = 0j
            for m, am in zip(o, a1):
                for n, an in zip(o, a1):
                    if (s_x + m * d) ** 2 + (s_y + n * d) ** 2 <= 1.0: A += am * an * np.exp(2j * np.pi * (m * x + n * y) / pitch)
            tot += abs(A) ** 2
        return tot / len(sx)
    mean = np.mean([[I(x, y) for x in np.linspace(0, pitch, 13)[:-1]] for y in np.linspace(0, pitch, 13)[:-1]]); h = 0.05
    f = lambda x, y: (1 - flare) * I(x, y) + flare * mean
    nx = cd * abs(f(cd / 2 + h, 0) - f(cd / 2 - h, 0)) / (2 * h) / f(cd / 2, 0); ny = cd * abs(f(0, cd / 2 + h) - f(0, cd / 2 - h)) / (2 * h) / f(0, cd / 2)
    return float(nx), float(ny), float(f(0, 0) / mean)
if __name__ == "__main__":
    t0 = time.time(); RES = {}; ok = True
    _src = open(D17).read(); ns = {'__file__': D17, '__name__': 'direct17_setup'}; exec(compile(_src[:_src.index("\nR={}")], D17, 'exec'), ns)
    geo, rad, rap, XS, PHI, pm, sg, rotm, basis, allh, cen, Ap, Pinv, SX, SY = (ns[k] for k in ("geo", "rad", "rap", "XS", "PHI", "pm", "sg", "rotm", "basis", "allh", "cen", "Ap", "Pinv", "sx", "sy"))
    # --- finding 1: contacts under the lines' dipole ---
    print("FINDING 1. Contacts at a pitch of 54 nm (27 nm openings) under the dipole of the 17 nm lines; thin mask, perfect optics, in focus")
    RES["contacts"] = {}
    for fl in (0.0, 0.05):
        nx, ny, pk = contacts(SX, SY, flare=fl); RES["contacts"]["flare_%d" % round(100 * fl)] = dict(along_pole_axis=round(nx, 2), across=round(ny, 2))
        print("   flare %.0f%%: steepness %.2f along the pole axis, %.2f across it (the design's bar for 17 nm lines is 2.0 with every allowance on)" % (100 * fl, nx, ny))
    q = np.hypot(np.abs(SX), np.abs(SY)); nxq, nyq, _ = contacts(np.concatenate([SX, SY]), np.concatenate([SY, SX]))
    RES["contacts"]["four_poles"] = dict(along=round(nxq, 2), across=round(nyq, 2)); print("   for comparison, the same poles added on the other axis as well (a four-pole setting the heaters do not cover): %.2f / %.2f" % (nxq, nyq))
    # --- finding 3: edges of a coarse feature ---
    pos = np.where(SX > 0)[0][::STEP]; sxs = np.concatenate([SX[pos], -SX[pos]]); sys_ = np.concatenate([SY[pos], SY[pos]]); NS = len(sxs)
    PX = sxs[:, None] + ORD[None, :] * DC; PY = np.repeat(sys_[:, None], len(ORD), 1); INP = PX ** 2 + PY ** 2 <= 1.0
    sgn = np.sign(sxs); FX = sxs - sgn * DF                                  # the second beam of 17 nm lines
    print("\nFINDING 3. %d source points (every %dth of each pole, mirrored); %d pupil points inside the aperture for the coarse feature" % (NS, STEP, INP.sum()))
    SET = {w: edges_setup(w) for w in WIDTHS}; A_ = {w: amp(w) for w in WIDTHS}; THR = {}
    for w in WIDTHS:
        I0 = image(np.zeros(PX.shape), INP, A_[w], SET[w][1]); n = len(XG); THR[w] = float(I0[n // 2]); assert abs(I0[n // 2] - I0[n + n // 2]) < 1e-12
    def models(Wf):
        """Wf(px, py) -> wavefront nm. Returns placement of: 17 nm lines; coarse by slope; coarse by edges (each width)."""
        W0 = Wf(sxs, sys_); fine = float(np.mean(-(sgn * (W0 - Wf(FX, sys_))) / (DF * NA)))
        Wsn = Wf(PX.ravel(), PY.ravel()).reshape(PX.shape); i0 = NMAX
        slope = float(np.mean(np.where(sgn > 0, -(Wsn[:, i0] - Wsn[:, i0 - 1]), -(Wsn[:, i0 + 1] - Wsn[:, i0])) / (DC * NA)))
        return fine, slope, [centre(image(Wsn, INP, A_[w], SET[w][1]), THR[w]) for w in WIDTHS]
    print("VALIDATION")
    f_, s_, e_ = models(lambda x, y: 0.5 * 2 * x); t1 = all(abs(v + 4.0) < 0.01 for v in [f_, s_] + e_); ok &= t1
    print("1. half a nanometre of wavefront tilt moves every model by -4 nm (2/NA per nm): lines %.3f, slope %.3f, edges %s -> %s" % (f_, s_, " / ".join("%.3f" % v for v in e_), "PASS" if t1 else "FAIL"))
    RES["per_nm"] = {}
    for nm_, z in (("coma", 8), ("trefoil", 10)):
        f_, s_, e_ = models(lambda x, y: 0.05 * zern(z, x, y)); RES["per_nm"][nm_] = dict(lines=round(abs(f_) / 0.05, 2), slope=round(abs(s_) / 0.05, 2), edges=[round(abs(v) / 0.05, 2) for v in e_])
        print("2. %s, nm of placement per nm: 17 nm lines %.2f; coarse feature by slope %.2f; by its edges %.2f (675 nm slot), %.2f (135 nm slot)" % (nm_, abs(f_) / 0.05, abs(s_) / 0.05, abs(e_[0]) / 0.05, abs(e_[1]) / 0.05))
    # maps from pupil to mirrors, for every field point
    MAP = []
    for m, p in enumerate(PHI):
        u = pm @ rotm(p).T; px, py = sg * u[:, 1], u[:, 0]; B = basis(px, py); row = []
        for i in range(6):
            c = np.linalg.lstsq(B, geo[m][1][i], rcond=None)[0]; row.append((basis(sxs, sys_) @ c, basis(FX, sys_) @ c, basis(PX[INP], PY[INP]) @ c))
        MAP.append(row)
    def run(beta, n, seed=21, fmax=1.25, fminfac=8.0):
        rs = np.random.default_rng(seed); out = np.zeros((2 + len(WIDTHS), n, 9)); i0 = NMAX
        for t in range(n):
            W0 = np.zeros((9, NS)); WF = np.zeros((9, NS)); WP = np.zeros((9, int(INP.sum())))
            for i in range(6):
                f = np.exp(rs.uniform(math.log(1 / (fminfac * rap[i])), math.log(fmax / rad[i]), 300)); an = rs.uniform(0, 2 * math.pi, 300); am = f ** ((2 - beta) / 2) * rs.normal(size=300); ph = rs.uniform(0, 2 * math.pi, 300)
                kx, ky = 2 * math.pi * f * np.cos(an), 2 * math.pi * f * np.sin(an)
                ev = lambda h: np.cos(np.outer(h[:, 0], kx) + np.outer(h[:, 1], ky) + ph) @ am
                w = ev(allh[i]); co = Pinv[i] @ w; res = w - Ap[i] @ co; sc = 0.08 / math.sqrt((res ** 2).mean())
                def W(h): return sc * (ev(h) - np.stack([np.ones(len(h)), h[:, 0] - cen[i][0], h[:, 1] - cen[i][1], ((h - cen[i]) ** 2).sum(1)], 1) @ co)
                for m in range(9):
                    a, b, c = MAP[m][i]; W0[m] += W(a); WF[m] += W(b); WP[m] += W(c)
            for m in range(9):
                Wsn = np.zeros(PX.shape); Wsn[INP] = WP[m]
                out[0, t, m] = np.mean(-(sgn * (W0[m] - WF[m])) / (DF * NA))
                out[1, t, m] = np.mean(np.where(sgn > 0, -(Wsn[:, i0] - Wsn[:, i0 - 1]), -(Wsn[:, i0 + 1] - Wsn[:, i0])) / (DC * NA))
                for q_, w_ in enumerate(WIDTHS): out[2 + q_, t, m] = centre(image(Wsn, INP, A_[w_], SET[w_][1]), THR[w_])
        return out
    sd = lambda v: float(np.sqrt(np.mean(np.array(v) ** 2))); fit = lambda e, o: np.array([r - np.polyval(np.polyfit(XS, r, o), XS) for r in e])
    P17 = json.load(open(HERE + '/pair17.results.json')); names = ["17 nm lines", "coarse, by slope"] + ["coarse, by edges (%d nm slot)" % w for w in WIDTHS]
    for key, beta, n in (("f2", 2.0, 120), ("f3", 3.0, 80)):
        o = run(beta, n); R = dict(n=n)
        for q_, nm_ in enumerate(names):
            R[nm_] = dict(raw=round(sd(o[q_]), 4), lin=round(sd(fit(o[q_], 1)), 4), bow=round(sd(fit(o[q_], 2)), 4))
            if q_: d = o[0] - o[q_]; R["under 17 nm lines: " + nm_] = dict(raw=round(sd(d), 4), lin=round(sd(fit(d, 1)), 4), bow=round(sd(fit(d, 2)), 4))
        for q_ in (2, 3): R["edges over slope, " + names[q_]] = dict(ratio_rms=round(sd(fit(o[q_], 1)) / sd(fit(o[1], 1)), 3), correlation=round(float(np.corrcoef(fit(o[q_], 1).ravel(), fit(o[1], 1).ravel())[0, 1]), 3))
        RES[key] = R; pf = P17[key]
        print("\nspectrum 1/f^%d, %d machines (the first %d of pair17.py's), nm, 1 sigma along the strip after an offset and a rotation per layer (3 sigma in brackets):" % (beta, n, n))
        print("   17 nm lines alone %.3f (pair17.py, all source points, more machines: %.3f); coarse by slope alone %.3f (%.3f there)" % (R[names[0]]["lin"], pf["alone"]["17 nm lines"]["lin"], R[names[1]]["lin"], pf["alone"]["coarse feature"]["lin"]))
        for q_ in (1, 2, 3):
            u = R["under 17 nm lines: " + names[q_]]; print("   17 nm lines over a coarse feature, %-32s %.3f (%.2f); with a bow %.3f (%.2f)%s" % (names[q_][8:] + ":", u["lin"], 3 * u["lin"], u["bow"], 3 * u["bow"], "" if q_ == 1 else "; the feature alone moves %.2f of the slope model's figure, correlation %.2f" % (R["edges over slope, " + names[q_]]["ratio_rms"], R["edges over slope, " + names[q_]]["correlation"])))
        print("   (%.0f s so far)" % (time.time() - t0), flush=True)
    t2 = all(abs(RES[k][names[0]]["lin"] / P17[k]["alone"]["17 nm lines"]["lin"] - 1) < 0.15 and abs(RES[k][names[1]]["lin"] / P17[k]["alone"]["coarse feature"]["lin"] - 1) < 0.15 for k in ("f2", "f3")); ok &= t2
    print("\n3. the subset of source points and machines reproduces pair17.py's figures for lines and for the slope model within 15%% -> %s" % ("PASS" if t2 else "FAIL"))
    RES["validation_ok"] = bool(ok); RES["source_points"] = NS; RES["widths_nm"] = list(WIDTHS); RES["period_nm"] = PER
    RES["script_sha256"] = hashlib.sha256(open(__file__, 'rb').read()).hexdigest(); RES["direct17_sha256"] = hashlib.sha256(open(D17, 'rb').read()).hexdigest()
    json.dump(RES, open(HERE + '/edge17.results.json', 'w'), indent=1, sort_keys=True); print("validation: %s" % ("ALL PASS" if ok else "FAIL")); sys.exit(0 if ok else 1)
