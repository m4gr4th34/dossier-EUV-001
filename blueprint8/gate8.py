#!/usr/bin/env python3
"""Chapter 4, run 1: THE IMAGE OF 8 nm LINES AT APERTURE 0.55, TOP-DOWN, against the requirement of ledger V3 (fixed before this
script was written): 8 nm lines (16 nm pitch) in one exposure; 29 nm of focus needed (Chapter 3's 80 nm scaled by (0.33/0.55)^2,
Rayleigh's depth-of-focus law), 36 nm for a fifth to spare; the image judged at the best published resist blur, 3.35 nm (a metal-oxide
resist, calibrated: Maas et al. 2018); 5% flare, 0.2 nm jitter, 0.21 nm of random lens error; the bar printed at three values because
the bar itself rests on a resist blur nobody publishes (2.0, Chapter 2's; 1.77, the bar that reproduces a measured 212 nm window at
3.35 nm blur and 5% flare; 1.4, the bar the published chemically-amplified blurs of 4.9 nm and above imply).

THE MACHINE MODELLED. Anamorphic, as the makers describe the concept (Heil et al., EUVL Symposium 2015): the mask is imaged 8x smaller
in the plane of incidence (the scan direction) and 4x across it, the chief ray at the mask 6 degrees. Only lines whose period runs ALONG
the plane of incidence (8x) can be modelled: the mask solver of blueprint/imaging/rcwa.py diffracts in the plane of incidence only. The
other orientation (period across the plane, 4x, a conical mount) is NOT modelled and is named as such. The 8x is put in by one wrapper
around rcwa.rigorous, inside gate13.machine(): system.setup asks the mask for sin(chief) + x NA / 4 at a period of 4p; the wrapper
answers it at sin(chief) + x NA / 8 and a period of 8p. No model file is edited. Perfect optics (the dossier has no 0.55 design; the
central obscuration of the makers' design is NOT modelled: at 16 nm pitch both beams sit at 0.53-1.0 of the pupil radius, outside any
central hole, but wider pitches would see it).

THE SPEED-UP, CHECKED: blur, flare and jitter enter margin17.nils only as one factor multiplying the whole curve, so the worst curve is
computed once per trial with none of them and scaled.

CHECKS: 1 with the wrapper at 4x the routine reproduces Chapter 3's perfect-optics result for 13 nm lines at 0.33 and 6 degrees (in
focus 1.76; gate13.results.json); 2 the scaled curve equals margin17.nils called with the blur, flare and jitter, to 1e-9; 3 the
in-focus contrast of 8 nm lines is below the largest a thin binary mask can give with two beams (0.906, an independent bound); 4 the
loss of contrast through 30 nm of defocus agrees with a two-beam thin-mask sum on the same source points within 3%.
Run: python3 gate8.py (a few minutes). Writes gate8.results.json."""
import sys, os, math, json, hashlib, contextlib
HERE = os.path.dirname(os.path.abspath(__file__)); BP = os.path.normpath(HERE + '/../blueprint'); B13 = os.path.normpath(HERE + '/../blueprint13')
for p in ("/budget", "/imaging", "/optics", "/light", "/stage", "/heat"): sys.path.insert(0, BP + p)
sys.path.insert(0, B13)
import numpy as np
import gate13 as G
M, SY, rcwa = G.M, G.SY, G.rcwa
NA8, ANG8, HP8 = 0.55, 6.0, 8.0
NEED, FIFTH = 29.0, 36.0
BLUR_BEST = 3.35; FLARE = 0.05; JIT = 0.2; RMS = 0.21; TRIALS = 60
BAR_PRINT = (2.0, 1.77, 1.4)
BARS = [round(x, 3) for x in np.arange(1.0, 2.401, 0.025)]
BLURS = [round(x, 2) for x in np.arange(0.5, 4.01, 0.25)]
DZ8 = np.arange(-80.0, 80.01, 1.0)
FLAT = [np.zeros(M.NZ)]
@contextlib.contextmanager
def ana(hp, NA, ang, demag=8):
    """gate13.machine() plus the anamorphic wrapper: the mask answers at demag x instead of 4x in the plane of incidence."""
    with G.machine(hp, NA, ang, 1.0):
        f = rcwa.rigorous; s0 = math.sin(math.radians(ang)); k = demag / 4.0
        rcwa.rigorous = lambda sin_i, p_mask, h=60.0, M=20, scale=1.0, pol="TE": f(s0 + (sin_i - s0) / k, p_mask * k, h=h, M=M, pol=pol)
        keep = M.DZ; M.DZ = DZ8
        try: yield
        finally: rcwa.rigorous = f; M.DZ = keep
