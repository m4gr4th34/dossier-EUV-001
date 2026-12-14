#!/usr/bin/env python3
"""Chapter 3, chain 11 run 1: THE FIRST GATE - can 13 nm lines be printed with the optics in hand?

The requirement was fixed BEFORE this script was run (ledger Y4): lines of 13 nm (26 nm pitch) must image with a steepness (the
normalised slope of the image at the line's edge) of at least 2.0 at every field height over a focus range of 100 nm, with every
allowance on at once. 100 nm is Chapter 2's 140 nm scaled by the square of the apertures (0.25 / 0.30).

The optics in hand: the six-mirror design of US 7,375,798, Table 14, as recovered and traced by this dossier (ledger D3, D4):
aperture 0.2965 at the wafer, mask lit at 9.3 degrees, its own wavefront error 0.21-0.25 nm. No model is edited. This script
 - traces that design with optics/raytrace.py and fits its wavefront at five field heights in the image code's pupil coordinates
   (the same construction as imaging/system.py's traced(), which is tied to the other design);
 - runs imaging/margin17.py's routine (rigorous mask of rcwa.py in both polarisations, random lens errors of 0.21 nm on top of the
   design's own, flare 5%, resist blur 3 nm, jitter 0.2 nm, 100 trials) with the line width, aperture, mask angle and the mask
   mirror's period passed in - margin17 holds them as constants, so they are swapped in for the call and put back;
 - uses for the source a 'leaf': every source point from which both image-forming beams pass the pupil (poles20.py's construction).
It also asks: which line width does pass; what the absorber's height and the resist's blur change; what perfect optics of aperture
0.33 would give with the same mask and resist; the contact layer (contact17.py's thin-mask image); and whether Table 14 can simply
be opened to 0.33 (stop enlarged, nothing re-optimised: wavefront and the clearance between beams and mirrors).

CHECKS, printed first; nothing may quote this script unless every line says PASS:
 1 the traced wavefront: the fit's RMS at each field height, each at its own best focus, against the tracer's own wavefront
   routine on the same rays (a different code path), and that routine on ledger D3's rays against D3's 0.21-0.25 nm;
 2 ledger E12 reproduced through this path: one polarisation, 8.5% flare, poles of rcwa.py, aperture 0.30, 9.3 degrees, mask period
   1.0% and 1.5% thicker: 13 nm lines 1.84-1.90, 14.4 nm lines 2.31-2.33;
 3 an INDEPENDENT answer for the loss of contrast with focus: a scalar two-beam sum over the source points (no mask, no
   polarisation, no Zernike code) against the full routine at 50 nm, for the leaf at 13 and 14.4 nm;
 4 the leaf's share of the pupil against the area of two overlapping circles (a formula);
 5 the swap leaves margin17's constants as they were.
Run: python3 gate13.py (a few minutes). Writes gate13.results.json."""
import sys, os, math, json, hashlib, contextlib
sys.argv = sys.argv[:1]
HERE = os.path.dirname(os.path.abspath(__file__)); BP = os.path.normpath(HERE + '/../blueprint')
sys.path.insert(0, BP + '/imaging'); sys.path.insert(0, BP + '/optics')
import numpy as np
import rcwa, system as SY, margin17 as M, contact17 as CT
import raytrace as rt, trace_table14 as T
LAM = rcwa.LAM; FIELDS = (102.0, 103.0, 104.0, 105.0, 106.0); BAR = 2.0; NEED = 100.0
PRES = json.load(open(BP + '/optics/zeiss_us7375798_table14_recovered.json'))
def table14(stop_scale=1.0):
    T.setup(-12, -29); rt.M[:] = PRES["mirrors"]; rt._cache.clear(); return T.RSTOP * stop_scale
def rim(y0, rs):
    ch = rt.aim(y0, 0, 0); a = rt.aim(y0, rs, 0, guess=ch); b = rt.aim(y0, 0, rs, guess=ch); c = rt.aim(y0, 0, -rs, guess=ch)
    return ch, float(np.mean([math.hypot(*(v - ch)) for v in (a, b, c)]))
