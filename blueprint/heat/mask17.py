#!/usr/bin/env python3
"""Chapter 2, chain 5 run 3: mirror heat measured where the light is, against the MASK, and in time.

Sixth referee pass, finding 5 (the heat a mirror absorbs depends on the mask, not only on the poles) and the open finding of
chain 5 run 2 (heat moves the image sideways at the ends of the arc). mirror.py (H7) judges a heated mirror by 36 shapes fitted
to one beam's patch; a heat map with pole-sized ridges is not well described by 36 shapes. Here every figure is taken DIRECTLY
on the map of the heated surface:
  sharpness      RMS of the wavefront over one beam's patch after piston, tilt and focus are removed;
  fine lines     17 nm lines, along the scan: difference of the wavefront between the two pole spots x pitch / wavelength;
  coarse feature mean slope of the wavefront under the two poles / NA, along the scan and across it.
Part 1: per watt of unbalanced heat with the reference pattern, followed IN TIME after a step - which of the three sets each
        mirror's steadiness, and how much of a change has developed 28 s (one wafer) and 11.5 minutes (one lot) later.
Part 2: the steady shape for other masks (pitch and clear fraction), with no heaters and with heaters that can only fill in
        a FIXED pattern (the reference one).
Run: python3 mask17.py (about fifteen minutes). Writes mask17.results.json.
Scope: everything in mirror.py's scope note, and: the diffracted orders of line masks come from the rigorous solver of
imaging/rcwa.py (chain 5 run 4; a thin-mask count is kept as a check), coarse features are taken as zeroth order only;
light that leaves the pupil is taken to land on no mirror; one beam's patch on a mirror is the pupil scaled to
the patch radius; density and heat capacity typical of titania-silica glass, assumed (2210 kg/m3, 767 J/kg.K); the reference
state is 17 nm lines on a half-clear mask."""
import sys, os, math, json, hashlib
import numpy as np
from scipy import special
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, HERE + '/../imaging'); sys.path.insert(0, HERE + '/../optics')
import mirror as MH
KAPPA = MH.K / (2210.0 * 767.0)                 # m2/s, thermal diffusivity
NA, PITCH, LAM, POLE, SPOT = 0.25, 34.0, 13.5, 0.79, math.sqrt(0.066)
PHI = np.radians(np.linspace(-25.7, 25.7, 9)); XS = 30 * np.sin(PHI); N, T_GLASS = 192, 0.05
lin = lambda v: v - np.polyval(np.polyfit(XS, v, 1), XS)
TAUS = (5.0, 10.0, 28.0, 60.0, 120.0, 300.0, 690.0, 1500.0, 4000.0)      # s after a step of heat; 28 s is one wafer, 690 s one lot

