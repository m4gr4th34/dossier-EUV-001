#!/usr/bin/env python3
"""Chapter 2, chain 7 run 4 (ledger H16): THE MIRROR HEATERS FOR TWO POLE SETTINGS, and three points of the eighth referee pass.

Since run 1 the design prints fine lines under two poles and contacts under four poles on the diagonals of the pupil. The heaters of
H13 hold three zones per mirror (the two pole spots and the centre). Here, with the functions of flood17.py and mask17.py unchanged
and the heat taken away 15 mm under the surface:
 1. SEVEN zones per mirror - those three and the four diagonal poles - each held at the most light any case puts in it, so that the
    mirror's heat does not change when the setting changes: heat carried, how well each mask's light must be known zone by zone, how
    steady each zone must be. The contact layer's light: each pole's zero order on its own corner and its first orders on the other
    three (thin mask, contact17.py's amplitudes); its placement along the scan is read from the four corners.
 2. Finding 8: an error in knowing a mask's light in one zone is the same error on all six mirrors. The six responses are added
    linearly here (an upper bound: their signs are not followed), beside the quadrature flood17.py used.
 3. Finding 9: how steady a zone must be depends on how far the glass sits from its zero-expansion temperature. Swept from -2 to +2 K.
 4. Finding 10: the heater light the mirrors reflect, and how little of it may land on another zone.
A change of setting between lots leaves the mirrors' heat unchanged by construction (every zone is held at its envelope), so no
transient is computed; what is left is what knowledge and steadiness leave.
Check: the three-zone state reproduces flood17.py's figures at 15 mm. Run: python3 two17.py (some minutes). Writes two17.results.json."""
import sys, os, math, json, hashlib, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, HERE + '/../imaging')
import mirror as MH, mask17 as MK, flood17 as FL
DEPTH, RES_LEVEL, TZ_ROW, ALLOW = 0.015, FL.RES_LEVEL, FL.TZ_ROW, FL.ALLOW; DR = 0.18; DSH = 1.0 / (1.0 * MK.NA)          # contacts at 54 nm pitch: 4 nm of placement per nm of path difference
Z3 = {"y+": (0.0, MK.POLE, MK.SPOT), "y-": (0.0, -MK.POLE, MK.SPOT), "c": (0.0, 0.0, MK.SPOT)}
Z7 = dict(Z3, **{"d++": (0.5, 0.5, DR), "d+-": (0.5, -0.5, DR), "d-+": (-0.5, 0.5, DR), "d--": (-0.5, -0.5, DR)})
A0, A1 = 0.5, 0.5 * float(np.sinc(0.5)); CORNER = (A0 * A0 + A1 * A1) ** 2 / 4                                             # share of a bare mirror's light on each corner, dense contacts
def lin(v): x = MK.XS; return v - np.polyval(np.polyfit(x, v, 1), x)
def contacts(W, hh, aa):
    """Placement of contacts under the four diagonal poles, along the scan, at the nine points: from the path difference between the two corners ahead and the two behind."""
    X, Y, dx = MK.grid(hh, aa); o = []
    for p in MK.PHI:
        cx, cy = hh * math.sin(p), hh * math.cos(p); up = sum(W[np.hypot(X - cx - sx * 0.5 * aa, Y - cy - 0.5 * aa) < DR * aa].mean() for sx in (1, -1)) / 2; dn = sum(W[np.hypot(X - cx - sx * 0.5 * aa, Y - cy + 0.5 * aa) < DR * aa].mean() for sx in (1, -1)) / 2
        o.append(-(up - dn) * DSH)
    o = np.array(o); return dict(contacts=float(np.abs(o).max()), contacts_corr=float(np.abs(lin(o)).max()))