def traced14(y0, rs, shift=0.0, rings=10, spokes=24, nz=45):
    """Zernike fit (nm) of the design's wavefront at object height y0, in the image code's pupil coordinates (x along the plane of
    incidence at the mask, growing with the angle there) - the construction of system.py's traced()."""
    z0 = rt.Z_IMG; rt.Z_IMG = z0 + shift
    try: return _fit14(y0, rs, rings, spokes, nz)
    finally: rt.Z_IMG = z0
def _fit14(y0, rs, rings, spokes, nz):
    rt._cache.clear(); ch, nao = rim(y0, rs); p, d, opl0, _ = rt.trace(y0, ch[0], ch[1]); Q = p + (rt.Z_IMG - p[2]) / d[2] * d; W = []; px = []; py = []
    sg = 1.0 if ch[1] > 0 else -1.0
    for k in range(rings):
        r = rs * math.sqrt((k + 0.5) / rings)
        for j in range(spokes):
            th = 2 * math.pi * (j + 0.5 * (k % 2)) / spokes; lm = rt.aim(y0, r * math.cos(th), r * math.sin(th), guess=ch); q, dd, opl, _ = rt.trace(y0, lm[0], lm[1])
            W.append((opl + (Q - q) @ dd - (opl0 + (Q - p) @ d)) * 1e6); px.append(sg * (lm[1] - ch[1]) / nao); py.append((lm[0] - ch[0]) / nao)
    px, py, W = np.array(px), np.array(py), np.array(W); G = np.stack([SY.zern(j, px, py) for j in range(1, nz + 1)], 1)
    c = np.linalg.lstsq(G, W, rcond=None)[0]; res = W - G @ c
    lm = rt.aim(y0, rs, 0, guess=ch); dm = rt.trace(y0, lm[0], lm[1])[1]
    onrays = float(math.sqrt(((W - G[:, :4] @ c[:4]) ** 2).mean()))                      # RMS over the traced rays with piston, tilt and focus taken out: what the tracer's own routine reports
    return c, float(math.sqrt((res ** 2).mean())), math.degrees(math.asin(math.hypot(ch[0], ch[1]))), math.sin(math.acos(min(1.0, float(d @ dm)))), onrays
@contextlib.contextmanager
def machine(hp, NA, ang, scale):
    """margin17.py and system.py with another line width, aperture, mask angle and mask-mirror period; everything is put back."""
    old = (M.HP, M.NA, M.ANG, M.P, rcwa.rigorous); f = old[4]
    M.HP, M.NA, M.ANG, M.P = hp, NA, ang, 2 * hp
    rcwa.rigorous = lambda sin_i, p_mask, h=60.0, M=20, scale=scale, pol="TE": f(sin_i, p_mask, h=h, M=M, scale=scale, pol=pol)
    try: yield
    finally: M.HP, M.NA, M.ANG, M.P, rcwa.rigorous = old
N = 81; G_ = np.linspace(-1, 1, N); X, Y = np.meshgrid(G_, G_); RR = np.hypot(X, Y); TOT = int((RR <= 1).sum())
CAP = 0.205
def leaf(hp, NA, cap=CAP):
    """Every source point with both beams in the pupil; where that is more than a fifth of the pupil (wider lines), only the fifth
    nearest the position where the two beams sit symmetrically (poles20.py's ordering). Returns x, y, share used, D, share of the whole leaf."""
    D = LAM / (2 * hp * NA); ok = (RR <= 0.98) & (np.hypot(np.abs(X) - D, Y) <= 1.0); idx = np.argwhere(ok); whole = float(ok.sum()) / TOT
    key = np.abs(np.abs(X[ok]) - D / 2) + 1e-3 * np.abs(Y[ok]); order = np.argsort(key, kind='stable'); k = min(len(order), int(round(cap * TOT))); sel = idx[order[:k]]
    return X[sel[:, 0], sel[:, 1]], Y[sel[:, 0], sel[:, 1]], k / TOT, D, whole
def lens_share(D, r=0.98):
    """Two leaves, each the overlap of a circle of radius r (the source's edge) with a unit circle whose centre is D away, as a share
    of the pupil (the area of the lens between two circles)."""
    if D >= 1 + r: return 0.0
    a = r * r * math.acos((D * D + r * r - 1) / (2 * D * r)) + math.acos((D * D + 1 - r * r) / (2 * D)) - 0.5 * math.sqrt((-D + r + 1) * (D + r - 1) * (D - r + 1) * (D + r + 1))
    return 2 * a / math.pi
