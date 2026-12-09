#!/usr/bin/env python3
"""Chapter 2 rework: the image margin of the 17 nm design with EVERY allowance switched on at once.

Owns the focus/image budget. For each case it draws random lens errors of the budgeted size on top of the
traced design's own wavefront, applies flare, resist blur and stage jitter, and reports over how much focus
the steepness (NILS) of 17 nm lines stays above a bar at every field height: mean, 5th percentile and worst
of the trials. Unpolarised light, poles matched to the pattern, rigorous mask (rcwa.py).
Validation first: it must reproduce system.py exactly, and the published 130 nm case."""
import sys, math
DESIGN_ONLY = "--design" in sys.argv       # read now: a module imported later replaces sys.argv
import numpy as np
import rcwa, system as SY
LAM = rcwa.LAM; HP, NA, ANG = 17.0, 0.25, 4.0; P = 2 * HP
NZ = 45; RAND = slice(4, 37)                      # random lens errors: Zernike terms 5..37 (astigmatism upward)
def poles(n=81, wx=0.18, wy=0.30):
    g = np.linspace(-1, 1, n); X, Y = np.meshgrid(g, g); R = np.hypot(X, Y); c = LAM / (P * NA) / 2
    m = (np.abs(np.abs(X) - c) <= wx) & (R <= 0.98) & (np.abs(Y) <= wy); return X[m], Y[m], m.sum() / (R <= 1).sum()
def basis(S):
    sx, sy, d = S["sx"], S["sy"], S["d"]; out = []
    for x in (sx, sx + d, sx - d):
        ok = np.hypot(x, sy) <= 1.0; xx = np.where(ok, x, 0.0); yy = np.where(ok, sy, 0.0)
        out.append((np.stack([SY.zern(j, xx, yy) for j in range(1, NZ + 1)]), np.sqrt(np.clip(1 - NA * NA * (xx * xx + yy * yy), 0, None))))
    t0 = np.arcsin(NA * sx); gp = np.cos(np.arcsin(np.clip(NA * (sx + d), -1, 1)) - t0); gm = np.cos(np.arcsin(np.clip(NA * (sx - d), -1, 1)) - t0)
    S["basis"] = out; S["g"] = (gp, gm); return S
def nils(S, coef, dzs, flare=0.085, blur=3.0, jitter=0.0):
    (Z0, c0), (Zp, cp), (Zm, cm) = S["basis"]; gp, gm = S["g"]; k = 2 * math.pi / LAM
    w0, wp, wm = coef @ Z0, coef @ Zp, coef @ Zm; out = []; fac = (1 - flare) * math.exp(-2 * math.pi ** 2 * (blur ** 2 + jitter ** 2) / P ** 2)
    B = sum((np.abs(A[0]) ** 2).sum() + (np.abs(A[1][S["inp"]]) ** 2).sum() + (np.abs(A[2][S["inm"]]) ** 2).sum() for _, A in S["pols"])
    for dz in dzs:
        ep = np.exp(1j * k * (dz * (cp - c0) + (wp - w0))); em = np.exp(-1j * k * (dz * (cm - c0) + (wm - w0))); Z = 0j
        for pol, A in S["pols"]:
            a, b = (gp, gm) if pol == "TM" else (1.0, 1.0)
            Z += (np.conj(A[0]) * A[1] * ep * a)[S["inp"]].sum() + (A[0] * np.conj(A[2]) * em * b)[S["inm"]].sum()
        out.append((math.pi * 2 * abs(Z) / B * fac, -math.atan2(Z.imag, Z.real) / (2 * math.pi) * P))
    return np.array(out)
DZ = np.arange(-160, 161, 10.0)
def case(S, design, rms=0.21, trials=40, seed=5, **kw):
    rng = np.random.default_rng(seed); wins = {2.0: [], 1.9: [], 1.8: []}; best = []
    for t in range(trials if rms > 0 else 1):
        r = np.zeros(NZ)
        if rms > 0: v = rng.normal(size=33); r[RAND] = v / np.sqrt((v ** 2).sum()) * rms
        worst = np.min([nils(S, c + r, DZ, **kw)[:, 0] for c in design], 0); best.append(worst.max())
        for bar in wins:
            g = DZ[worst >= bar]; wins[bar].append(float(g.max() - g.min()) if len(g) else 0.0)
    return np.mean(best), {b: (np.mean(w), np.percentile(w, 5), np.min(w)) for b, w in wins.items()}