def setup(hp, NA=NA8, ang=ANG8, demag=8):
    with ana(hp, NA, ang, demag):
        sx, sy, fill, D, whole = G.leaf(hp, NA); S = M.basis(SY.setup(hp, NA, ang, (sx, sy), h=60.0)); P = M.P
    return S, dict(sx=sx, sy=sy, fill=fill, D=D, whole=whole, P=P)
def factor(P, blur, flare=FLARE, jitter=JIT): return (1 - flare) * math.exp(-2 * math.pi ** 2 * (blur ** 2 + jitter ** 2) / P ** 2)
def curves(S, P, trials=TRIALS, rms=RMS, seed=9):
    """the worst curve over the design (perfect optics) for each trial of random lens error, with no blur, flare or jitter."""
    rng = np.random.default_rng(seed); out = []
    keep = M.P; M.P = P
    try:
        for t in range(trials):
            r = np.zeros(M.NZ); v = rng.normal(size=33); r[M.RAND] = v / np.sqrt((v ** 2).sum()) * rms
            out.append(np.min([M.nils(S, c + r, DZ8, flare=0.0, blur=0.0, jitter=0.0)[:, 0] for c in FLAT], 0))
    finally: M.P = keep
    return np.array(out)
def window(C, fac, bar):
    """5th percentile over trials of the focus range where the scaled curve stays at or above the bar."""
    w = []
    for c in C:
        g = DZ8[c * fac >= bar]; w.append(float(g.max() - g.min()) if len(g) else 0.0)
    return float(np.percentile(w, 5))
def blur_limit(C, P, bar, need):
    """the largest blur (interpolated on the blur grid) at which the range is at least `need`."""
    prev = None
    for b in BLURS:
        r = window(C, factor(P, b), bar)
        if r < need: return None if prev is None else (prev[0] + (b - prev[0]) * (prev[1] - need) / (prev[1] - r))
        prev = (b, r)
    return BLURS[-1]
