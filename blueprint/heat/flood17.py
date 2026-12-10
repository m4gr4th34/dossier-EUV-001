#!/usr/bin/env python3
"""Chapter 2, chain 6 run 2 (ledger H12, H13): the mirror heaters rethought. ONE constant heat state per mirror.

The seventh referee pass found that heaters with one fixed pattern do not cover the masks claimed (finding 5), that the source
reserve cannot be spent without changing the mirrors (finding 1), that the zero-expansion temperature has no static budget row
(finding 6) and that the tightest heater figure belongs to one mask stack (finding 12). The idea tested here: hold every mirror
at ONE absorbed-heat map whatever the mask, the illumination setting or the source level, with heaters in independently driven
zones, and figure the mirror once for that state. Three candidate states, all at the RESERVE source level (design loads x 1.2):
  S1  the present two-spot reference (17 nm lines, half-clear mask, dipole along the scan);
  S2  the ENVELOPE of a stated set of masks and settings, zone by zone: five zones (the two dipole spots, a centre spot, and the
      two spots of a second dipole turned across the scan), each held at the most light any case of the set puts in it;
  S3  a uniform FLOOD over all the area the beams use, at S2's peak intensity (needs a heater that can paint any pattern).
THE SET: dipole along the scan with 17 nm lines and 34 nm lines at 25, 50, 75% clear (rigorous orders, imaging/rcwa.py through
mask17.rigorous_case) and coarse features at 25, 50, 75% clear; and a four-pole setting (for contact and via layers) with coarse
features at 25 and 50% clear, zeroth order only. Four poles and 'coarse' are simplifications: the diffracted light of a contact
array is not modelled.
For each state and mirror: heat carried; heater power with the darkest mask; surface temperature and its spread; the frozen-in
shape; the steady response per watt of error in one zone (sharpness, fine lines, sideways shape) and the steadiness that needs;
the effect of knowing a mask's light only to 2, 5, 10%; the wavefront per kelvin of error in the zero-expansion temperature; and,
for the flood, what a heater with pixels of finite size leaves. Uses the functions of mask17.py and mirror.py unchanged.
Run: python3 flood17.py (a few minutes). Writes flood17.results.json. Scope: everything of mirror.py's (back held at one
temperature, quadratic expansion 1.6 ppb/K2, thick-glass lift, loads from H5 - a fourfold bracket, upper end used); STEADY
response only (mask17.py found the largest response in time up to 1.4 times the settled one); zones are discs in the pupil,
smeared along the arc as the light is."""
import sys, os, math, json, hashlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, HERE + '/../imaging')
import mirror as MH, mask17 as MK
N, POLE, SPOT, RES_LEVEL, TZ_ROW = MK.N, MK.POLE, MK.SPOT, 1.2, 0.035      # TZ_ROW: a PROPOSED static wavefront row (nm, six mirrors) for the error left in each mirror's zero-expansion temperature after its trim
ZONES = {"y+": (0.0, POLE), "y-": (0.0, -POLE), "c": (0.0, 0.0), "x+": (POLE, 0.0), "x-": (-POLE, 0.0)}
ALLOW = dict(wf=0.035, lines=0.11, cross_shape=0.21)          # the heat rows of the wavefront budget and of the two overlay tables
def unit(hh, aa, ox, oy, r):
    """Heat map (W/m2) of 1 W landing in a pupil disc of radius r at (ox, oy), in patch radii, for all field points of the arc."""
    X, Y, dx = MK.grid(hh, aa); q = np.zeros((N, N)); b = aa * r
    for p in np.radians(np.linspace(-25.7, 25.7, 41)):
        cx, cy = hh * math.sin(p), hh * math.cos(p); q += np.clip((b + dx / 2 - np.hypot(X - cx - ox * aa, Y - cy - oy * aa)) / dx, 0, 1)
    return q / (q.sum() * dx * dx)
def cases():
    out = {}
    for hp, name in ((17.0, "17 nm lines"), (34.0, "34 nm lines")):
        for f in (0.25, 0.5, 0.75):
            sp, F = MK.rigorous_case(hp, f); d = {"y+": 0.0, "y-": 0.0, "c": 0.0}
            for off, wt in sp: d["y+" if off > 0.1 else ("y-" if off < -0.1 else "c")] += wt
            out["dipole, %s, %d%% clear" % (name, round(100 * f))] = d
    for f in (0.25, 0.5, 0.75): out["dipole, coarse features, %d%% clear" % round(100 * f)] = {"y+": f / 2, "y-": f / 2}
    for f in (0.25, 0.5): out["four poles, coarse features, %d%% clear" % round(100 * f)] = {z: f / 4 for z in ("y+", "y-", "x+", "x-")}
    return out