def state(zones, w, cases, deltas=(), with_contacts=True, extra=None):
    """One heat state at DEPTH: zones {name: (x, y, radius)} held at the light w[name]; cases {name: {zone: share}} are the masks it must serve."""
    T0 = MK.T_GLASS; MK.T_GLASS = DEPTH
    try:
        zs = list(zones); per = []; ex = dict(wf2=0.0, wf1=0.0, contacts=0.0, contacts_corr=0.0, W=0.0); carried = 0.0; hottest = 0.0; trims = []; tzq = 0.0; tight = (1e9, "", 0.0, "", ""); sweep = {d: (1e9, "", 0.0) for d in deltas}; first = {}
        for name, a_mm, h_mm, Pl, Ph in MH.MIRRORS:
            hh, aa = h_mm * 1e-3, a_mm * 1e-3; sol = {z: MK.solve(FL.unit(hh, aa, *zones[z]), MK.grid(hh, aa)[2]) for z in zs}; zz, dz, k = sol[zs[0]][:3]
            lift = lambda S: MH.lift(S, zz, dz, k); P = {z: RES_LEVEL * Ph * w[z] / 0.5 for z in zs}; Th = sum(P[z] * sol[z][3] for z in zs); a_ = {z: lift(Th * sol[z][3]) for z in zs}; b_ = {z: lift(sol[z][3]) for z in zs}
            ra = [FL.resid(a_[z], hh, aa, (0, 4, 8)) for z in zs]; rb = [FL.resid(b_[z], hh, aa, (0, 4, 8)) for z in zs]; tz = float(sum(x @ y for x, y in zip(ra, rb)) / sum(y @ y for y in rb))
            tzk = MK.measures(2e9 * MH.BETA * lift(Th), hh, aa)["wf"]; trim = TZ_ROW / math.sqrt(6) / tzk; trims.append(1e3 * trim); tzq += tzk ** 2; carried += sum(P.values()); hottest = max(hottest, float(Th[0].max()))
            def sens_at(d):
                out = {}
                for z in zs:
                    Wz = 2e9 * MH.BETA * (a_[z] - (tz + d) * b_[z]); m = MK.measures(Wz, hh, aa); m.update(contacts(Wz, hh, aa)); out[z] = m
                return out
            def tightest(sens):
                best = (1e9, "", 0.0, "")
                for z in zs:
                    lim, skey = min((ALLOW[key] / math.sqrt(2) / math.sqrt(6 * len(zs)) / max(sens[z][skey], 1e-12), skey) for key, skey in (("wf", "wf"), ("lines", "lines"), ("cross_shape", "cross_shape")) + ((("lines", "contacts"),) if with_contacts else ()))
                    if 100 * lim / P[z] < best[0]: best = (100 * lim / P[z], z, lim, skey)
                return best
            if extra:                                                   # light that lands outside the held zones and is NOT made up by a heater: what it adds, steadily
                Tc = sum(RES_LEVEL * Ph * sh / 0.5 * MK.solve(FL.unit(hh, aa, x_, y_, r_), MK.grid(hh, aa)[2])[3] for (x_, y_, r_, sh) in extra); dW = 1e9 * MH.BETA * (lift(2 * Th * Tc + Tc * Tc) - 2 * (tz + trim) * lift(Tc))
                m = MK.measures(dW, hh, aa); c_ = contacts(dW, hh, aa); ex["wf2"] += m["wf"] ** 2; ex["wf1"] += m["wf"]; ex["contacts"] += c_["contacts"]; ex["contacts_corr"] += c_["contacts_corr"]; ex["W"] += sum(RES_LEVEL * Ph * e_[3] / 0.5 for e_ in extra)
            sens = sens_at(trim); t = tightest(sens)
            if t[0] < tight[0]: tight = (t[0], name, t[2], t[1], t[3])
            for d in deltas:
                sd_ = sens_at(d); t = tightest(sd_)
                if t[0] < sweep[d][0]: sweep[d] = (t[0], name, t[2])
                if name == "M1": first[d] = dict(lines_nm_per_W=round(sd_["y+"]["lines"], 3), wf_nm_per_W=round(sd_["y+"]["wf"], 4))
            per.append({c: {z: {key: 0.02 * RES_LEVEL * Ph * cs.get(z, 0.0) / 0.5 * sens[z][key] for key in ("wf", "lines", "lines_corr", "contacts", "contacts_corr")} for z in zs} for c, cs in cases.items()})
        def know(key, family, linear):
            best = 0.0
            for c in cases:
                if family is not None and not c.startswith(family): continue
                v = math.sqrt(sum(sum(m[c][z][key] for m in per) ** 2 for z in zs)) if linear else math.sqrt(sum(m[c][z][key] ** 2 for m in per for z in zs)); best = max(best, v)
            return best
        out = dict(zones=len(zs), carried_W=round(carried, 1), hottest_K=round(hottest, 1), trim_mK_min=round(min(trims), 0), tz_nm_per_K=round(math.sqrt(tzq), 3), tightest_percent=round(tight[0], 2), tightest_mW=round(1e3 * tight[2], 1), tightest_mirror=tight[1], tightest_zone=tight[3], binds=tight[4])
        for tag, linr in (("quadrature", False), ("linear", True)):
            kw, kl, kc = know("wf", None, linr), know("lines_corr", "dipole", linr), know("contacts_corr", "four", linr)
            out[tag] = dict(know2_wf=round(kw, 4), know2_lines_corr=round(kl, 3), know2_contacts_corr=round(kc, 3), knowledge_percent=round(2.0 * min(ALLOW["wf"] / math.sqrt(2) / kw, ALLOW["lines"] / math.sqrt(2) / max(kl, 1e-9), ALLOW["lines"] / math.sqrt(2) / max(kc, 1e-9)), 2))
        out["sweep"] = {("%+.1f" % d): dict(tightest_percent=round(v[0], 2), tightest_mW=round(1e3 * v[2], 1), mirror=v[1], first_mirror=first.get(d)) for d, v in sweep.items()}
        if extra: out["extra"] = dict(light_W=round(ex["W"], 2), wavefront_quadrature=round(math.sqrt(ex["wf2"]), 4), wavefront_linear=round(ex["wf1"], 4), contacts_moved=round(ex["contacts"], 3), contacts_moved_after_offset_and_rotation=round(ex["contacts_corr"], 3))
        return out
    finally: MK.T_GLASS = T0