def thin(sx, sy, D, NA, dz):
    sg = np.sign(sx); x1 = sx - sg * D; ph = 2 * math.pi / LAM * dz * (np.sqrt(1 - NA ** 2 * (x1 ** 2 + sy ** 2)) - np.sqrt(1 - NA ** 2 * (sx ** 2 + sy ** 2))); return float(abs(np.mean(np.exp(1j * ph))))
def lines(hp, NA, ang, scale, design, h=60.0, blur=3.0, flare=0.05, rms=0.21, trials=100):
    with machine(hp, NA, ang, scale):
        sx, sy, fill, D, whole = leaf(hp, NA)
        S = M.basis(SY.setup(hp, NA, ang, (sx, sy), h=h)); b, w = M.case(S, design, rms=rms, flare=flare, blur=blur, jitter=0.2, trials=trials, seed=9)
        z = np.zeros(M.NZ); f0 = M.nils(S, z, [0.0], flare=0.0, blur=0.0)[0][0]; full = float(M.nils(S, z, [50.0], flare=0.0, blur=0.0)[0][0] / f0)
        return dict(half_pitch=hp, k1=round(hp * NA / LAM, 3), fill_percent=round(100 * fill, 1), whole_leaf_percent=round(100 * whole, 1), fill_by_formula=round(100 * lens_share(D), 1), points=int(len(sx)), contrast_perfect_in_focus=round(float(f0 / math.pi), 3),
                    in_focus=round(float(b), 2), range_mean=round(float(w[BAR][0])), range_p5=round(float(w[BAR][1])), range_worst=round(float(w[BAR][2])), range_p5_at_1p8=round(float(w[1.8][1])),
                    passes=bool(w[BAR][1] >= NEED), focus_check_50nm=dict(full=round(full, 4), two_beam=round(thin(sx, sy, D, NA, 50.0), 4)))
def contacts(NA, pitch):
    """contact17.py's thin-mask image for holes on a square grid, four round poles on the diagonals filling a fifth of the pupil."""
    old = (CT.NA, CT.PITCH, CT.CD, CT.D)
    CT.NA, CT.PITCH, CT.CD, CT.D = NA, pitch, pitch / 2, LAM / (pitch * NA)
    try:
        R = math.sqrt(0.20 / 4); c = CT.D / 2; x, y = CT.quad(R, c); a = CT.nils(CT.harmonics(x, y)); b = CT.nils(CT.harmonics(x, y, dz=50.0), blur=3.0, flare=0.05)
        return dict(pitch=pitch, k1=round(pitch / 2 * NA / LAM, 3), pole_centre=round(c, 3), pole_radius=round(R, 4), in_focus=[round(float(v), 2) for v in a], allowances_50nm=[round(float(v), 2) for v in b], passes=bool(min(b) >= BAR))
    finally: CT.NA, CT.PITCH, CT.CD, CT.D = old
def clearance(rs, fields=(102.0, 104.0, 106.0)):
    """Smallest meridional gap between a beam and a mirror it must miss (table14_tolerance.py's construction)."""
    rays = []
    for y in fields:
        c = rt.aim(y, 0, 0)
        for r, th in [(0, 0)] + [(1, t) for t in np.linspace(0, 2 * math.pi, 16, endpoint=False)]:
            lm = rt.aim(y, rs * r * math.cos(th), rs * r * math.sin(th), guess=c); p, dd, _, hits = rt.trace(y, lm[0], lm[1]); end = p + (rt.Z_IMG - p[2]) / dd[2] * dd
            rays.append([np.array([0.0, y, 0.0])] + [np.array(hh) + np.array([0.0, 0.0, rt.zv[i]]) for i, hh in enumerate(hits)] + [end])
    used = [(min(r[i + 1][1] for r in rays), max(r[i + 1][1] for r in rays)) for i in range(6)]; worst = 1e9
    for k in range(7):
        for j in range(6):
            if j + 1 in (k, k + 1): continue
            ys = [a[1] + (rt.zv[j] - a[2]) / (b[2] - a[2]) * (b[1] - a[1]) for a, b in ((r[k], r[k + 1]) for r in rays) if (a[2] - rt.zv[j]) * (b[2] - rt.zv[j]) < 0]
            if len(ys) < len(rays): continue
            worst = min(worst, max(min(ys) - used[j][1], used[j][0] - max(ys)))
    return float(worst)