def split(hp, f, h_abs, ang):
    """Rigorous shares of a bare mirror's light in the two dipole spots and the centre for lines of half-pitch hp, clear fraction f, absorber h_abs nm, chief ray ang degrees (mask17.rigorous_case with two more arguments)."""
    import rcwa
    L, sub = rcwa.stack(); s0 = math.sin(math.radians(ang)); d = MK.LAM / (2 * hp * MK.NA); k0 = 2 * math.pi / MK.LAM; acc = {1: 0.0, 0: 0.0, -1: 0.0}; bare = 0.0
    for x in (MK.LAM / (4 * 17.0 * MK.NA), -MK.LAM / (4 * 17.0 * MK.NA)):
        for pol in ("TE", "TM"):
            si = s0 + x * MK.NA / 4; m, R, kx, kzv = rcwa.grating(si, 8 * hp, h_abs, duty=1 - f, M=25, below=lambda k_: rcwa.r_film(k_, L, sub, pol=pol), pol=pol); e = rcwa.efficiency(R, kzv); c = len(R) // 2
            bare += abs(complex(rcwa.r_film(np.array([k0 * si]), L, sub, pol=pol)[0])) ** 2 / 4
            for mm in range(-4, 5):
                pos = x + mm * d
                if abs(pos) <= 1.0: acc[int(round(pos / 0.794))] += float(e[c + mm].real) / 4
    return acc[1] / bare, acc[0] / bare, acc[-1] / bare
