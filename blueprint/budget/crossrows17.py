#!/usr/bin/env python3
"""Chapter 2, chain 5 run 2: the CROSS-SCAN counterpart of each row of the overlay table (sixth referee pass, findings 2 and 4:
every overlay figure was along the scan only). Each part below computes, or says it cannot compute, what one exposure on one
machine adds to the position of a feature ACROSS the scan (x), on the same convention as overlay17.py (largest or 3-sigma).
It also recomputes the mirror-drift row ALONG the scan with all five rigid movements per mirror (the tolerance work of D8 and
frame17.py had three). Run: python3 crossrows17.py (about ten minutes). Writes crossrows17.results.json; overlay17.py reads it.
Scope: wafer table - one axis, the same loop and mass error as E19, a 26 mm step between fields; wafer heating - a straight
strip, not an arc; mirror heat - the same model and loads as H7; mirror drift - linear ray-trace responses."""
import sys, os, math, json, hashlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
for d in ('', '/../stage', '/../heat', '/../imaging', '/../optics', '/../light', '/../throughput'): sys.path.insert(0, HERE + d)
STEP, AMAX, TJ, SETTLE = 0.026, 20.0, 0.005, 0.016

def xstep_profile(v, amax, tj):
    """The sideways move between fields: rest to rest over STEP at +-amax with the same sin^2 ramps as flex.profile."""
    ta = (-3 * tj + math.sqrt(9 * tj * tj - 4 * (2 * tj * tj - STEP / amax))) / 2; T1 = 2 * tj + ta
    def half(t):
        if t < tj: return amax * math.sin(0.5 * math.pi * t / tj) ** 2
        if t < tj + ta: return amax
        return amax * math.cos(0.5 * math.pi * (t - tj - ta) / tj) ** 2
    def acc(t):
        if t < 0 or t >= 2 * T1: return 0.0
        return half(t) if t < T1 else -half(t - T1)
    return acc, 2 * T1