def build():
    ok = True; chk = {}
    rs = table14(); f0 = [traced14(y0, rs) for y0 in FIELDS]; f1 = [traced14(y0, rs, shift=1e-3) for y0 in FIELDS]
    slope = float(np.mean([b[0][3] - a[0][3] for a, b in zip(f0, f1)])) / 1e-3; SHIFT = -float(np.mean([a[0][3] for a in f0])) / slope      # one wafer plane: the mean focus term of the five heights set to zero by moving the wafer
    fits = [traced14(y0, rs, shift=SHIFT) for y0 in FIELDS]; NAi = float(np.mean([f[3] for f in fits])); ANG = float(fits[2][2]); design = []
    for c, _, _, _, _ in fits:
        c = c.copy(); c[:3] = 0; design.append(c)
    mine = [float(math.sqrt((c[3:] ** 2).sum() + f[1] ** 2)) for c, f in zip(design, fits)]; own = [float(rt.wavefront(y0, rs, rings=6, spokes=16, defocus=True)[0] * 1e6) for y0 in FIELDS]; same = [float(rt.wavefront(y0, rs, rings=10, spokes=24, defocus=True)[0] * 1e6) for y0 in FIELDS]
    each = [traced14(y0, rs, shift=SHIFT - f[0][3] / slope) for y0, f in zip(FIELDS, fits)]                 # for the check only: every height at its own best focus, as the tracer's routine does
    noz4 = [f[4] for f in each]
    t1 = all(abs(a - b) / b < 0.05 for a, b in zip(noz4, same)) and all(0.20 <= v <= 0.26 for v in own)
    print("1. the design's wavefront at object heights 102-106 mm, each refocused, RMS over the traced rays: this fit %s nm; the tracer's own routine on the same 240 rays %s nm, and on the 96 rays of ledger D3 %s nm (D3: 0.21-0.25) -> %s" % (" ".join("%.3f" % v for v in noz4), " ".join("%.3f" % v for v in same), " ".join("%.3f" % v for v in own), "PASS" if t1 else "FAIL")); ok &= t1
    print("   wafer moved %.2f um from the tabulated plane; on that ONE plane, over the whole pupil (the fit carried to the rim), the five heights carry %s nm; aperture at the wafer %.4f; chief ray at the mask %.2f degrees" % (1e3 * SHIFT, " ".join("%.3f" % v for v in mine), NAi, ANG))
    chk["wavefront"] = dict(wafer_moved_um=round(1e3 * SHIFT, 2), fit_refocused=[round(v, 3) for v in noz4], tracer_same_rays=[round(v, 3) for v in same], tracer=[round(v, 3) for v in own], one_plane=[round(v, 3) for v in mine], aperture=round(NAi, 4), mask_angle_deg=round(ANG, 2))
    e12 = {}
    for sc in (1.010, 1.015):
        for hp in (13.0, 14.4):
            with machine(hp, 0.30, 9.3, sc):
                S = SY.setup(hp, 0.30, 9.3, rcwa.poles("matched poles", hp, 0.30), pols=("TE",)); a = SY.image(S)[1]
            b = rcwa.image(lambda s_, p_, sc=sc: rcwa.rigorous(s_, p_, scale=sc), hp, 0.30, 9.3, "matched poles")[1]; e12["%.3f/%.1f" % (sc, hp)] = (round(float(a), 3), round(float(b), 3))
    t2 = all(abs(a - b) < 1e-6 for a, b in e12.values()) and all(1.84 - 0.006 <= e12["%.3f/13.0" % sc][0] <= 1.90 + 0.006 and 2.31 - 0.006 <= e12["%.3f/14.4" % sc][0] <= 2.33 + 0.006 for sc in (1.010, 1.015))
    print("2. ledger E12 through this path (one polarisation, 8.5%% flare, aperture 0.30, 9.3 degrees): %s -> %s" % ("; ".join("period x%s nm lines %.2f (rcwa.py %.2f)" % (k, a, b) for k, (a, b) in e12.items()), "PASS" if t2 else "FAIL")); ok &= t2; chk["e12"] = e12
    SC = 1.012; main = {}
    for hp in (13.0, 13.5, 14.0, 14.4, 15.0, 16.0, 17.0, 18.0, 19.0, 20.0, 22.0): main["%.1f" % hp] = lines(hp, NAi, ANG, SC, design)
    fc = [(main[k]["focus_check_50nm"]["full"], main[k]["focus_check_50nm"]["two_beam"]) for k in ("13.0", "14.4")]; t3 = all(abs(a - b) / b < 0.02 for a, b in fc)
    print("3. contrast left at 50 nm of focus error, full routine / scalar two-beam sum: 13 nm lines %.4f / %.4f, 14.4 nm lines %.4f / %.4f -> %s" % (fc[0] + fc[1] + ("PASS" if t3 else "FAIL",))); ok &= t3
    ff = [(main[k]["whole_leaf_percent"], main[k]["fill_by_formula"]) for k in main]; t4 = all(abs(a - b) <= 1.0 for a, b in ff)
    print("4. the leaf's share of the pupil, counted on the grid / by the formula for two overlapping circles: %s -> %s" % ("; ".join("%.1f / %.1f%%" % v for v in ff), "PASS" if t4 else "FAIL")); ok &= t4
    t5 = (M.HP, M.NA, M.ANG, M.P) == (17.0, 0.25, 4.0, 34.0) and rcwa.rigorous.__name__ == "rigorous"
    print("5. margin17's constants after the calls: %s nm, %s, %s degrees -> %s" % (M.HP, M.NA, M.ANG, "PASS" if t5 else "FAIL")); ok &= t5
    print("ALL PASS" if ok else "CHECKS FAILED - do not use")
    if not ok: sys.exit(1)
    out = dict(validation_ok=bool(ok), checks=chk, bar=BAR, focus_range_needed_nm=NEED, aperture=round(NAi, 4), mask_angle_deg=round(ANG, 2), mask_period_scale=SC, lines=main)
    out["period"] = {("%.3f" % sc): {("%.1f" % hp): lines(hp, NAi, ANG, sc, design, trials=40) for hp in (13.0, 14.4)} for sc in (1.008, 1.016)}
    out["absorber"] = {("%d" % h): {("%.1f" % hp): lines(hp, NAi, ANG, SC, design, h=float(h), trials=40) for hp in (13.0, 14.4)} for h in (45, 50)}
    out["blur"] = {("%.1f" % bl): {("%.1f" % hp): lines(hp, NAi, ANG, SC, design, blur=bl, trials=40) for hp in (13.0, 14.4)} for bl in (2.0, 2.5)}
    out["design_only"] = {("%.1f" % hp): lines(hp, NAi, ANG, SC, design, rms=0.0) for hp in (13.0, 14.4)}
    flat = [np.zeros(M.NZ)]
    out["perfect_033_at_6deg"] = {("%.1f" % hp): lines(hp, 0.33, 6.0, 1.0, flat) for hp in (13.0, 14.4, 15.0, 16.0, 17.0, 18.0)}
    out["perfect_033_blur"] = {("%.1f" % bl): lines(13.0, 0.33, 6.0, 1.0, flat, blur=bl) for bl in (1.0, 1.5, 2.0, 2.5)}
    out["perfect_030_at_6deg"] = {("%.1f" % hp): lines(hp, NAi, 6.0, 1.0, flat) for hp in (13.0, 14.4)}
    out["perfect_030_at_9p3deg"] = {("%.1f" % hp): lines(hp, NAi, ANG, SC, flat) for hp in (13.0, 14.4, 17.0)}
    out["finest_passing"] = dict(table14=next((float(k) for k, v in main.items() if v["passes"]), None), perfect_033=next((float(k) for k, v in out["perfect_033_at_6deg"].items() if v["passes"]), None))
    out["contacts"] = {("%d" % p): contacts(NAi, float(p)) for p in (44, 48, 51, 54)}
    op = {}
    for target in (0.30, 0.33):
        k = target / NAi; rs2 = table14(k); w = [float(rt.wavefront(y0, rs2, rings=6, spokes=16, defocus=True)[0] * 1e6) for y0 in (102.0, 104.0, 106.0)]
        op["%.2f" % target] = dict(stop_scale=round(k, 4), aperture=round(float(traced14(104.0, rs2, rings=4, spokes=12)[3]), 4), wavefront_nm=[round(v, 2) for v in w], clearance_mm=round(clearance(rs2), 1))
    table14(); op["as_traced"] = dict(aperture=round(NAi, 4), wavefront_nm=[round(own[i], 2) for i in (0, 2, 4)], clearance_mm=round(clearance(rs), 1))
    out["opened"] = op; return out