def grid(h, a_s):
    L = 4 * (a_s + 0.45 * h) + 4 * T_GLASS; dx = L / N; x = (np.arange(N) - N // 2) * dx; X, Y = np.meshgrid(x, x, indexing="ij"); return X, Y + h, dx
def pattern(h, a_s, spots, steps=41):
    """Heat map (W/m2 per watt in all): every point of the arc puts discs of radius 0.257 a_s at the given positions along the scan (in patch radii), with the given weights."""
    X, Y, dx = grid(h, a_s); q = np.zeros((N, N)); b = a_s * SPOT
    for p in np.radians(np.linspace(-25.7, 25.7, steps)):
        cx, cy = h * math.sin(p), h * math.cos(p)
        for off, w in spots:
            if w: q += w * np.clip((b + dx / 2 - np.hypot(X - cx, Y - cy - off * a_s)) / dx, 0, 1)
    return q / (q.sum() * dx * dx)
def solve(q, dx):
    z, dz, k, T = MH.spectral(q, dx, T_GLASS); return z, dz, k, T
def shape(q, dx, P, tz):
    """Wavefront map (nm) of the steady state for a heat map q (per watt) at P watts, zero-expansion temperature tz above the back; the uniform term is left out."""
    z, dz, k, T = solve(q, dx); return 1e9 * MH.BETA * (P * P * MH.lift(T * T, z, dz, k) - 2 * P * tz * MH.lift(T, z, dz, k))
def measures(W, h, a_s):
    """Direct figures of a wavefront map at the nine points of the arc."""
    X, Y, dx = grid(h, a_s); gx = np.gradient(W, dx, axis=0); gy = np.gradient(W, dx, axis=1); b = a_s * SPOT; o = []
    for p in PHI:
        cx, cy = h * math.sin(p), h * math.cos(p); m = np.hypot(X - cx, Y - cy) < a_s; A = np.stack([np.ones(m.sum()), X[m] - cx, Y[m] - cy, (X[m] - cx) ** 2 + (Y[m] - cy) ** 2], 1)
        r = W[m] - A @ np.linalg.lstsq(A, W[m], rcond=None)[0]; mp = np.hypot(X - cx, Y - cy - POLE * a_s) < b; mm = np.hypot(X - cx, Y - cy + POLE * a_s) < b; mb = mp | mm
        o.append((math.sqrt((r ** 2).mean()), -(W[mp].mean() - W[mm].mean()) * PITCH / LAM, a_s * gy[mb].mean() / NA, a_s * gx[mb].mean() / NA))
    wf, l17, cy_, cx_ = np.array(o).T
    return dict(lines_mid=float(abs(l17[4])), cross_mid=float(abs(cx_[4])), wf=float(wf.max()), wf_mid=float(wf[4]), lines=float(np.abs(l17).max()), lines_corr=float(np.abs(lin(l17)).max()), coarse_scan=float(np.abs(cy_).max()), coarse_scan_corr=float(np.abs(lin(cy_)).max()),
                cross=float(np.abs(cx_).max()), cross_shape=float(np.abs(lin(cx_)).max()), cross_scale=float(np.abs(cx_ - lin(cx_)).max()))
def orders(f):
    """Share of the light falling on a line/space mask of clear fraction f that goes into orders 0, 1 and 2 (thin mask, black absorber)."""
    return f * f, (math.sin(math.pi * f) / math.pi) ** 2, (math.sin(2 * math.pi * f) / (2 * math.pi)) ** 2
def thin_case(kind, f):
    """The thin-mask count (black absorber, perfect mirror): spots and the share of the mirror's light that stays in the pupil. Kept as a check on the rigorous one."""
    e0, e1, e2 = orders(f)
    if kind == "17 nm lines": return [(POLE, 0.5 * (e0 + e1)), (-POLE, 0.5 * (e0 + e1))], e0 + e1   # each pole: its own zeroth order and the other's first
    if kind == "34 nm lines": return [(POLE, 0.5 * (e0 + e2)), (0.0, e1), (-POLE, 0.5 * (e0 + e2))], e0 + e1 + e2
    return [(POLE, 0.5 * f), (-POLE, 0.5 * f)], f
_RIG = {}
def rigorous_case(hp, f):
    """The same from the rigorous mask solver (imaging/rcwa.py: 60 nm absorber on the real multilayer, both polarisations, the design's mask angle):
    where each diffracted order of each pole lands in the pupil, as a share of what a bare mirror would reflect."""
    if (hp, f) not in _RIG:
        import rcwa, margin17 as MG
        L, sub = rcwa.stack(); s0 = math.sin(math.radians(MG.ANG)); d = LAM / (2 * hp * NA); k0 = 2 * math.pi / LAM; acc = {1: 0.0, 0: 0.0, -1: 0.0}; bare = 0.0
        for x in (LAM / (4 * 17.0 * NA), -LAM / (4 * 17.0 * NA)):                       # the two poles, matched to 17 nm lines
            for pol in ("TE", "TM"):
                si = s0 + x * NA / 4; m, R, kx, kzv = rcwa.grating(si, 8 * hp, 60.0, duty=1 - f, M=25, below=lambda k_: rcwa.r_film(k_, L, sub, pol=pol), pol=pol); e = rcwa.efficiency(R, kzv); c = len(R) // 2
                bare += abs(complex(rcwa.r_film(np.array([k0 * si]), L, sub, pol=pol)[0])) ** 2 / 4
                for mm in range(-4, 5):
                    pos = x + mm * d
                    if abs(pos) <= 1.0: acc[int(round(pos / 0.794))] += float(e[c + mm].real) / 4
        _RIG[(hp, f)] = ([(POLE, acc[1] / bare), (0.0, acc[0] / bare), (-POLE, acc[-1] / bare)], sum(acc.values()) / bare)
    return _RIG[(hp, f)]
def mask_case(kind, f):
    """Spots on one beam's patch (position along the scan in patch radii, weight) and the share of the bare mirror's light that stays inside the pupil.
    Lines: rigorous. Coarse features: everything in the zeroth order, split evenly between the poles."""
    if kind == "17 nm lines": return rigorous_case(17.0, f)
    if kind == "34 nm lines": return rigorous_case(34.0, f)
    return [(POLE, 0.5 * f), (-POLE, 0.5 * f)], f
def transient(q, dx, tau, modes=80):
    """Temperature (K per watt) a time tau after the heat map q is switched on: the steady field less its decaying modes through the thickness."""
    z, dz, k, T = solve(q, dx); qh = np.fft.fft2(q); out = np.empty_like(T); mu = (np.arange(modes) + 0.5) * math.pi / T_GLASS
    for j, zz in enumerate(z):
        acc = np.zeros_like(k)
        for m_ in mu: lam = k * k + m_ * m_; acc += math.cos(m_ * zz) / lam * np.exp(-KAPPA * lam * tau)
        out[j] = T[j] - np.fft.ifft2(qh * acc * 2 / (MH.K * T_GLASS)).real
    return z, dz, k, T, out

if __name__ == "__main__":
    ok = True; RES = {}; print("VALIDATION of mask17.py")
    h, a_s = 0.067, 0.047; X, Y, dx = grid(h, a_s); c = 1.0
    m1 = measures(c * X, h, a_s); m2 = measures(c * (Y - h), h, a_s); m3 = measures(c * (X ** 2 + (Y - h) ** 2) * 1e2, h, a_s)
    t1 = abs(m1["cross"] / (a_s * c / NA) - 1) < 1e-6 and m1["lines"] < 0.01 * m1["cross"] and m1["wf"] < 1e-9 and m1["cross_shape"] / m1["cross"] < 1e-6
    print("1. a map tilted across the scan: coarse feature moves %.4f (slope x patch radius / NA = %.4f), fine lines %.1e, sharpness %.1e -> %s" % (m1["cross"], a_s * c / NA, m1["lines"], m1["wf"], "PASS" if t1 else "FAIL")); ok &= t1
    exp_l = 2 * POLE * a_s * c * PITCH / LAM; t2 = abs(m2["lines"] / exp_l - 1) < 0.01 and abs(m2["coarse_scan"] / (a_s * c / NA) - 1) < 1e-6 and abs(m2["lines"] / m2["coarse_scan"] - 1) < 0.01 and m2["cross"] < 1e-9
    print("2. a map tilted along the scan: fine lines move %.4f (pole separation x slope x pitch / wavelength = %.4f), a coarse feature %.4f: the same, as a tilt must give -> %s" % (m2["lines"], exp_l, m2["coarse_scan"], "PASS" if t2 else "FAIL")); ok &= t2
    t3 = m3["wf"] < 1e-9 and m3["lines_mid"] < 0.01 * m3["lines"] and m3["cross_mid"] < 1e-9
    print("3. a bowl centred on the mid-strip patch (focus there, focus and tilt elsewhere): sharpness %.1e at every point; at mid-strip fine lines move %.1e and a coarse feature %.1e sideways (against %.3f for the lines at the arc's ends) -> %s" % (m3["wf"], m3["lines_mid"], m3["cross_mid"], m3["lines"], "PASS" if t3 else "FAIL")); ok &= t3
    e = orders(0.5); t4 = abs(e[0] - 0.25) < 1e-12 and abs(e[1] - 1 / math.pi ** 2) < 1e-12 and e[2] < 1e-12 and abs(sum((math.sin(math.pi * n * 0.3) / (math.pi * n)) ** 2 for n in range(1, 20000)) * 2 + 0.09 - 0.3) < 1e-4
    print("4. diffracted orders of a half-clear grating: 0.25, 1/pi^2, 0; and all orders of a 30%%-clear grating add up to 30%% -> %s" % ("PASS" if t4 else "FAIL")); ok &= t4
    q = pattern(h, a_s, [(POLE, 0.5), (-POLE, 0.5)]); qu = np.ones((N, N)) / (N * dx) ** 2; z, dz, k, Ts, Tt = transient(qu, dx, 28.0); s = math.sqrt(KAPPA * 28.0); flux = qu[0, 0]
    exact = 2 * flux / MH.K * (s / math.sqrt(math.pi) * math.exp(-z[0] ** 2 / (4 * s * s)) - z[0] / 2 * special.erfc(z[0] / (2 * s))); t5 = abs(Tt[0].mean() / exact - 1) < 0.01
    z, dz, k, Ts, Tinf = transient(q, dx, 1e7); t6 = np.abs(Tinf - Ts).max() < 1e-9 * np.abs(Ts).max()
    print("5. even heating of the whole surface, 28 s after switch-on: %.4e K under the surface against %.4e for a thick solid (closed form) -> %s; 6. after a very long time the transient equals the steady field -> %s" % (Tt[0].mean(), exact, "PASS" if t5 else "FAIL", "PASS" if t6 else "FAIL")); ok &= t5 and t6
    rg, th = mask_case("17 nm lines", 0.5), thin_case("17 nm lines", 0.5); t7 = abs(rg[1] / th[1] - 1) < 0.15 and abs(rg[0][1][1]) < 1e-6
    print("7. the rigorous mask solver against the thin count, 17 nm lines on a half-clear mask: %.3f of a bare mirror's light stays in the pupil (thin count %.3f), none of it mid-pupil -> %s" % (rg[1], th[1], "PASS" if t7 else "FAIL")); ok &= t7
    print("ALL PASS" if ok else "VALIDATION FAILED - do not use")
    if not ok: sys.exit(1)
    print("\n0. WHERE THE MASK SENDS THE LIGHT (share of a bare mirror's light, by pupil position: one pole / mid-pupil / the other pole), rigorous against thin")
    RES["orders"] = {}
    for kind in ("17 nm lines", "34 nm lines"):
        for f in (0.25, 0.5, 0.75):
            rg, th = mask_case(kind, f), thin_case(kind, f); r_ = [w for _, w in rg[0]]; t_ = dict(th[0]); t_ = [t_.get(POLE, 0), t_.get(0.0, 0), t_.get(-POLE, 0)]
            print("   %s, %2.0f%% clear: rigorous %.3f / %.3f / %.3f, in all %.3f; thin %.3f / %.3f / %.3f, in all %.3f; the two poles differ by %.0f%%" % (kind, 100 * f, r_[0], r_[1], r_[2], rg[1], t_[0], t_[1], t_[2], th[1], 100 * (max(r_[0], r_[2]) / min(r_[0], r_[2]) - 1)))
            RES["orders"]["%s %d%%" % (kind, round(100 * f))] = dict(rigorous=[round(v, 4) for v in r_], total=round(rg[1], 4), thin_total=round(th[1], 4), centre_share=round(r_[1] / rg[1], 3), thin_centre_share=round(t_[1] / th[1], 3))

    tot = {0: sum(m[3] for m in MH.MIRRORS), 1: sum(m[4] for m in MH.MIRRORS)}; REF = mask_case("17 nm lines", 0.5); GREF = REF[1] / 0.5
    print("\nThe diffusivity used is %.2e m2/s. Loads: H5's bracket is for a mask that passes half its light on; with 17 nm lines on a half-clear mask %.0f%% of what a bare mirror would reflect stays in the pupil (rigorous mask solver), so the reference loads are %.2f of H5's." % (KAPPA, 100 * REF[1], GREF))
    print("\n1. PER WATT OF UNBALANCED HEAT, reference pattern (two poles), glass 1 K off its best temperature. A step of heat is followed in time (%s s and the steady state);" % ", ".join("%g" % t_ for t_ in TAUS))
    print("   the steady state is a near-cancellation of two terms that develop at different speeds, so the response on the way there can exceed it. Each figure below is the LARGEST over time.")
    RES["per_watt"] = {}; RES["steadiness"] = {}; RES["time"] = {}; ALLOW = dict(wf=MH.HEAT_WAVEFRONT, lines=0.11, cross_shape=0.33); KEYS = ("wf", "lines", "coarse_scan", "cross", "cross_shape", "cross_scale")
    for name, a_mm, h_mm, Pl, Ph in MH.MIRRORS:
        hh, aa = h_mm * 1e-3, a_mm * 1e-3; X, Y, dx = grid(hh, aa); q = pattern(hh, aa, REF[0]); z, dz, k, T = solve(q, dx); Tts = {tau: transient(q, dx, tau)[4] for tau in TAUS}
        for which, P0 in ((0, Pl * GREF), (1, Ph * GREF)):
            best = MH.mirror(hh, aa, P0); off = MH.mirror(hh, aa, P0, offset=1.0, tz=best["tz"]); tz = best["tz"] + 1.0; key = "%s_%s" % (name, "low" if which == 0 else "high")
            steady = measures(2e9 * MH.BETA * (P0 * MH.lift(T * T, z, dz, k) - tz * MH.lift(T, z, dz, k)), hh, aa)
            hist = {tau: measures(2e9 * MH.BETA * (P0 * MH.lift(T * Tts[tau], z, dz, k) - tz * MH.lift(Tts[tau], z, dz, k)), hh, aa) for tau in TAUS}
            peak = {k_: max([steady[k_]] + [hist[t_][k_] for t_ in TAUS]) for k_ in KEYS}; share = math.sqrt(Pl / tot[0] if which == 0 else Ph / tot[1])
            need = {k_: (ALLOW[k_] * share / peak[k_] if peak[k_] > 1e-9 else float("inf")) for k_ in ALLOW}; bind = min(need, key=need.get)
            RES["per_watt"][key] = dict(load=round(P0, 2), tz=round(tz, 2), wf_fitted=round(off["mid"]["wf"], 4), steady={k_: round(steady[k_], 5) for k_ in KEYS}, peak={k_: round(peak[k_], 5) for k_ in KEYS}, at_28s={k_: round(hist[28.0][k_], 5) for k_ in KEYS}, at_690s={k_: round(hist[690.0][k_], 5) for k_ in KEYS})
            incr = max((hist[t2]["cross_scale"] - hist[t1]["cross_scale"]) / (t2 - t1) * 28.0 for t1, t2 in zip(TAUS[2:-1], TAUS[3:])); RES.setdefault("scale_step_check", {})[key] = [round(hist[28.0]["cross_scale"], 4), round(incr, 4)]
            RES["time"][key] = {("%gs" % t_): {k_: round(hist[t_][k_] / steady[k_], 3) if steady[k_] > 1e-6 else 0.0 for k_ in ("wf", "lines", "cross_shape", "cross_scale")} for t_ in TAUS}
            RES["steadiness"][key] = dict(by_sharpness=round(need["wf"], 3), by_fine_lines=round(need["lines"], 3), by_cross_shape=round(need["cross_shape"], 3), binds=bind, steady_W=round(need[bind], 3), percent=round(100 * need[bind] / P0, 2), h7_W=round(MH.HEAT_WAVEFRONT * share / off["mid"]["wf"], 3))
            if which:
                print("   %s %.1f W: sharpness %.3f nm/W in the steady state (H7's fitted shapes: %.3f), %.3f at its largest; fine lines %.3f; coarse feature across the scan: shape %.2f, scale %.2f. Steadiness needed: sharpness %.3f W, fine lines %.3f W, sideways shape %.3f W -> %s binds: %.3f W (%.1f%% of the load; H7 said %.3f W)"
                      % (name, P0, steady["wf"], off["mid"]["wf"], peak["wf"], peak["lines"], peak["cross_shape"], peak["cross_scale"], need["wf"], need["lines"], need["cross_shape"], {"wf": "sharpness", "lines": "fine lines", "cross_shape": "the sideways shape"}[bind], need[bind], 100 * need[bind] / P0, RES["steadiness"][key]["h7_W"]))
                print("        share of the steady figure reached after 28 s / 2 min / 11.5 min / 67 min: sharpness %s; sideways scale %s; sideways shape %s" % tuple(" / ".join("%.0f%%" % (100 * RES["time"][key]["%gs" % t_][k_]) for t_ in (28.0, 120.0, 690.0, 4000.0)) for k_ in ("wf", "cross_scale", "cross_shape")))
    rows = {}; RES["scale_between"] = {}
    for tag in ("low", "high"):
        acc = dict(wf=0.0, lines=0.0, cross_shape=0.0, cross_scale=0.0, coarse_scan=0.0, s28=0.0, s690=0.0)
        for name, *_ in MH.MIRRORS:
            st = RES["steadiness"]["%s_%s" % (name, tag)]["steady_W"]; d = RES["per_watt"]["%s_%s" % (name, tag)]
            for k_ in ("wf", "lines", "cross_shape", "cross_scale", "coarse_scan"): acc[k_] += (st * d["peak"][k_]) ** 2
            acc["s28"] += (st * d["at_28s"]["cross_scale"]) ** 2; acc["s690"] += (st * d["at_690s"]["cross_scale"]) ** 2
        rows[tag] = {k_: round(math.sqrt(v_), 3) for k_, v_ in acc.items()}
        print("   with every mirror held to its binding figure (%s loads): sharpness %.3f nm of %.3f; fine lines along the scan %.3f nm; coarse feature across the scan: shape %.3f nm, scale %.3f nm; along the scan %.3f nm" % (tag, rows[tag]["wf"], MH.HEAT_WAVEFRONT, rows[tag]["lines"], rows[tag]["cross_shape"], rows[tag]["cross_scale"], rows[tag]["coarse_scan"]))
    RES["rows"] = rows; RES["scale_between"] = {"28s": [rows["low"]["s28"], rows["high"]["s28"]], "690s": [rows["low"]["s690"], rows["high"]["s690"]]}
    worst_inc = max(v_[1] / v_[0] for v_ in RES["scale_step_check"].values() if v_[0] > 1e-6); RES["scale_later_increment_ratio"] = round(worst_inc, 2)
    worst_inc = max(1.0, worst_inc); RES["scale_later_increment_ratio"] = round(worst_inc, 2); RES["scale_per_wafer"] = [round(worst_inc * rows["low"]["s28"], 3), round(worst_inc * rows["high"]["s28"], 3)]
    print("   between measurements 28 s apart: the scale does not always change most in the first 28 s after a step; a later 28 s adds up to %.2f times as much (largest over mirrors and loads, from the times computed), so the per-wafer figure below is the 28 s figure times %.2f: %.3f-%.3f nm" % (worst_inc, worst_inc, RES["scale_per_wafer"][0], RES["scale_per_wafer"][1]))
    print("   STEADINESS, low / high loads (W): " + "; ".join("%s %.3f / %.3f" % (m[0], RES["steadiness"][m[0] + "_low"]["steady_W"], RES["steadiness"][m[0] + "_high"]["steady_W"]) for m in MH.MIRRORS) + "; tightest in proportion: %.1f%% of the load" % min(v_["percent"] for v_ in RES["steadiness"].values()))
    print("   CHANGE OF SCALE across the scan that develops between two measurements of the scale, every mirror's heat stepping by its whole steadiness figure just after the first: one wafer apart (28 s) %.3f-%.3f nm (low-high loads); one lot apart (11.5 min) %.3f-%.3f nm"
          % (tuple(RES["scale_between"]["28s"]) + tuple(RES["scale_between"]["690s"])))

    print("\n2. THE MASK. Each mirror is figured hot for the reference (17 nm lines, half clear). What another mask does to the steady shape, per mirror, at the high loads:")
    print("   no heaters / heaters that can only top up the reference pattern. Figures: sharpness nm; fine lines along the scan nm (offset and rotation removed); coarse feature across the scan nm (offset and scale removed)")
    CASES = [("17 nm lines", 0.25), ("17 nm lines", 0.75), ("coarse features", 0.25), ("coarse features", 0.5), ("coarse features", 0.75), ("34 nm lines", 0.25), ("34 nm lines", 0.5), ("34 nm lines", 0.75)]; RES["mask"] = {}
    for kind, f in CASES:
        sp, F = mask_case(kind, f); g = F / 0.5; agg = {0: dict(wf=0.0, lines=0.0, cross=0.0), 1: dict(wf=0.0, lines=0.0, cross=0.0)}; over = 0.0
        for name, a_mm, h_mm, Pl, Ph in MH.MIRRORS:
            hh, aa = h_mm * 1e-3, a_mm * 1e-3; X, Y, dx = grid(hh, aa); Pref, Px = Ph * GREF, Ph * g; tz = MH.mirror(hh, aa, Pref)["tz"]
            qr = pattern(hh, aa, REF[0]); qx = pattern(hh, aa, sp); Wref = shape(qr, dx, Pref, tz)
            for sc in (0, 1):
                if sc == 0: qt, Pt = qx, Px
                else:
                    m_ = np.maximum(Pref * qr, Px * qx); Pt = float(m_.sum() * dx * dx); qt = m_ / Pt; over = max(over, Pt / Pref - 1)
                d = measures(shape(qt, dx, Pt, tz) - Wref, hh, aa); agg[sc]["wf"] += d["wf"] ** 2; agg[sc]["lines"] += d["lines_corr"] ** 2; agg[sc]["cross"] += d["cross_shape"] ** 2
        a0, a1 = ({k_: math.sqrt(v_) for k_, v_ in agg[s_].items()} for s_ in (0, 1))
        print("   %-16s %2.0f%% clear (%.0f%% of the reference power): no heaters: sharpness %.2f, fine lines %.2f, sideways %.2f | fixed-pattern heaters: %.3f, %.3f, %.3f (heat the heaters cannot remove: up to %.0f%% of the reference load)"
              % (kind, 100 * f, 100 * g / GREF, a0["wf"], a0["lines"], a0["cross"], a1["wf"], a1["lines"], a1["cross"], 100 * over))
        RES["mask"]["%s %d%%" % (kind, round(100 * f))] = dict(power=round(g / GREF, 2), none=[round(a0[k_], 3) for k_ in ("wf", "lines", "cross")], fixed=[round(a1[k_], 3) for k_ in ("wf", "lines", "cross")], excess=round(over, 3))

    RES["kappa"] = KAPPA; RES["reference_power_factor"] = round(GREF, 4)
    RES["script_sha256"] = hashlib.sha256(open(__file__, 'rb').read()).hexdigest(); json.dump(RES, open(HERE + '/mask17.results.json', 'w'), indent=1, sort_keys=True)
