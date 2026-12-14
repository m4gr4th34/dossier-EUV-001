#!/usr/bin/env python3
"""Chapter 3, version 0.2: THE REPAIRS AFTER THE FIRST REFEREE PASS, AND THE REQUIREMENT RE-READ AGAINST THE TYPICAL USE.

At the author's direction (2026-12-13: 'do deep research on what the typical use case is, and use that to decide how to fix this') the
requirement of ledger Y3 is re-read against what 0.33-NA machines are reported to do in production (expedition/research_notes/
typical_use_13nm_2026-12-13.md). The decisions are the DRAFTER's under that direction, made AFTER version 0.1 failed its review, and
are recorded as such with the facts against them; every old figure is printed beside its new one.
  R1 LINES: the production pair - 14 nm lines (28 nm pitch, the finest single exposure reported) over contacts at 36-40 nm pitch -
     is what the machine must print; 13 nm lines (the maker's stated resolution) are carried as a RATING CASE, scored, not required.
  R2 FOCUS: 80 nm - Chapter 2's 140 nm scaled by (0.25/0.33)^2, the stated rule applied at the target aperture (finding 3); 20 nm
     above the maker's '< 60 nm' focus control for the NXE:3400B. 100 nm printed beside.
  R3 THE BAR, CHECKED AGAINST A MEASUREMENT (anchor13.py): the old bar (NILS >= 2.0 after blur) forbids 28 nm pitch lines that
     production prints; the published 10%-latitude criterion (NILS >= 1.0 on the model's two-beam image) lets the model claim 320 nm
     where imec measured 212 nm. The bar at which THIS model reproduces the one measured 10%-latitude window (212 nm at 32 nm pitch,
     blur 3.35 nm, flare 5%) is about 1.8: adopted as the CALIBRATED bar, the old 2.0 printed beside. One anchor; its line-width
     tolerance and resist are not stated in what was read.
  R4 BLUR: 3 nm (the low end of the 3-5 nm sigma reported); 3.35 nm (the one calibrated metal-oxide figure) printed beside.
  R5 OVERLAY: 1.0 nm on one table (the maker's one-table figure is tighter than its matched one on every machine that gives both; its
     newest is <= 0.8 / 0.9 nm), 1.1 nm matched; a fifth to spare -> 0.80 nm; the pair scored two ways (machine's part vs 1.0, whole
     vs 1.7 nm on product), counted under neither. TIGHTER than version 0.1's 1.1 nm (finding 7).
THE REPAIRS (findings of the first pass): heat rows at the 13 nm light level and the mask-height row at 6 degrees before allotting
(1, 2); the readings before a lot counted in light, the steady-state reading and the scale row's need (4); one operating point - the
dose window at the shortest (fresh-mirror) window (6); mirror heat scaled from Chapter 2's leaf state at end of mirror life (8); the
tables' figures from Chapter 2's 1000-seed run at 0.370 m/s with the 100 ppm force allowance (9; within 1% of this speed); the low
end of the inferred light share printed (10); the pair's fixed difference as a bias (11).
CHECKS: 1 Chapter 2's 34 rows reproduce 1.295 / 1.343 nm; 2 heat and mask-height scaling reproduce review13's figures (1.377 / 1.391);
3 the light model reproduces light13's need with ten readings; 4 the calibrated bar reproduces 212 nm at 32 nm pitch within two steps
of the focus grid (20 nm). Run: python3 fix13.py (about four minutes). Writes fix13.results.json."""
import sys, os, io, math, json, hashlib, contextlib
HERE = os.path.dirname(os.path.abspath(__file__)); BP = os.path.normpath(HERE + '/../blueprint')
for p in ("/budget", "/imaging", "/optics", "/light", "/stage", "/heat"): sys.path.insert(0, BP + p)
sys.path.insert(0, HERE)
import numpy as np
ONE, MATCHED, PRODUCT, RULE = 1.0, 1.1, 1.7, 0.20
FOCUS, FOCUS_OLD = 80.0, 100.0; BAR_CAL, BAR_OLD = 1.8, 2.0; BLUR, BLUR_HI = 3.0, 3.35
MASKS = 0.354; SEM = (0.3, 0.4); PUBLISHED_ONE = 1.36; LOT = 25
def build():
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        import pair20 as P, eleventh17 as E, light13 as L13, anchor13 as A, gate13 as G
    ok = True; R = dict(requirement=dict(lines_nm=14.0, rating_case_nm=13.0, contacts_pitch_nm=[36.0, 40.0], focus_nm=FOCUS, focus_old_nm=FOCUS_OLD, bar=BAR_CAL, bar_old=BAR_OLD,
                                         blur_nm=BLUR, blur_high_nm=BLUR_HI, overlay_one_nm=ONE, overlay_matched_nm=MATCHED, product_nm=PRODUCT, fifth=RULE, rating_wph=L13.RATING, rating_dose_mJ=L13.DOSE / 10))
    LT = json.load(open(os.path.join(HERE, 'light13.results.json'))); RV = json.load(open(os.path.join(HERE, 'review13.results.json')))
    like, un, SD = P.rows_of_the_position(); tot = lambda L: [E.total(L, i, seed=29) for i in (0, 1)]
    a0 = [E.total(like, i) for i in (0, 1)]; t1 = [round(x, 3) for x in a0] == [1.295, 1.343]
    print("1. Chapter 2's rows on Chapter 2's own draw: %.3f / %.3f nm (on file 1.295 / 1.343; the figures below use review13's draw, seed 29) -> %s" % (*a0, "PASS" if t1 else "FAIL")); ok &= t1
    # ---------------- overlay, rows at the 13 nm level
    k = LT["mirror_heat_scaled"]["level_ratio"]; rd = [q for q in like if q["row"].startswith("the per-wafer reading")][0]["one"][0]
    sc = [q for q in like if q["row"].startswith("scale across the scan")][0]["one"][1]; core = math.sqrt(sc ** 2 - rd ** 2)
    HEAT = ("step of light", "same step", "heat removal by the plates", "zone steadiness", "heater powers", "heating pattern", "each mask's light")
    m6 = math.tan(math.radians(6.0)) / math.tan(math.radians(3.86))
    def at13(L):
        out = []
        for q in L:
            o = list(q["one"])
            if q["row"].startswith("scale across the scan"): o = [0.0, math.hypot(k * core, rd)]
            elif any(x in q["row"] for x in HEAT): o = [k * x for x in o]
            elif q["row"].startswith("mask height"): o = [m6 * x for x in o]
            out.append(dict(q, one=o))
        return out
    L13r, U13r = at13(like), at13(un); a13 = tot(L13r); u13 = tot(U13r)
    t2 = all(abs(x - y) <= 0.02 * y for x, y in zip(a13, RV["compared"]["layers alike, heat scaled, mask height at 6 degrees"]["mine"]))
    print("2. rows at the 13 nm level: alike %.3f / %.3f nm (review13: %s) -> %s" % (*a13, RV["compared"]["layers alike, heat scaled, mask height at 6 degrees"]["mine"], "PASS" if t2 else "FAIL")); ok &= t2
    T = ONE * (1 - RULE); f = min(T / x for x in a13); held = [q for q in L13r if q["status"] != "ALLOWANCE"]; h13 = tot(held)
    rd13 = f * rd; n_lot = math.ceil((PUBLISHED_ONE / rd13) ** 2); one10 = rd13 * math.sqrt(10)
    sc_need = math.sqrt(max(0.0, (f * math.hypot(k * core, rd)) ** 2 - (k * core) ** 2)) * math.sqrt(10) if f * math.hypot(k * core, rd) > k * core else 0.0
    rows = [dict(row=q["row"], status=q["status"], kind=q["kind"], chapter2=[round(x, 3) for x in p["one"]], at13=[round(x, 3) for x in q["one"]], allotted=[round(f * x, 3) for x in q["one"]],
                 scaled=("heat x%.3f" % k) if any(x in q["row"] for x in HEAT) else ("mask angle x%.3f" % m6) if q["row"].startswith("mask height") else ("heat in the scale row" if q["row"].startswith("scale across the scan") else ""))
            for q, p in zip(L13r, like)]
    F = json.load(open(BP + '/imaging/fixed20.results.json'))["new"]
    fx = [max(F[kk]["along"]["at17"]["machine3_p90"] for kk in ("f2", "f3")), max(F[kk]["across"]["at17"]["machine3_p90"] for kk in ("f2", "f3"))]
    fb = min((T - x) / u for x, u in zip(fx, u13)); fq = min(math.sqrt(T ** 2 - x ** 2) / u for x, u in zip(fx, u13))
    whole = [[round(math.sqrt((fb * u) ** 2 + MASKS ** 2) + x + s, 3) for s in SEM] for x, u in zip(fx, u13)]
    R["overlay"] = dict(alike_at13=[round(x, 3) for x in a13], unlike_at13=[round(x, 3) for x in u13], target=T, common_share=round(f, 4), share_by_direction=[round(T / x, 4) for x in a13],
                        held_at13=[round(x, 3) for x in h13], picked_only_possible=bool(max(h13) < T), heat_factor=round(k, 3), mask_angle_factor=round(m6, 3), rows=rows,
                        reading=dict(allotted=round(rd13, 3), readings_before_lot=n_lot, one_reading_in_ten_average=round(one10, 3), gap=round(PUBLISHED_ONE / one10, 2), scale_row_one_reading=round(sc_need, 3) if sc_need else None),
                        pair=dict(fixed_p90_at17=fx, share_bias=round(fb, 4), share_quadrature=round(fq, 4), whole_at_bias_share=whole, unlike_at_bias_share=[round(fb * u, 3) for u in u13], alike_at_bias_share=[round(fb * x, 3) for x in a13]),
                        v01=dict(common_share=0.6553, target=0.88))
    # ---------------- light, with the readings before a lot and one operating point
    S = L13.share(); Sl = S * 0.0049 / 0.00519 * 1.0  # low end of the inferred share, as Chapter 2's H4 (0.49%) against the allotted 0.519%
    lot = [n_lot * r / LOT for r in L13.READ]
    cases = {"lots falling well": [r + L13.PLATE + L13.CAL + s for r, s in zip(L13.READ, lot)], "a table slot idling a lot (worst listed)": [r + L13.PLATE + L13.CAL + s + 3600.0 / L13.RATING / LOT for r, s in zip(L13.READ, lot)]}
    old = [L13.watts(r + L13.PLATE + L13.CAL + 10 * r / LOT + 3600.0 / L13.RATING / LOT) for r in L13.READ]; t3 = [round(x, 3) for x in old] == LT["needed_W"][list(LT["needed_W"])[1]]
    print("3. light model with ten readings: %.3f-%.3f W (light13 %s) -> %s" % (*old, LT["needed_W"][list(LT["needed_W"])[1]], "PASS" if t3 else "FAIL")); ok &= t3
    need = {k_: [L13.watts(c) for c in v] for k_, v in cases.items()}; worst = max(need["a table slot idling a lot (worst listed)"])
    ceil = worst / (1 - RULE); src = 10.0 * math.ceil(ceil / (S * L13.EOL) / 10.0); ce, cf = src * S * L13.EOL, src * S; cl = src * Sl * L13.EOL
    v_f, v_e = cf / (L13.DOSE * L13.WIDTH), ce / (L13.DOSE * L13.WIDTH)
    R["light"] = dict(readings_before_lot=n_lot, lot_cost_s=[round(x, 3) for x in lot], needed_W={k_: [round(x, 3) for x in v] for k_, v in need.items()}, ceiling_for_fifth_W=round(ceil, 3), source_W=src,
                      source_v01_W=LT["source_W"], laser_kW=round(L13.LASER_KW_PER_W * src, 1), ceiling_W=dict(fresh=round(cf, 3), end_of_life=round(ce, 3)),
                      spare_worst=[round(100 * (ce - max(need["a table slot idling a lot (worst listed)"])) / ce, 1), round(100 * (ce - min(need["a table slot idling a lot (worst listed)"])) / ce, 1)],
                      low_share=dict(share_percent=0.49, ceiling_W=round(cl, 3), spare_worst=round(100 * (cl - worst) / cl, 1)),
                      speed=dict(fresh=round(v_f, 3), end_of_life=round(v_e, 3)),
                      dose_window_shortest=dict(ms=round(1e3 * L13.STRIP / v_f, 2), pulses_50kHz=round(L13.STRIP / v_f * 5e4)), dose_policy="the source runs at full power over the mirrors' life and the scan slows as the mirrors lose light; the dose window is shortest with fresh mirrors and is stated there",
                      illuminator_floor_percent=round(100 * 0.66 * worst / ce, 1))
    # ---------------- heat, scaled from Chapter 2's leaf state at end of mirror life (wafer at 1.924 W)
    H = json.load(open(BP + '/heat/leaf20.results.json'))["end_of_life"]; kk = cf / 1.924
    R["heat"] = dict(ratio=round(kk, 3), carried_W=round(H["state"]["carried_W"] * kk, 1), zone_mW=round(H["state"]["zone_mW"] / kk, 2), mask_raw_nm=[round(x * kk, 3) for x in H["mask"]["raw_nm"]],
                     note="SCALED, not modelled: Chapter 2's leaf heaters at the end of mirror life (40.7 W, 3.7 mW a zone at 1.924 W on the wafer) taken in proportion to the light on the wafer at the fresh ceiling; the zone figure taken inversely, which is unchecked")
    # ---------------- tables: Chapter 2's 1000-seed figures at 0.370 m/s with the 100 ppm allowance
    SE = json.load(open(BP + '/budget/seeds17.results.json')); R["tables"] = dict(source="Chapter 2, budget/seeds17.py, 1000 seeds, 0.370 m/s, 100 ppm", speed_here=round(v_f, 3), within_percent=round(100 * abs(v_f - 0.370) / 0.370, 1),
                                                                                    wafer_one=SE["series"]["1000"]["wafer_one"], mask_one=SE["series"]["1000"]["mask_one"], rows=[SE["fresh_rows"]["along"], SE["fresh_rows"]["across"]])
    # ---------------- the image against the calibrated bar
    bars = (BAR_CAL, BAR_OLD, 1.0); anch = A.window(16.0, BLUR_HI, 0.05, 0.21, bars=bars)
    t4 = abs(anch["range_p5"]["%.1f" % BAR_CAL] - 212) <= 20
    print("4. calibrated bar %.1f reproduces the measured window: %s nm against 212 -> %s" % (BAR_CAL, anch["range_p5"]["%.1f" % BAR_CAL], "PASS" if t4 else "FAIL")); ok &= t4
    print("ALL PASS" if ok else "CHECKS FAILED - do not use")
    if not ok: sys.exit(1)
    img = {}
    for hp in (14.0, 13.0):
        for b in (BLUR, BLUR_HI):
            for fl in (0.02, 0.05):
                w = A.window(hp, b, fl, 0.21, bars=bars); img["%.0f/%.2f/%.2f" % (hp, b, fl)] = dict(in_focus=w["in_focus"], cal=w["range_p5"]["%.1f" % BAR_CAL], old=w["range_p5"]["%.1f" % BAR_OLD], ten_pct=w["range_p5"]["1.0"],
                                                                                         passes_cal_80=bool(w["range_p5"]["%.1f" % BAR_CAL] >= FOCUS), passes_old_100=bool(w["range_p5"]["%.1f" % BAR_OLD] >= FOCUS_OLD))
    R["image"] = dict(anchor_32nm_pitch=anch, lines=img, contacts={"%d" % p: G.contacts(0.33, float(p)) for p in (36, 40, 48)})
    R["validation_ok"] = True; return R