if __name__ == "__main__":
    R = build(); L = R["lines"]
    print("\nLINES, every allowance on (design's own wavefront + 0.21 nm of random lens error, flare 5%%, blur 3 nm, jitter 0.2 nm), aperture %.4f, mask at %.2f degrees, mask period x%.3f, absorber 60 nm, leaf source. Bar %.1f over %.0f nm of focus (5th percentile of 100 trials)." % (R["aperture"], R["mask_angle_deg"], R["mask_period_scale"], BAR, NEED))
    for k, v in L.items(): print("   %s nm lines (k1 %.3f): source fills %.1f%% of the pupil; steepness in focus %.2f; focus range above the bar %d / %d / %d nm (mean / 5th percentile / worst); above 1.8: %d nm -> %s" % (k, v["k1"], v["fill_percent"], v["in_focus"], v["range_mean"], v["range_p5"], v["range_worst"], v["range_p5_at_1p8"], "PASSES" if v["passes"] else "FAILS"))
    for name, key in (("mask period", "period"), ("absorber height, nm", "absorber"), ("resist blur, nm", "blur")):
        for a, d in R[key].items(): print("   %s %s: %s" % (name, a, "; ".join("%s nm lines %.2f in focus, %d nm of focus" % (k, v["in_focus"], v["range_p5"]) for k, v in d.items())))
    print("   the design's own wavefront only: %s" % "; ".join("%s nm lines %.2f, %d nm" % (k, v["in_focus"], v["range_p5"]) for k, v in R["design_only"].items()))
    print("   PERFECT optics + 0.21 nm, aperture 0.33, mask at 6 degrees: %s" % "; ".join("%s nm lines (leaf %.1f%%) %.2f in focus, %d nm" % (k, v["fill_percent"], v["in_focus"], v["range_p5"]) for k, v in R["perfect_033_at_6deg"].items()))
    print("      the same, 13 nm lines, by resist blur: %s" % "; ".join("%s nm blur %.2f in focus, %d nm" % (k, v["in_focus"], v["range_p5"]) for k, v in R["perfect_033_blur"].items()))
    print("   PERFECT optics + 0.21 nm, aperture %.4f, mask at %.2f degrees: %s" % (R["aperture"], R["mask_angle_deg"], "; ".join("%s nm lines %.2f in focus, %d nm" % (k, v["in_focus"], v["range_p5"]) for k, v in R["perfect_030_at_9p3deg"].items())))
    print("   FINEST LINES THAT PASS: on the design in hand %s; with perfect optics of aperture 0.33 at 6 degrees %s (among the widths tried)" % tuple(("%.1f nm" % v) if v else "none tried" for v in (R["finest_passing"]["table14"], R["finest_passing"]["perfect_033"])))
    print("   PERFECT optics + 0.21 nm, aperture %.4f, mask at 6 degrees: %s" % (R["aperture"], "; ".join("%s nm lines %.2f in focus, %d nm" % (k, v["in_focus"], v["range_p5"]) for k, v in R["perfect_030_at_6deg"].items())))
    print("CONTACTS on a square grid (thin mask), four round poles filling a fifth: %s" % "; ".join("%s nm pitch (k1 %.3f): %.2f / %.2f in focus, %.2f / %.2f with flare, blur and 50 nm of focus -> %s" % (k, v["k1"], v["in_focus"][0], v["in_focus"][1], v["allowances_50nm"][0], v["allowances_50nm"][1], "passes" if v["passes"] else "fails") for k, v in R["contacts"].items()))
    print("OPENING TABLE 14 (stop enlarged, nothing re-optimised): %s" % "; ".join("%s: aperture %.4f, wavefront %s nm at 102 / 104 / 106 mm, clearance %.1f mm" % (k, v["aperture"], " / ".join("%.2f" % w for w in v["wavefront_nm"]), v["clearance_mm"]) for k, v in R["opened"].items()))
    R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest()
    json.dump(R, open(HERE + '/gate13.results.json', 'w'), indent=1, sort_keys=True); print("wrote gate13.results.json")