if __name__ == "__main__":
    t0 = time.time(); RES = {}; ok = True; F = json.load(open(HERE + '/flood17.results.json')); MS = json.load(open(HERE + '/../budget/missing17.results.json'))
    dip = {k: v for k, v in F["set"].items() if k.startswith("dipole") and "75%" not in k}; w3 = {z: F["useful_envelope"][z] for z in Z3}
    con = {"four diagonal poles, contacts at 54 nm pitch, dense": {z: CORNER for z in Z7 if z.startswith("d")}, "four diagonal poles, contacts a quarter as dense": {z: CORNER / 4 for z in Z7 if z.startswith("d")}}
    w7 = dict(w3, **{z: CORNER for z in Z7 if z.startswith("d")}); DELTAS = (-2.0, -1.0, -0.5, -0.2, 0.0, 0.2, 0.5, 1.0, 2.0)
    print("The contact layer: each corner of the pupil takes %.4f of a bare mirror's light with dense contacts (%.3f in all; a half-clear mask of 17 nm lines: %.3f)" % (CORNER, 4 * CORNER, sum(F["set"]["dipole, 17 nm lines, 50% clear"].values())))
    S3 = state(Z3, w3, dip, DELTAS, with_contacts=False, extra=[(Z7[z][0], Z7[z][1], DR, CORNER) for z in Z7 if z.startswith("d")]); ref = F["depth"]["15 mm"]["S2u"]; t = abs(S3["quadrature"]["know2_wf"] / ref["know2_wf"] - 1) < 0.02 and abs(S3["tightest_mW"] / (1e3 * ref["tightest_W"]) - 1) < 0.02 and abs(S3["tz_nm_per_K"] / ref["tz_nm_per_K"] - 1) < 0.02; ok &= t
    print("CHECK: three zones at 15 mm reproduce flood17.py: 2%% of zone light leaves %.4f nm (%.4f there), tightest zone %.1f mW (%.1f), 1 K of zero-expansion error %.3f nm (%.3f) -> %s   (%.0f s)" % (S3["quadrature"]["know2_wf"], ref["know2_wf"], S3["tightest_mW"], 1e3 * ref["tightest_W"], S3["tz_nm_per_K"], ref["tz_nm_per_K"], "PASS" if t else "FAIL", time.time() - t0), flush=True)
    S7 = state(Z7, w7, dict(dip, **con), DELTAS); S7n = state(Z7, w7, dict(dip, **con), with_contacts=False); RES["seven_zones_lines_only_reading"] = dict(tightest_mW=S7n["tightest_mW"], tightest_percent=S7n["tightest_percent"], binds=S7n["binds"]); RES["three_zones"] = S3; RES["seven_zones"] = S7; RES["corner_share"] = round(CORNER, 4)
    for tag, S in (("THREE ZONES (the lines' setting only)", S3), ("SEVEN ZONES (both settings)", S7)):
        q, l = S["quadrature"], S["linear"]
        print("\n%s: heat carried %.1f W over six mirrors; hottest surface %.1f K above the cooled plane; zero-expansion temperature trimmed to %.0f mK at the tightest" % (tag, S["carried_W"], S["hottest_K"], S["trim_mK_min"]))
        print("   each mask's light known zone by zone to %.2f%% (six mirrors in quadrature) or %.2f%% (added linearly: finding 8); 2%% leaves %.4f / %.4f nm of wavefront, moves lines %.3f / %.3f nm and contacts %.3f / %.3f nm" % (q["knowledge_percent"], l["knowledge_percent"], q["know2_wf"], l["know2_wf"], q["know2_lines_corr"], l["know2_lines_corr"], q["know2_contacts_corr"], l["know2_contacts_corr"]))
        print("   each zone steady to %.2f%% = %.1f mW at the tightest (%s, zone %s; what binds: %s)" % (S["tightest_percent"], S["tightest_mW"], S["tightest_mirror"], S["tightest_zone"], {"wf": "sharpness", "lines": "placement of fine lines", "contacts": "placement of contacts", "cross_shape": "sideways shape"}[S["binds"]]))
        print("   finding 9, the glass off its best temperature by -2 ... +2 K: tightest zone steadiness " + " / ".join("%.1f" % S["sweep"]["%+.1f" % d]["tightest_mW"] for d in DELTAS) + " mW; first mirror, lines per watt in one pole zone: " + " / ".join("%.2f" % S["sweep"]["%+.1f" % d]["first_mirror"]["lines_nm_per_W"] for d in DELTAS) + " nm")
    e = S3["extra"]; tau = [4 * d * d / (math.pi ** 2 * MK.KAPPA) for d in (0.015, 0.05)]; RES["third_way"] = dict(e, slowest_time_constant_s=[round(tau[0]), round(tau[1])])
    print("\nA THIRD WAY: hold the three zones only and let the contact layer's light (%.2f W over six mirrors, dense contacts) fall unheated on the corners. Settled, it adds %.4f nm of wavefront (six mirrors in quadrature; %.4f added linearly) against a row of %.3f, and moves contacts %.3f nm along the scan (%.3f after offset and rotation): a fixed shift for a given mask." % (e["light_W"], e["wavefront_quadrature"], e["wavefront_linear"], ALLOW["wf"], e["contacts_moved"], e["contacts_moved_after_offset_and_rotation"]))
    print("   it takes time to settle: the slowest time constant of glass cooled %d mm under the surface is %.0f s (%.0f s at 50 mm), so several minutes pass after a change of setting or of mask density before the shift is steady" % (15, tau[0], tau[1]))
    sw = [S7["sweep"]["%+.1f" % d]["tightest_mW"] for d in DELTAS]; RES["finding9"] = dict(seven_zones_mW=[min(sw), max(sw)], within_half_kelvin_mW=min(S7["sweep"][k]["tightest_mW"] for k in ("-0.5", "-0.2", "+0.0", "+0.2", "+0.5")), within_one_kelvin_mW=min(S7["sweep"][k]["tightest_mW"] for k in ("-1.0", "-0.5", "-0.2", "+0.0", "+0.2", "+0.5", "+1.0")), within_two_kelvin_mW=min(sw))
    f9 = RES["finding9"]; print("\nFINDING 9 as a pair of requirements (seven zones): zones steady to %.1f mW with the zero-expansion temperature known to 0.5 K; %.1f mW if to 1 K; %.1f mW if to 2 K" % (f9["within_half_kelvin_mW"], f9["within_one_kelvin_mW"], f9["within_two_kelvin_mW"]))
    # finding 10: the heaters' own light
    RES["finding10"] = {}; print("\nFINDING 10. The heaters must be able to supply all the heat of the zones the setting in use leaves dark:")
    for tag, S, dark in (("three zones", S3, min(sum(c.values()) for c in dip.values()) / sum(w3.values())), ("seven zones", S7, 0.0)):
        absorbed = S["carried_W"] * (1 - dark) if tag == "three zones" else S["carried_W"] - RES_LEVEL * sum(m[4] for m in MH.MIRRORS) * 4 * CORNER / 4 / 0.5; row = {}
        for ab in (0.3, 0.4, 0.5):
            shone = absorbed / ab; refl = shone - absorbed; row["%.0f%%" % (100 * ab)] = dict(shone_W=round(shone, 1), reflected_W=round(refl, 1), stray_ppm_onto_a_zone=round(1e3 * S["tightest_mW"] / refl, 0))
        RES["finding10"][tag] = dict(absorbed_W=round(absorbed, 1), by_absorption=row)
        print("   %s: up to %.1f W absorbed; at 30 / 40 / 50%% absorption %s W shone and %s W reflected; for a zone to stay steady to %.1f mW no more than %s parts per million of the reflected light may reach it unsteadily" % (tag, absorbed, " / ".join("%.0f" % row[k]["shone_W"] for k in row), " / ".join("%.0f" % row[k]["reflected_W"] for k in row), S["tightest_mW"], " / ".join("%.0f" % row[k]["stray_ppm_onto_a_zone"] for k in row)))
    RES["validation_ok"] = bool(ok); RES["depth_mm"] = 1e3 * DEPTH; RES["script_sha256"] = hashlib.sha256(open(__file__, 'rb').read()).hexdigest(); json.dump(RES, open(HERE + '/two17.results.json', 'w'), indent=1, sort_keys=True)
    print("\nvalidation: %s   (%.0f s)" % ("ALL PASS" if ok else "FAIL", time.time() - t0)); sys.exit(0 if ok else 1)