if __name__ == "__main__":
    R = build(); O, Lg, I = R["overlay"], R["light"], R["image"]
    print("\nIMAGE (perfect optics + 0.21 nm, every allowance, 5th percentile): range above the calibrated bar %.1f / the old bar %.1f" % (BAR_CAL, BAR_OLD))
    for k_, v in I["lines"].items(): print("   %s (lines nm / blur / flare): in focus %.2f, %d / %d nm (need %d / %d) -> %s / %s" % (k_, v["in_focus"], v["cal"], v["old"], FOCUS, FOCUS_OLD, "pass" if v["passes_cal_80"] else "fail", "pass" if v["passes_old_100"] else "fail"))
    for p, c in I["contacts"].items(): print("   contacts %s nm pitch: in focus %s, with allowances at 50 nm %s (bar 2.0) -> %s" % (p, c["in_focus"], c["allowances_50nm"], "pass" if c["passes"] else "fail"))
    print("OVERLAY vs %.2f nm: rows at the 13 nm level %.3f / %.3f nm alike, %.3f / %.3f unlike; common share %.3f (v0.1: 0.655 at 0.88); the 16 not picked alone %.3f / %.3f (picked-only possible: %s)" % (O["target"], *O["alike_at13"], *O["unlike_at13"], O["common_share"], *O["held_at13"], O["picked_only_possible"]))
    r = O["reading"]; print("   reading allotted %.3f nm: %d readings before a lot, or one reading %.3f nm in a ten-average (%.2fx finer than published); scale row needs %s nm" % (r["allotted"], r["readings_before_lot"], r["one_reading_in_ten_average"], r["gap"], r["scale_row_one_reading"]))
    p = O["pair"]; print("   pair: share %.3f with the fixed difference as a bias (%.3f in quadrature); whole pair %s / %s nm vs 1.36" % (p["share_bias"], p["share_quadrature"], p["whole_at_bias_share"][0], p["whole_at_bias_share"][1]))
    print("LIGHT: %d readings before a lot; need %s W; source %d W (v0.1 %d), laser %.1f kW; spare worst %s%%; at the 0.49%% share %.1f%%; speed %.3f / %.3f m/s; shortest dose window %.2f ms, %d pulses" % (
          Lg["readings_before_lot"], Lg["needed_W"], Lg["source_W"], Lg["source_v01_W"], Lg["laser_kW"], Lg["spare_worst"], Lg["low_share"]["spare_worst"], Lg["speed"]["fresh"], Lg["speed"]["end_of_life"], Lg["dose_window_shortest"]["ms"], Lg["dose_window_shortest"]["pulses_50kHz"]))
    h = R["heat"]; print("HEAT, scaled x%.3f from Chapter 2's end-of-life leaf state: %.1f W, zones %.2f mW; mask raw %s nm" % (h["ratio"], h["carried_W"], h["zone_mW"], h["mask_raw_nm"]))
    R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest()
    json.dump(R, open(os.path.join(HERE, 'fix13.results.json'), 'w'), indent=1, sort_keys=True); print("wrote fix13.results.json")