if __name__ == "__main__":
    RES = {}; ok = True
    print("VALIDATION of crossrows17.py")
    acc, tend = xstep_profile(0.25, AMAX, TJ); ts = np.arange(0, tend, 1e-6); a_ = np.array([acc(t) for t in ts]); v_ = np.cumsum(a_) * 1e-6; x_ = np.cumsum(v_) * 1e-6
    t1 = abs(x_[-1] / STEP - 1) < 1e-3 and abs(v_[-1]) < 1e-4; print("1. the sideways step: integrating its acceleration gives %.4f mm travelled and %.1e m/s left over, in %.1f ms (26 mm, rest to rest) -> %s" % (1e3 * x_[-1], v_[-1], 1e3 * tend, "PASS" if t1 else "FAIL")); ok &= t1
    import flex, design17 as DS
    r0 = [flex.run(ff_err=3e-4, seed=s, **DS.WAFER) for s in (1, 2, 3)]; y16 = max(DS.at(r, SETTLE)[0] for r in r0)
    t2 = abs(y16 - 0.18) < 0.02; print("2. the scan-direction figure of E19 reproduced through the same calls: %.3f nm at 16 ms, mass to 0.03%% (E19: 0.18) -> %s" % (y16, "PASS" if t2 else "FAIL")); ok &= t2
    print("ALL PASS" if ok else "VALIDATION FAILED - do not use")
    if not ok: sys.exit(1)

    print("\nA. WAFER TABLE ACROSS THE SCAN. Between fields the table steps 26 mm sideways (%.0f ms at 20 m/s2 with 5 ms ramps), then holds still while the field is scanned." % (1e3 * tend))
    keep = flex.profile; flex.profile = xstep_profile
    try:
        out = {}
        for ff in (1e-3, 3e-4, 1e-4):
            rs = [flex.run(ff_err=ff, seed=s, **DS.WAFER) for s in (1, 2, 3)]; assert all(r["stable"] for r in rs)
            out[ff] = [max(DS.at(r, t)[0] for r in rs) for t in DS.TIMES]; jit = max(DS.at(r, SETTLE)[1] for r in rs)
            print("   mass known to %.2f%%: error of a point entering the strip 10/16/20/26 ms after the step ends: %s nm; jitter from 16 ms %.2f nm" % (100 * ff, " / ".join("%.3f" % a for a in out[ff]), jit))
    finally: flex.profile = keep
    RES["wafer_table_x"] = round(out[3e-4][1], 3); RES["wafer_table_x_by_mass"] = {("%g" % k): [round(a, 3) for a in v] for k, v in out.items()}
    rm = [flex.run(ff_err=3e-4, seed=s, **DS.MASK) for s in (1, 2, 3)]; mfloor = max(r["ma_floor"] for r in rm) * 1e9; wfloor = max(r["ma_floor"] for r in r0) * 1e9
    print("   MASK TABLE across the scan: it does not step sideways; what is left is its standing error, %.3f nm at wafer scale (the wafer table's: %.3f)" % (mfloor, wfloor)); RES["mask_table_x"] = round(mfloor, 3); RES["wafer_table_floor"] = round(wfloor, 3)

    print("\nB. WAFER HEATING, the residual after the per-field linear correction, split into its two directions (same runs as H9: 200 J/m2, 1 mm strip, 2.5 mm plates)")
    import wafer as W, budget as LB
    v = LB.wph(1.30, 200.0)[1]; flux = 200.0 * v / 1e-3; RES["wafer_heat"] = {}
    for label, cool in (("heat removal matched", 1.0), ("5% short", 0.95), ("10% short", 0.90)):
        r = W.run(ks=1e12, dose=200.0, v=v, slit=1e-3, cool=cool, lp=2.5e-3, gp=1800.0)
        print("   %-22s: largest residual %.3f nm; across the scan %.3f, along it %.3f" % (label, 1e9 * r["lin_max"], 1e9 * r["lin_x"], 1e9 * r["lin_y"])); RES["wafer_heat"][label] = [round(1e9 * r[k], 3) for k in ("lin_max", "lin_x", "lin_y")]

    print("\nC. MIRROR HEAT. The 36 fitted terms of H7 cannot follow a heat map with pole-sized ridges, so the shifts are taken directly on the mirror:")
    print("   17 nm lines along the scan = the difference of the wavefront between the two pole spots x pitch / wavelength; a coarse feature = the mean slope of the wavefront under the poles / NA.")
    import mirror as MH
    PHI9 = np.radians(np.linspace(-25.7, 25.7, 9)); XS9 = 30 * np.sin(PHI9); lin = lambda v_: v_ - np.polyval(np.polyfit(XS9, v_, 1), XS9); tot = {}; chk = None
    for name, a_s, h, Pl, Ph in MH.MIRRORS:
        for tag, P0 in (("low", Pl), ("high", Ph)):
            hh, aa = h * 1e-3, a_s * 1e-3; best = MH.mirror(hh, aa, P0); off = MH.mirror(hh, aa, P0, offset=1.0, tz=best["tz"]); load = sum(m[3] if tag == "low" else m[4] for m in MH.MIRRORS)
            ao = MH.HEAT_WAVEFRONT * math.sqrt(P0 / load) / off["mid"]["wf"]; tz = best["tz"] + 1.0
            L = 4 * (aa + 0.45 * hh) + 4 * 0.05; dxg = L / 192; Xg, Yg, q = MH.spots(192, dxg, hh, aa, "poles"); z, dzg, kk, Tm = MH.spectral(q, dxg, 0.05)
            dU = 2e9 * MH.BETA * (P0 * MH.lift(Tm * Tm, z, dzg, kk) - tz * MH.lift(Tm, z, dzg, kk)); gx = np.gradient(dU, dxg, axis=0); gy = np.gradient(dU, dxg, axis=1); b = aa * math.sqrt(0.066); o = []
            for p_ in PHI9:
                cx, cy = hh * math.sin(p_), hh * math.cos(p_); mp = np.hypot(Xg - cx, Yg - cy - 0.79 * aa) < b; mm_ = np.hypot(Xg - cx, Yg - cy + 0.79 * aa) < b; m_ = mp | mm_
                o.append((aa * gx[m_].mean() / 0.25, aa * gy[m_].mean() / 0.25, -(dU[mp].mean() - dU[mm_].mean()) * 34 / 13.5))
            cxs, cys, l17 = np.array(o).T
            if name == "M1" and tag == "high": chk = (abs(cxs[-1]), abs(off["end"]["move_x"]), abs(cxs[4]))
            vals = dict(lines_scan=np.abs(l17).max(), coarse_scan=np.abs(cys).max(), coarse_cross=np.abs(cxs).max(), coarse_cross_scale_removed=np.abs(lin(cxs)).max(), coarse_cross_scale=np.abs(cxs - lin(cxs)).max())
            for k_, v_ in vals.items(): tot[(tag, k_)] = tot.get((tag, k_), 0.0) + (ao * v_) ** 2
            if tag == "high": print("   %s %.1f W held to %.3f W: 17 nm lines along the scan %.3f nm; coarse feature along %.3f, across %.3f (%.3f once an offset and a scale are removed)" % (name, P0, ao, ao * vals["lines_scan"], ao * vals["coarse_scan"], ao * vals["coarse_cross"], ao * vals["coarse_cross_scale_removed"]))
    RES["mirror_heat"] = {k_: [round(math.sqrt(tot[("low", k_)]), 3), round(math.sqrt(tot[("high", k_)]), 3)] for k_ in ("lines_scan", "coarse_scan", "coarse_cross", "coarse_cross_scale_removed", "coarse_cross_scale")}
    for k_, v_ in RES["mirror_heat"].items(): print("   six mirrors in quadrature, %-28s: %.3f nm (low loads), %.3f nm (high loads)" % (k_, v_[0], v_[1]))
    print("   check: the first mirror's sideways shift at the arc's end by the mean slope under the poles is %.2f nm/W; H7's fitted tilt term gives %.2f; both vanish at mid-strip (%.1e)" % chk)
    print("   The sideways shift is mostly a change of SCALE across the scan (magnification): it can be taken out only if the scale is measured after the heat has changed.")

    print("\nD. FOCUS across the scan: a focus error moves the image sideways by the slope of the central ray at the wafer")
    import distort17 as DT
    T = DT.tracer(); rt = T.rt; sl = []
    for p in DT.PHI:
        x0, y0 = 120.0 * math.sin(p), 120.0 * math.cos(p); rt._cache.clear(); ch = rt.aim(y0, 0, 0, {}, x0); q, d, _, _ = rt.trace(y0, ch[0], ch[1], {}, x0); sl.append((d[0] / d[2], d[1] / d[2]))
    sl = np.array(sl); fx = 46.0 * np.abs(sl[:, 0]).max(); fy = 46.0 * np.abs(sl[:, 1]).max()
    print("   slope of the central ray at the wafer: up to %.2e across the scan and %.2e along it (thousandths: %.3f and %.3f); with 46 nm of focus error: %.4f nm across, %.4f nm along" % (np.abs(sl[:, 0]).max(), np.abs(sl[:, 1]).max(), 1e3 * np.abs(sl[:, 0]).max(), 1e3 * np.abs(sl[:, 1]).max(), fx, fy))
    RES["focus_x"] = round(float(fx), 4); RES["focus_y_chief"] = round(float(fy), 4)

    print("\nE. MIRROR DRIFT with all five rigid movements per mirror, each at the tolerance frame17.py derives (tilt, sideways, along the axis; the two tilts and the two sideways movements given the same tolerance)")
    import frame17 as FR
    tol = FR.tolerances(); dy, dx, dz, base = DT.influence(); a17 = DT.slopes_all(17.0); Dy = dy + dz @ a17; Dx = dx - a17[1] * dz[:, :, 2]
    w = np.zeros(30)
    for i, (t, s, a) in enumerate(tol): w[5 * i:5 * i + 5] = [t * 1e-3, s * 1e-3, a * 1e-3, t * 1e-3, s * 1e-3]     # micro-units
    in3 = np.array([k % 5 in (0, 1, 2) for k in range(30)])
    ey3 = np.sqrt(((Dy[:, in3] * w[in3]) ** 2).sum(1)); ey5 = np.sqrt(((Dy * w) ** 2).sum(1)); ex5 = np.sqrt(((Dx * w) ** 2).sum(1)); share = FR.SHARE
    print("   along the scan, the three in-plane movements only (what D8 and frame17.py counted): %.3f nm at mid-strip (18 movements at %.4f nm each would be %.3f), %.3f at the arc's end" % (ey3[4], share, share * math.sqrt(18), ey3.max()))
    print("   along the scan, all five movements: %.3f nm at mid-strip, %.3f at the arc's end" % (ey5[4], ey5.max()))
    print("   across the scan, all five movements: %.3f nm at mid-strip, %.3f at the arc's end" % (ex5[4], ex5.max()))
    rad = share * math.sqrt(6); print("   with the six radius-of-curvature terms (%.3f nm, along the scan only at mid-strip; taken the same across): along %.3f, across %.3f" % (rad, math.hypot(ey5.max(), rad), math.hypot(ex5.max(), rad)))
    RES.update(drift_y_3dof=round(float(ey3.max()), 3), drift_y_5dof=round(float(ey5.max()), 3), drift_x_5dof=round(float(ex5.max()), 3), drift_y_total=round(math.hypot(ey5.max(), rad), 3), drift_x_total=round(math.hypot(ex5.max(), rad), 3))

    print("\nF. MASK HEIGHT across the scan: the mask is lit along the arc's radius, so a height error is a change of magnification")
    import overlay17 as OV
    tan = math.tan(math.radians(3.86)); hx = OV.MASK_HEIGHT_NM * tan * math.sin(DT.PHI[-1]) / 4; hy = OV.MASK_HEIGHT_NM * tan / 4
    print("   %.0f nm of mask height: %.3f nm along the scan at mid-strip, %.3f nm across it at the arc's ends" % (OV.MASK_HEIGHT_NM, hy, hx)); RES["mask_height_x"] = round(hx, 3)
    RES["script_sha256"] = hashlib.sha256(open(__file__, 'rb').read()).hexdigest(); json.dump(RES, open(HERE + '/crossrows17.results.json', 'w'), indent=1, sort_keys=True)