def depth_sweep(C, ref, wuse, RES):
    """The lever the three states do not touch: how far under the surface the heat is taken away. The cooled plane is moved from the back (50 mm) towards the surface, idealised as an
    isothermal plane (no print-through of channels, no flow noise); glass below it is at one temperature and adds nothing. Two states: the present two spots, and the three-zone envelope."""
    USEFUL = {k: c for k, c in C.items() if k.startswith("dipole") and "75%" not in k}; T0 = MK.T_GLASS; out = {}
    print("\nDEPTH OF THE COOLED PLANE under the surface (six mirrors in quadrature, upper loads, source at its reserve):")
    try:
        for depth in (0.050, 0.025, 0.015, 0.010):
            MK.T_GLASS = depth; row = {}
            for s, w in (("S1", ref), ("S2u", wuse)):
                mine = USEFUL if s == "S2u" else {k: c for k, c in C.items() if all(c.get(z, 0.0) <= ref.get(z, 0.0) + 1e-9 for z in ZONES)}; acc = dict(k=0.0, kl=0.0, klc=0.0, tz=0.0, fr=0.0); surf = 0.0; tight = (1e9, "", 0.0); trims = []
                for name, a_mm, h_mm, Pl, Ph in MH.MIRRORS:
                    hh, aa = h_mm * 1e-3, a_mm * 1e-3; X, Y, dx = MK.grid(hh, aa); zs = [z for z in ZONES if w.get(z, 0.0) > 0]; sol = {z: MK.solve(unit(hh, aa, *ZONES[z], SPOT), dx) for z in zs}; zz, dz, k = sol[zs[0]][:3]
                    lift = lambda S: MH.lift(S, zz, dz, k); P = {z: RES_LEVEL * Ph * w[z] / 0.5 for z in zs}; Th = sum(P[z] * sol[z][3] for z in zs); a_ = {z: lift(Th * sol[z][3]) for z in zs}; b_ = {z: lift(sol[z][3]) for z in zs}
                    ra = [resid(a_[z], hh, aa, (0, 4, 8)) for z in zs]; rb = [resid(b_[z], hh, aa, (0, 4, 8)) for z in zs]; tz = float(sum(x @ y for x, y in zip(ra, rb)) / sum(y @ y for y in rb))
                    tzk = MK.measures(2e9 * MH.BETA * lift(Th), hh, aa)["wf"]; trim = TZ_ROW / math.sqrt(6) / tzk; sens = {z: MK.measures(2e9 * MH.BETA * (a_[z] - (tz + trim) * b_[z]), hh, aa) for z in zs}; trims.append(1e3 * trim)
                    kq = lambda key: max(math.sqrt(sum((0.02 * RES_LEVEL * Ph * c.get(z, 0.0) / 0.5 * sens[z][key]) ** 2 for z in zs)) for c in mine.values())
                    acc["k"] += kq("wf") ** 2; acc["kl"] += kq("lines") ** 2; acc["klc"] += kq("lines_corr") ** 2; acc["tz"] += tzk ** 2; acc["fr"] += MK.measures(1e9 * MH.BETA * (lift(Th * Th) - 2 * tz * lift(Th)), hh, aa)["wf"] ** 2; surf = max(surf, float(Th[0].max()))
                    for z in zs:
                        lim = min(ALLOW[key] / math.sqrt(2) / math.sqrt(6 * len(zs)) / max(sens[z][key], 1e-12) for key in ("wf", "lines", "cross_shape"))
                        if 100 * lim / P[z] < tight[0]: tight = (100 * lim / P[z], name, lim)
                t = {k_: math.sqrt(v) for k_, v in acc.items()}; need = 2.0 * min(ALLOW["wf"] / math.sqrt(2) / t["k"], ALLOW["lines"] / math.sqrt(2) / t["klc"]); need_raw = 2.0 * min(ALLOW["wf"] / math.sqrt(2) / t["k"], ALLOW["lines"] / math.sqrt(2) / t["kl"])
                row[s] = dict(knowledge_percent=round(need, 2), knowledge_percent_no_offset=round(need_raw, 2), know2_wf=round(t["k"], 4), know2_lines=round(t["kl"], 3), tz_nm_per_K=round(t["tz"], 3), frozen=round(t["fr"], 3), hottest_K=round(surf, 1),
                              tightest_percent=round(tight[0], 2), tightest_mirror=tight[1], tightest_W=round(tight[2], 4), trim_mK_min=round(min(trims), 0))
                print("   %2.0f mm, %-3s: each zone's light known to %.2f%% (%.2f%% without the offset measurement); 2%% leaves %.4f nm of wavefront and moves 17 nm lines %.3f nm; steadiness tightest %.2f%% = %.1f mW (%s); frozen-in %.2f nm; 1 K of zero-expansion error %.3f nm, trim to %.0f mK at the tightest; hottest surface %.1f K above the plane"
                      % (1e3 * depth, s, need, need_raw, t["k"], t["kl"], tight[0], 1e3 * tight[2], tight[1], t["fr"], t["tz"], min(trims), surf))
            out["%g mm" % (1e3 * depth)] = row
    finally: MK.T_GLASS = T0
    RES["depth"] = out; a, b = out["50 mm"]["S2u"], RES["six_S2u"]
    ok = abs(a["know2_wf"] / b["know2"] - 1) < 0.03 and abs(a["know2_lines"] / b["know2_lines"] - 1) < 0.03                    # at 50 mm the sweep must reproduce the main table's three-zone state (the two-spot state differs: its best temperature is a least-squares one here, mirror.py's there)
    print("   check: at 50 mm the sweep reproduces the main table's three-zone state (%.4f against %.4f nm; %.3f against %.3f nm) -> %s" % (a["know2_wf"], b["know2"], a["know2_lines"], b["know2_lines"], "PASS" if ok else "FAIL")); return ok
def resid(W, hh, aa, which=range(9)):
    """Residuals of a wavefront map over the patches of the chosen field points, piston, tilt and power removed (concatenated)."""
    X, Y, dx = MK.grid(hh, aa); o = []
    for i in which:
        p = MK.PHI[i]; cx, cy = hh * math.sin(p), hh * math.cos(p); m = np.hypot(X - cx, Y - cy) < aa
        A = np.stack([np.ones(m.sum()), X[m] - cx, Y[m] - cy, (X[m] - cx) ** 2 + (Y[m] - cy) ** 2], 1); o.append(W[m] - A @ np.linalg.lstsq(A, W[m], rcond=None)[0])
    return np.concatenate(o)
def raw_rms(W, hh, aa):
    X, Y, dx = MK.grid(hh, aa); m = np.hypot(X, Y - hh) < aa; return float(W[m].std())