def show(name, res):
    b, w = res; print("   %-58s in focus %.2f | range >=2.0: %3.0f / %3.0f / %3.0f | >=1.9: %3.0f / %3.0f / %3.0f | >=1.8: %3.0f / %3.0f / %3.0f" % ((name, b) + w[2.0] + w[1.9] + w[1.8]))
if __name__ == "__main__":
    ok = SY.validate()[0]; print("VALIDATION of margin17.py")
    design = []
    for y0 in (118.0, 120.0, 122.0):
        c, _, _, _, _ = SY.traced(y0); c = c.copy(); c[:3] = 0; design.append(c)
    src41 = rcwa.poles("matched poles", HP, NA); S41 = basis(SY.setup(HP, NA, ANG, src41)); rng = np.random.default_rng(2); r = np.zeros(NZ); r[RAND] = rng.normal(size=33) * 0.03
    worst = 0.0
    for dz in (-90.0, 0.0, 70.0):
        a = SY.image(S41, dz, wf=SY.zsum(design[0] + r, 1), blur=3.0); b = nils(S41, design[0] + r, [dz])[0]; worst = max(worst, abs(a[1] - b[0]), abs(a[2] - b[1]))
    t1 = worst < 1e-9; print("1. fast routine against system.py, design plus a random wavefront, three focus settings: largest difference %.1e -> %s" % (worst, "PASS" if t1 else "FAIL")); ok &= t1
    b41, w41 = case(S41, design, rms=0.0, blur=3.0); t2 = abs(w41[2.0][0] - 130) < 1e-9
    print("2. design wavefront only, 3 nm blur, 41-point source grid: range above 2.0 is %.0f nm (published: 130) -> %s" % (w41[2.0][0], "PASS" if t2 else "FAIL")); ok &= t2
    print("ALL PASS" if ok else "VALIDATION FAILED - do not use")
    if not ok: sys.exit(1)
    sx, sy, fill = poles(81); S = basis(SY.setup(HP, NA, ANG, (sx, sy)))
    # THE DESIGN POSITION (chosen in chain 4, run 2): flare 5%, bar 2.0, resist blur 3 nm, jitter 0.2 nm, 0.21 nm of random lens error
    d5 = []
    for y0 in (118.0, 119.0, 120.0, 121.0, 122.0):
        c, _, _, _, _ = SY.traced(y0); c = c.copy(); c[:3] = 0; d5.append(c)
    print("\nDESIGN POSITION, five field heights, 100 trials (mean / 5th percentile / worst)")
    show("flare 5%, blur 3 nm, jitter 0.2 nm, lens errors 0.21 nm", case(S, d5, flare=0.05, blur=3.0, jitter=0.2, trials=100, seed=9))
    show("   the same at flare 8.5% (the v1.0 budget)", case(S, d5, blur=3.0, jitter=0.2, trials=100, seed=9))
    show("   with blur 3.5 nm", case(S, d5, flare=0.05, blur=3.5, jitter=0.2, trials=40))
    show("   with lens errors at the 0.30 nm limit (0.28 random)", case(S, d5, rms=0.28, flare=0.05, blur=3.0, jitter=0.2, trials=40))
    if DESIGN_ONLY: sys.exit(0)
    b81, w81 = case(S, design, rms=0.0, blur=3.0)
    print("\nsource grid: 41 points give %.0f nm and steepness %.2f; 81 points give %.0f nm and %.2f (poles fill %.1f%% of the pupil). Everything below uses 81." % (w41[2.0][0], b41, w81[2.0][0], b81, 100 * fill))
    print("\nFOCUS RANGE (nm) over which steepness stays above a bar at three field heights; 40 random lens errors of 0.21 nm on top of the design's own; mean / 5th percentile / worst")
    show("design only, 3 nm blur (the v1.0 claim)", (b81, w81))
    show("AS BUDGETED: +0.21 nm, flare 8.5%, blur 3 nm, jitter 0.2 nm", case(S, design, blur=3.0, jitter=0.2))
    show("   same with 1 nm jitter (the old allowance)", case(S, design, blur=3.0, jitter=1.0))
    print("ONE CHANGE AT A TIME from 'as budgeted':")
    show("flare 5%", case(S, design, flare=0.05, blur=3.0, jitter=0.2)); show("flare 4%", case(S, design, flare=0.04, blur=3.0, jitter=0.2))
    show("blur 2.5 nm", case(S, design, blur=2.5, jitter=0.2)); show("blur 2.0 nm", case(S, design, blur=2.0, jitter=0.2))
    show("lens errors 0.15 nm instead of 0.21", case(S, design, rms=0.15, blur=3.0, jitter=0.2))
    for h in (50.0, 40.0):
        Sh = basis(SY.setup(HP, NA, ANG, (sx, sy), h=h)); show("absorber %.0f nm instead of 60" % h, case(Sh, design, blur=3.0, jitter=0.2))
    sx2, sy2, fill2 = poles(81, wx=0.12, wy=0.22); S2 = basis(SY.setup(HP, NA, ANG, (sx2, sy2))); show("smaller poles (%.1f%% of the pupil)" % (100 * fill2), case(S2, design, blur=3.0, jitter=0.2))
    print("COMBINATIONS:")
    show("flare 5% and blur 2.5 nm", case(S, design, flare=0.05, blur=2.5, jitter=0.2))
    show("flare 5%, blur 2.5 nm, smaller poles", case(S2, design, flare=0.05, blur=2.5, jitter=0.2))
    show("flare 5%, blur 2.0 nm", case(S, design, flare=0.05, blur=2.0, jitter=0.2))
    print("\nflare against mirror roughness: six mirrors x (4 pi x roughness / wavelength)^2: 0.13 nm gives %.1f%%, 0.10 nm gives %.1f%%, 0.09 nm gives %.1f%%" % tuple(600 * (4 * math.pi * s_ / 13.5) ** 2 for s_ in (0.13, 0.10, 0.09)))
    print("etendue: smaller poles fill %.1f%% against %.1f%%: the plasma fits %.1f times instead of %.1f" % (100 * fill2, 100 * fill, 26 * math.pi * 0.0625 * fill2 / (math.pi * 0.01 * 5), 26 * math.pi * 0.0625 * fill / (math.pi * 0.01 * 5)))
    print("\nPOLE BALANCE through line width (poles matched to 17 nm lines): extra slide per nm of focus, and over 46 nm")
    for eps in (0.02, 0.05):
        out = []
        for hp in (17.0, 20.0, 22.0, 28.0, 34.0):
            S0 = SY.setup(hp, NA, ANG, (sx, sy)); S1 = dict(S0); wgt = np.where(S0["sx"] > 0, math.sqrt(1 + eps), 1.0); S1["pols"] = [(pol, A * wgt) for pol, A in S0["pols"]]
            sl = lambda Q: (SY.image(Q, 50.0)[2] - SY.image(Q, -50.0)[2]) / 100.0; out.append("%.0f nm lines %.2f mrad (%.3f nm)" % (hp, 1e3 * abs(sl(S1) - sl(S0)), abs(sl(S1) - sl(S0)) * 46))
        print("   %.0f%% imbalance: " % (100 * eps) + "; ".join(out))
    print("\nALONG THE 26 mm ARC: at its ends the plane of incidence is turned by %.1f degrees from the centre. Component of the 3.86 degree chief ray along the pattern's repeat direction, perfect optics, in focus:" % math.degrees(math.asin(13.0 / 30.0)))
    for name, ang in (("lines across the scan, arc centre", 3.86), ("lines across the scan, arc end", 3.86 * math.cos(math.asin(13 / 30.0))), ("lines along the scan, arc end", 3.86 * 13 / 30.0), ("lines along the scan, arc centre", 0.0)):
        im = SY.image(SY.setup(HP, NA, ang, (sx, sy))); print("   %-34s %.2f deg: steepness %.2f, pattern displaced %+.2f nm" % (name, ang, im[1], im[2]))