def build():
    ok = True; R = dict(requirement=dict(lines_nm=HP8, NA=NA8, mask_angle_deg=ANG8, anamorphic="8x in the plane of incidence, 4x across",
                                         focus_needed_nm=NEED, focus_for_a_fifth_nm=FIFTH, blur_judged_nm=BLUR_BEST, flare=FLARE, jitter_nm=JIT, lens_rms_nm=RMS, bars=list(BAR_PRINT)))
    g3 = json.load(open(B13 + '/gate13.results.json'))["perfect_033_at_6deg"]["13.0"]["in_focus"]
    S4, I4 = setup(13.0, 0.33, 6.0, demag=4); C4 = curves(S4, I4["P"], trials=100)
    with G.machine(13.0, 0.33, 6.0, 1.0): b4, _ = M.case(S4, FLAT, rms=RMS, flare=0.05, blur=3.0, jitter=0.2, trials=100, seed=9)
    t1 = abs(round(float(b4), 2) - g3) < 0.005
    print("1. wrapper at 4x, 13 nm lines at 0.33 / 6 deg: in focus %.2f (Chapter 3's gate13: %.2f) -> %s" % (b4, g3, "PASS" if t1 else "FAIL")); ok &= t1
    S, I = setup(HP8); P = I["P"]; C = curves(S, P)
    keep = M.P; M.P = P
    try:
        rng = np.random.default_rng(9); r = np.zeros(M.NZ); v = rng.normal(size=33); r[M.RAND] = v / np.sqrt((v ** 2).sum()) * RMS
        direct = M.nils(S, r, DZ8, flare=FLARE, blur=BLUR_BEST, jitter=JIT)[:, 0]; c0 = M.nils(S, np.zeros(M.NZ), [0.0], flare=0.0, blur=0.0, jitter=0.0)[0][0]
    finally: M.P = keep
    t2 = float(np.max(np.abs(direct - C[0] * factor(P, BLUR_BEST)))) < 1e-9
    print("2. the scaled curve against margin17.nils with blur, flare and jitter: largest difference %.1e -> %s" % (float(np.max(np.abs(direct - C[0] * factor(P, BLUR_BEST)))), "PASS" if t2 else "FAIL")); ok &= t2
    contrast = float(c0 / math.pi); t3 = contrast <= 0.906
    print("3. 8 nm lines, perfect optics, in focus: contrast %.3f, below the thin binary two-beam bound 0.906 -> %s" % (contrast, "PASS" if t3 else "FAIL")); ok &= t3
    keep = M.P; M.P = P
    try: full = float(M.nils(S, np.zeros(M.NZ), [30.0], flare=0.0, blur=0.0)[0][0] / c0)
    finally: M.P = keep
    tb = G.thin(I["sx"], I["sy"], I["D"], NA8, 30.0); t4 = abs(full - tb) / tb < 0.03
    print("4. contrast kept through 30 nm of defocus: full model %.4f, two-beam thin sum %.4f -> %s" % (full, tb, "PASS" if t4 else "FAIL")); ok &= t4
    print("ALL PASS" if ok else "CHECKS FAILED - do not use")
    if not ok: sys.exit(1)
    R.update(validation_ok=True, check_4x=dict(in_focus=round(float(b4), 2), chapter3=g3), pupil=dict(fill_percent=round(100 * I["fill"], 1), whole_leaf_percent=round(100 * I["whole"], 1), D=round(I["D"], 3), k1=round(HP8 * NA8 / G.LAM, 3)),
             contrast_perfect_in_focus=round(contrast, 3), focus_check_30nm=dict(full=round(full, 4), two_beam=round(tb, 4)))
    at = {}
    for bar in BAR_PRINT:
        at[str(bar)] = dict(range_at_best_blur_nm=round(window(C, factor(P, BLUR_BEST), bar)), in_focus_at_best_blur=round(float(np.mean(C[:, len(DZ8) // 2])) * factor(P, BLUR_BEST), 2),
                            blur_limit_for_need_nm=None if blur_limit(C, P, bar, NEED) is None else round(blur_limit(C, P, bar, NEED), 2),
                            blur_limit_for_fifth_nm=None if blur_limit(C, P, bar, FIFTH) is None else round(blur_limit(C, P, bar, FIFTH), 2),
                            range_by_blur={str(b): round(window(C, factor(P, b), bar)) for b in BLURS})
    R["eight"] = at; R["passes_at_best_blur"] = {k: v["range_at_best_blur_nm"] >= NEED for k, v in at.items()}
    finest = {}
    for hp in (8.0, 9.0, 10.0, 11.0, 12.0, 13.0):
        Sh, Ih = setup(hp); Ch = curves(Sh, Ih["P"]); row = {}
        for bar in BAR_PRINT:
            row[str(bar)] = dict(range_nm=round(window(Ch, factor(Ih["P"], BLUR_BEST), bar)), blur_limit_fifth_nm=None if blur_limit(Ch, Ih["P"], bar, FIFTH) is None else round(blur_limit(Ch, Ih["P"], bar, FIFTH), 2))
        finest[str(hp)] = dict(fill_percent=round(100 * Ih["fill"], 1), bars=row)
    R["by_width"] = finest
    R["finest_passing_at_best_blur"] = {str(bar): next((float(hp) for hp in finest if finest[hp]["bars"][str(bar)]["range_nm"] >= FIFTH), None) for bar in BAR_PRINT}
    return R
if __name__ == "__main__":
    R = build()
    for bar, v in R["eight"].items():
        print("8 nm lines, bar %s: in focus %.2f at 3.35 nm blur, range %d nm (need %d, a fifth %d); blur at most %s nm for the need, %s nm for a fifth" % (bar, v["in_focus_at_best_blur"], v["range_at_best_blur_nm"], NEED, FIFTH, v["blur_limit_for_need_nm"], v["blur_limit_for_fifth_nm"]))
    for hp, v in R["by_width"].items(): print("  %5s nm lines (fill %4.1f%%): " % (hp, v["fill_percent"]) + "; ".join("bar %s: %d nm, blur for a fifth %s" % (b, x["range_nm"], x["blur_limit_fifth_nm"]) for b, x in v["bars"].items()))
    print("finest width with a fifth at 3.35 nm blur:", R["finest_passing_at_best_blur"])
    R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest()
    json.dump(R, open(HERE + '/gate8.results.json', 'w'), indent=1, sort_keys=True); print("wrote gate8.results.json")