def main():
    C = cases(); ref = C["dipole, 17 nm lines, 50% clear"]; wmax = {z: max(c.get(z, 0.0) for c in C.values()) for z in ZONES}
    RES = {"set": {k: {z: round(v, 4) for z, v in c.items()} for k, c in C.items()}, "envelope_weights": {z: round(v, 4) for z, v in wmax.items()}, "reserve_level": RES_LEVEL, "mirrors": {}}
    print("THE SET (share of a bare mirror's light landing in each zone):"); [print("   %-42s %s" % (k, "  ".join("%s %.3f" % (z, v) for z, v in c.items() if v))) for k, c in C.items()]
    print("   zone-by-zone envelope: " + "  ".join("%s %.3f" % (z, v) for z, v in wmax.items()) + "   (sum %.3f; the reference sums to %.3f)" % (sum(wmax.values()), sum(ref.values())))
    print("\nPOLE SPLIT of the reference mask (17 nm lines, half clear) against absorber thickness and chief-ray angle: share in each pole, total, and how much more the brighter pole gets")
    RES["split"] = {}
    for ang in (3.86, 4.0, 6.0):
        for h_abs in (50.0, 60.0, 70.0):
            a, c0, b = split(17.0, 0.5, h_abs, ang); imb = 100 * (max(a, b) / min(a, b) - 1); RES["split"]["%g deg, %g nm" % (ang, h_abs)] = dict(poles=[round(a, 4), round(b, 4)], total=round(a + c0 + b, 4), imbalance_percent=round(imb, 1))
            print("   %.2f degrees, %2.0f nm absorber: %.4f / %.4f, total %.4f, imbalance %.1f%%" % (ang, h_abs, a, b, a + c0 + b, imb))
    r0 = MK.rigorous_case(17.0, 0.5); chk = split(17.0, 0.5, 60.0, 4.0); sp_ok = abs(chk[0] - r0[0][0][1]) < 1e-9 and abs(chk[2] - r0[0][2][1]) < 1e-9
    print("   check: at 4.0 degrees and 60 nm this reproduces mask17.rigorous_case exactly -> %s" % ("PASS" if sp_ok else "FAIL"))
    MKR = json.load(open(HERE + '/mask17.results.json')); ok = sp_ok; STATES = ("S1", "S2u", "S2", "S3"); tot = {s: {k: 0.0 for k in ("know2", "know5", "know10", "know2_lines", "know2_lines_corr", "tz", "frozen")} for s in STATES}
    USEFUL = {k: c for k, c in C.items() if k.startswith("dipole") and "75%" not in k}; wuse = {z: max(c.get(z, 0.0) for c in USEFUL.values()) for z in ZONES}                       # the narrower set: one dipole setting, fine and coarse patterns up to half clear
    print("   envelope of the narrower set (dipole only, masks up to half clear): " + "  ".join("%s %.3f" % (z, v) for z, v in wuse.items() if v) + "   (sum %.3f)" % sum(wuse.values())); RES["useful_envelope"] = {z: round(v, 4) for z, v in wuse.items()}
    for name, a_mm, h_mm, Pl, Ph in MH.MIRRORS:
        hh, aa = h_mm * 1e-3, a_mm * 1e-3; X, Y, dx = MK.grid(hh, aa); cell = dx * dx
        U = {z: unit(hh, aa, ox, oy, SPOT) for z, (ox, oy) in ZONES.items()}; sol = {z: MK.solve(U[z], dx) for z in ZONES}; zz, dz, k = sol["c"][0], sol["c"][1], sol["c"][2]; T = {z: sol[z][3] for z in ZONES}
        used = unit(hh, aa, 0.0, 0.0, 1.0) > 0; area = float(used.sum() * cell); w2p = lambda w: Ph * w / 0.5            # share of a bare mirror's light -> absorbed watts at the design source level
        lift = lambda S: MH.lift(S, zz, dz, k)
        # ---- validation: the present reference at the DESIGN level, against mask17.py's saved per-watt figure
        P0 = {z: w2p(ref.get(z, 0.0)) for z in ZONES}; Th0 = sum(P0[z] * T[z] for z in ZONES); Ptot0 = sum(P0.values()); tz0 = MH.mirror(hh, aa, Ptot0)["tz"]
        cm0 = MK.measures(2e9 * MH.BETA / Ptot0 * (lift(Th0 * Th0) - (tz0 + 1.0) * lift(Th0)), hh, aa)["wf"]; sv = MKR["per_watt"][name + "_high"]["steady"]["wf"]; v_ok = abs(cm0 / sv - 1) < 0.03; ok &= v_ok
        tzk0 = MK.measures(2e9 * MH.BETA * lift(Th0), hh, aa)["wf"]
        print("\n%s  (patch %d mm, %d mm off axis; used area %.0f cm2)   check: reference at the design level, glass 1 K off its best temperature as mask17.py has it, responds %.4f nm per watt of its own pattern, mask17.py saved %.4f -> %s; and %.3f nm per kelvin of zero-expansion error"
              % (name, a_mm, h_mm, 1e4 * area, cm0, sv, "PASS" if v_ok else "FAIL", tzk0))
        R = {"area_cm2": round(1e4 * area, 1), "check_per_watt": [round(cm0, 4), sv], "tz_nm_per_K_reference_design_level": round(tzk0, 3), "states": {}}
        targets = {"S1": {z: RES_LEVEL * P0[z] for z in ZONES}, "S2": {z: RES_LEVEL * w2p(wmax[z]) for z in ZONES}, "S2u": {z: RES_LEVEL * w2p(wuse[z]) for z in ZONES}}
        peak = float(sum(targets["S2"][z] * U[z] for z in ZONES).max()); qflood = np.where(used, peak, 0.0); solF = MK.solve(qflood, dx); ThF = solF[3]
        for s in STATES:
            if s == "S3": Th, Ptot, zones = ThF, peak * area, list(ZONES)
            else: Th, Ptot, zones = sum(targets[s][z] * T[z] for z in ZONES), sum(targets[s].values()), [z for z in ZONES if targets[s][z] > 0]
            a_ = {z: lift(Th * T[z]) for z in ZONES}; b_ = {z: lift(T[z]) for z in ZONES}
            if s == "S1": tz = MH.mirror(hh, aa, Ptot)["tz"]
            else:
                ra = [resid(a_[z], hh, aa, (0, 4, 8)) for z in zones]; rb = [resid(b_[z], hh, aa, (0, 4, 8)) for z in zones]; tz = float(sum(x @ y for x, y in zip(ra, rb)) / sum(y @ y for y in rb))
            frozen = 1e9 * MH.BETA * (lift(Th * Th) - 2 * tz * lift(Th)); fm = MK.measures(frozen, hh, aa); tzk = MK.measures(2e9 * MH.BETA * lift(Th), hh, aa)["wf"]
            trim = TZ_ROW / math.sqrt(6) / tzk                                                                                 # how close the glass must sit to its best temperature (K) for this mirror's share of the proposed static row
            sens_at = lambda off: {z: MK.measures(2e9 * MH.BETA * (a_[z] - (tz + off) * b_[z]), hh, aa) for z in ZONES}
            sens = sens_at(trim); sens1 = sens_at(1.0); kpw = {z: float(T[z][0].max()) for z in ZONES}                         # response with the glass at its trim tolerance, and 1 K off as H11 had it; surface kelvin per watt at each zone's hottest point
            surf = Th[0][used]; active = zones if s != "S3" else list(ZONES)
            nz = len(active); share = lambda key: ALLOW[key] / math.sqrt(2) / math.sqrt(6 * nz)        # each heat row is ONE row: steadiness in time gets half its variance, knowledge of the mask's light the other half
            steady = {}
            for z in active:
                lim = {key: share(key) / max(sens[z][key2], 1e-12) for key, key2 in (("wf", "wf"), ("lines", "lines"), ("cross_shape", "cross_shape"))}; bind = min(lim, key=lim.get)
                zl = targets[s][z] if s != "S3" else peak * float((U[z] > 0.5 * U[z].max()).sum() * cell)      # the light this zone is designed for; for the flood, the flood's power on the zone's footprint
                lim1 = min(share(key) / max(sens1[z][key], 1e-12) for key in ("wf", "lines", "cross_shape"))
                limc = min(lim["wf"], lim["cross_shape"], share("lines") / max(sens[z]["lines_corr"], 1e-12))                 # if the fine lines' offset and rotation are measured through the optics at every wafer
                steady[z] = dict(W_offset_measured=round(limc, 4), W=round(lim[bind], 4), binds=bind, percent=round(100 * lim[bind] / zl, 2), mK=round(1e3 * lim[bind] * kpw[z], 1), W_1K_off=round(lim1, 4), per_watt={kk: round(sens[z][kk], 4) for kk in ("wf", "lines", "cross_shape", "cross_scale")})
            # heater power with the darkest case of the set, and the effect of knowing each case's light only to e%
            dark = min(sum(RES_LEVEL * w2p(v) for v in c.values()) for c in C.values()); heater_max = Ptot - dark
            know = {}; mine = C if s in ("S2", "S3") else USEFUL if s == "S2u" else {k: c for k, c in C.items() if all(c.get(z, 0.0) <= ref.get(z, 0.0) + 1e-9 for z in ZONES)}      # the masks this state covers
            kq = lambda e, key: max(math.sqrt(sum((e * RES_LEVEL * w2p(c.get(z, 0.0)) * sens[z][key]) ** 2 for z in ZONES)) for c in mine.values())      # independent error in each zone the mask lights: quadrature of the zone responses, worst mask
            for e in (0.02, 0.05, 0.10): know[e] = kq(e, "wf")
            kl, klc = kq(0.02, "lines"), kq(0.02, "lines_corr"); tot[s]["know2_lines"] += kl ** 2; tot[s]["know2_lines_corr"] += klc ** 2
            covered = "%d of the %d cases" % (len(mine), len(C)) + {"S1": " (those that light only the two spots, up to the reference in each)", "S2u": " (one dipole setting, masks up to half clear)", "S2": "", "S3": ""}[s]
            print("   %s: carries %.2f W (heaters up to %.2f W with the darkest mask); surface %.1f K above the back at most, spread %.1f K over the used area; zero-expansion temperature %.2f K above the back" % (s, Ptot, heater_max, surf.max(), surf.max() - surf.min(), tz))
            print("       frozen-in shape to figure out: %.2f nm RMS over a beam patch, of which %.3f nm is not plain tilt and focus; %.3f nm of wavefront per kelvin of error in the zero-expansion temperature" % (raw_rms(frozen, hh, aa), fm["wf"], tzk) + "; trim to %.0f mK for a %.3f nm row" % (1e3 * trim, TZ_ROW))
            print("       response per watt in one zone (sharpness / fine lines / sideways shape, nm): " + "; ".join("%s %.3f / %.3f / %.3f" % (z, sens[z]["wf"], sens[z]["lines"], sens[z]["cross_shape"]) for z in active))
            print("       steadiness each zone needs (%d zones share the mirror's part of the rows): " % nz + "; ".join("%s %.3f W = %.1f%% = %.0f mK at the zone (%s; %.3f W with the glass 1 K off)" % (z, steady[z]["W"], steady[z]["percent"], steady[z]["mK"], steady[z]["binds"], steady[z]["W_1K_off"]) for z in active))
            print("       knowing each mask's light to 2 / 5 / 10%%: %.4f / %.4f / %.4f nm of wavefront on this mirror at worst over the set (share of the 0.035: %.4f); covers: %s" % (know[0.02], know[0.05], know[0.10], ALLOW["wf"] / math.sqrt(6), covered))
            print("       the same 2%% moves 17 nm lines by %.3f nm, %.3f nm after an offset and a rotation (share of the 0.11: %.3f); steadiness if that offset is measured at every wafer: " % (kl, klc, ALLOW["lines"] / math.sqrt(6)) + "; ".join("%s %.3f W" % (z, steady[z]["W_offset_measured"]) for z in active))
            for e, key in ((0.02, "know2"), (0.05, "know5"), (0.10, "know10")): tot[s][key] += know[e] ** 2
            tot[s]["tz"] += tzk ** 2; tot[s]["frozen"] += fm["wf"] ** 2
            R["states"][s] = dict(power_W=round(Ptot, 2), heater_max_W=round(heater_max, 2), surface_K=round(float(surf.max()), 1), spread_K=round(float(surf.max() - surf.min()), 1), tz_K=round(tz, 2),
                                  frozen_rms=round(raw_rms(frozen, hh, aa), 2), frozen_not_focus=round(fm["wf"], 3), tz_nm_per_K=round(tzk, 3), zones=steady, know={str(e): round(v, 4) for e, v in know.items()}, know2_lines=round(kl, 3), know2_lines_corr=round(klc, 3), covers=len(mine), tightest_W_offset_measured=min(v["W_offset_measured"] for v in steady.values()),
                                  tightest_percent=min(v["percent"] for v in steady.values()), tightest_mK=min(v["mK"] for v in steady.values()), tightest_W=min(v["W"] for v in steady.values()), tightest_W_1K_off=min(v["W_1K_off"] for v in steady.values()), trim_mK=round(1e3 * trim, 1), worst_wf_per_watt=round(max(sens[z]["wf"] for z in active), 4))
            if s == "S3":       # a heater with pixels: what block-averaging the pattern it must paint leaves, for the reference mask
                light = sum(RES_LEVEL * P0[z] * U[z] for z in ZONES); H = np.where(used, peak - light, 0.0); pix = {}
                for across in (4, 8, 16):
                    p = max(int(round(2 * aa / across / dx)), 1); n2 = (N // p) * p; Hb = H.copy(); blk = H[:n2, :n2].reshape(n2 // p, p, n2 // p, p).mean(axis=(1, 3)); Hb[:n2, :n2] = np.repeat(np.repeat(blk, p, 0), p, 1)
                    dT = MK.solve(Hb - H, dx)[3]; d = MK.measures(2e9 * MH.BETA * (lift(Th * dT) - tz * lift(dT)), hh, aa); pix[across] = (d["wf"], d["lines"], int(round(area / (p * dx) ** 2)))
                print("       a heater with pixels, painting flood-minus-light for the reference mask: " + "; ".join("%d pixels across a beam patch (%d over the used area): %.4f nm, fine lines %.3f nm" % (a, v[2], v[0], v[1]) for a, v in pix.items()))
                R["states"][s]["pixels"] = {str(a): dict(wf=round(v[0], 4), lines=round(v[1], 3), count=v[2]) for a, v in pix.items()}
        RES["mirrors"][name] = R
    print("\nSIX MIRRORS IN QUADRATURE")
    for s in STATES:
        t = {k: math.sqrt(v) for k, v in tot[s].items()}
        print("   %s: knowing each mask's light to 2 / 5 / 10%% leaves %.3f / %.3f / %.3f nm of wavefront (row 0.035); 1 K of zero-expansion error on every mirror %.2f nm; frozen-in shape beyond tilt and focus %.2f nm"
              % (s, t["know2"], t["know5"], t["know10"], t["tz"], t["frozen"]) + "; the 2%% moves 17 nm lines %.2f nm, %.2f nm after an offset and a rotation (row 0.11)" % (t["know2_lines"], t["know2_lines_corr"]))
        need = 2.0 * min(ALLOW["wf"] / math.sqrt(2) / t["know2"], ALLOW["lines"] / math.sqrt(2) / t["know2_lines_corr"]); need_raw = 2.0 * min(ALLOW["wf"] / math.sqrt(2) / t["know2"], ALLOW["lines"] / math.sqrt(2) / t["know2_lines"])
        print("       so each zone's light must be known, mask by mask, to %.2f%% (%.2f%% if the fine lines' offset is NOT measured through the optics), for half of each heat row" % (need, need_raw))
        RES["six_" + s] = {k: round(v, 3) for k, v in t.items()}; RES["six_" + s]["knowledge_percent"] = round(need, 2); RES["six_" + s]["knowledge_percent_no_offset"] = round(need_raw, 2)
        RES["six_" + s]["power_W"] = round(sum(RES["mirrors"][m[0]]["states"][s]["power_W"] for m in MH.MIRRORS), 1); RES["six_" + s]["heaters_W"] = round(sum(RES["mirrors"][m[0]]["states"][s]["heater_max_W"] for m in MH.MIRRORS), 1)
    ok &= depth_sweep(C, ref, wuse, RES)
    RES["validation_ok"] = bool(ok); print("validation: %s" % ("ALL PASS" if ok else "FAIL"))
    RES["script_sha256"] = hashlib.sha256(open(__file__, 'rb').read()).hexdigest(); json.dump(RES, open(HERE + '/flood17.results.json', 'w'), indent=1, sort_keys=True)
    return ok
if __name__ == "__main__": sys.exit(0 if main() else 1)
