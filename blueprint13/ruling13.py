#!/usr/bin/env python3
"""Chapter 3: THE AUTHOR'S RULING OF 2026-12-14 AND THE WORK IT ASKED FOR (after the second referee pass, on version 0.2).

The author, on being asked whether 14 nm lines 'do it' or the chapter keeps working at 13 nm: "yes, set the target at 13".
The question put to him was: 13 nm lines as the machine's requirement, judged with the best published resist. So:

  REQUIREMENT (the AUTHOR's ruling, not the drafter's): 13 nm lines and spaces, the resolution the maker states for its 0.33
  machines. The resist is not part of the machine: the image is judged at the blur of the best published production-class
  resist, 3.35 nm (a Gaussian sigma, calibrated by the maker on a metal-oxide resist; Maas et al. 2018). Focus 80 nm (the first
  referee's correction of 100 nm to this aperture). Overlay 1.0 nm on one table, 1.1 nm between machines (version 0.2's, the
  one tightening, which stands). A fifth to spare.

  THE BAR: calibrated on the one measured window (32 nm pitch lines, 212 nm of focus, Mack et al. 2022) with THE SAME flare as the
  requirement and THE BLUR OF THAT MEASUREMENT'S OWN RESIST - a 30 nm chemically amplified resist whose blur no source read gives
  (figures assumed in print for such resists: 2.5 to 5 nm). So the bar is swept over that blur and the result is stated as the
  blur at which 13 nm lines begin to pass. The second report (13 nm lines with about 150 nm of focus on the maker's own machine,
  Smeets et al. 2016) is printed beside it as the bar it implies.

  THE REST, REPAIRED ON ONE BASIS (second referee pass, findings 4, 6): the source is sized with the readings before a lot set by
  the BINDING row (the scale across the scan, not the reading row), iterating source -> heat in the overlay rows -> share ->
  readings -> light needed -> source until it stands still; heat on ONE operating point, the fresh and end-of-life states each
  taken from Chapter 2's matching state in proportion to the light on the wafer.

Edits no model and no other results file. Run: python3 ruling13.py (a few minutes). Writes ruling13.results.json."""
import sys, os, io, math, json, hashlib, contextlib
HERE = os.path.dirname(os.path.abspath(__file__)); BP = os.path.normpath(HERE + '/../blueprint')
for p in ("/budget", "/imaging", "/optics", "/light", "/stage", "/heat"): sys.path.insert(0, BP + p)
sys.path.insert(0, HERE)
LINES = 13.0; BLUR_BEST = 3.35; FOCUS = 80.0; ANCHOR_NM = 212.0; SMEETS_NM = 150.0; RULE = 0.20
FLARES = (0.02, 0.05); ANCHOR_BLURS = (3.0, 3.35, 3.5, 3.75, 4.0, 4.5, 5.0)
ONE = 1.0; PUBLISHED_ONE = 1.36; LOT = 25; CH2_WAFER = 1.924
HEAT = ("step of light", "same step", "heat removal by the plates", "zone steadiness", "heater powers", "heating pattern", "each mask's light")
def build():
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        import second13 as S2, anchor13 as A, pair20 as P, eleventh17 as E, light13 as L13
    R = dict(requirement=dict(lines_nm=LINES, blur_nm=BLUR_BEST, focus_nm=FOCUS, overlay_one_nm=ONE, overlay_matched_nm=1.1, fifth=RULE, ruled_by="the author, 2026-12-14",
                              rating_wph=L13.RATING, rating_dose_mJ=L13.DOSE / 10))
    ok = True; S2R = json.load(open(os.path.join(HERE, 'second13.results.json')))
    # ---------------- the image
    W13 = {f: S2.windows(A, LINES, BLUR_BEST, f) for f in FLARES}
    t1 = abs(S2.at(W13[0.05], S2R["finding1"]["calibrated"]["3.35/0.05"]["bar"]) - S2R["finding1"]["calibrated"]["3.35/0.05"]["lines13_nm"]) <= 1.0
    print("check 1: 13 nm lines at 3.35 nm / 5%% at the second review's bar reproduce its figure (%d nm) -> %s" % (S2R["finding1"]["calibrated"]["3.35/0.05"]["lines13_nm"], "PASS" if t1 else "FAIL")); ok &= t1
    sweep = {}
    for f in FLARES:
        rows = []
        for ab in ANCHOR_BLURS:
            b = S2.bar_for(S2.windows(A, 16.0, ab, f), ANCHOR_NM); r13 = S2.at(W13[f], b)
            rows.append(dict(anchor_blur_nm=ab, bar=round(b, 3), lines13_nm=round(r13), passes=bool(r13 >= FOCUS), spare_percent=round(100 * (r13 - FOCUS) / r13, 1) if r13 > 0 else None))
        thr = None
        for a_, b_ in zip(rows, rows[1:]):
            if a_["lines13_nm"] < FOCUS <= b_["lines13_nm"]: thr = a_["anchor_blur_nm"] + (b_["anchor_blur_nm"] - a_["anchor_blur_nm"]) * (FOCUS - a_["lines13_nm"]) / (b_["lines13_nm"] - a_["lines13_nm"])
        fifth = None
        for a_, b_ in zip(rows, rows[1:]):
            need = FOCUS / (1 - RULE)
            if a_["lines13_nm"] < need <= b_["lines13_nm"]: fifth = a_["anchor_blur_nm"] + (b_["anchor_blur_nm"] - a_["anchor_blur_nm"]) * (need - a_["lines13_nm"]) / (b_["lines13_nm"] - a_["lines13_nm"])
        bs = S2.bar_for(W13[f], SMEETS_NM)
        sweep["%.2f" % f] = dict(rows=rows, anchor_blur_where_13nm_passes=round(thr, 2) if thr else None, anchor_blur_for_a_fifth=round(fifth, 2) if fifth else None,
                                 in_focus=None, bar_from_2016_report=round(bs, 3), old_bar_2_0_range_nm=round(S2.at(W13[f], 2.0)), at_bar_2_0_100nm=bool(S2.at(W13[f], 2.0) >= 100))
        print("   flare %d%%: 13 nm lines pass once the anchor's resist blurs by %s nm or more (a fifth from %s nm); the 2016 report implies a bar of %.3f" % (100 * f, sweep["%.2f" % f]["anchor_blur_where_13nm_passes"], sweep["%.2f" % f]["anchor_blur_for_a_fifth"], bs))
    R["image"] = dict(sweep=sweep, note="13 nm lines at 3.35 nm blur; the bar calibrated on the 212 nm window with the same flare and the anchor's own resist blur swept; perfect optics + 0.21 nm lens error, 5th percentile of 100 trials (anchor13's construction)")
    # ---------------- the source, the overlay share and the readings, iterated on one basis
    LT = json.load(open(os.path.join(HERE, 'light13.results.json')))
    like, un, SD = P.rows_of_the_position(); tot = lambda L: [E.total(L, i, seed=29) for i in (0, 1)]
    rd = [q for q in like if q["row"].startswith("the per-wafer reading")][0]["one"][0]
    sc = [q for q in like if q["row"].startswith("scale across the scan")][0]["one"][1]; core = math.sqrt(sc ** 2 - rd ** 2)
    m6 = math.tan(math.radians(6.0)) / math.tan(math.radians(3.86)); T = ONE * (1 - RULE); Sh = L13.share()
    def at13(L, k):
        out = []
        for q in L:
            o = list(q["one"])
            if q["row"].startswith("scale across the scan"): o = [0.0, math.hypot(k * core, rd)]
            elif any(x in q["row"] for x in HEAT): o = [k * x for x in o]
            elif q["row"].startswith("mask height"): o = [m6 * x for x in o]
            out.append(dict(q, one=o))
        return out
    k0 = LT["mirror_heat_scaled"]["level_ratio"]; a0 = tot(at13(like, k0))
    t2 = all(abs(x - y) <= 0.002 for x, y in zip(a0, json.load(open(os.path.join(HERE, 'fix13.results.json')))["overlay"]["alike_at13"]))
    print("check 2: rows at version 0.2's heat factor reproduce fix13's alike figures %s -> %s" % ([round(x, 3) for x in a0], "PASS" if t2 else "FAIL")); ok &= t2
    src = 580.0; hist = []
    for it in range(8):
        cf = src * Sh; k = cf / CH2_WAFER; a = tot(at13(like, k)); u = tot(at13(un, k)); f = min(T / x for x in a)
        rd13 = f * rd; n_rd = math.ceil((PUBLISHED_ONE / rd13) ** 2)
        sc_al = f * math.hypot(k * core, rd); per_sc = math.sqrt(max(0.0, sc_al ** 2 - (k * core) ** 2)); n_sc = math.ceil((PUBLISHED_ONE / per_sc) ** 2) if per_sc > 0 else None
        n = max(n_rd, n_sc or 0); lot = [n * r / LOT for r in L13.READ]
        need = {"lots falling well": [L13.watts(r + L13.PLATE + L13.CAL + s) for r, s in zip(L13.READ, lot)],
                "a table slot idling a lot (worst listed)": [L13.watts(r + L13.PLATE + L13.CAL + s + 3600.0 / L13.RATING / LOT) for r, s in zip(L13.READ, lot)]}
        worst = max(need["a table slot idling a lot (worst listed)"]); new = 10.0 * math.ceil(worst / (1 - RULE) / (Sh * L13.EOL) / 10.0)
        hist.append(dict(source_W=src, heat_factor=round(k, 3), alike=[round(x, 3) for x in a], share=round(f, 4), readings_reading_row=n_rd, readings_scale_row=n_sc, source_next_W=new))
        print("   iteration %d: source %d W -> heat x%.3f, alike %.3f / %.3f nm, share %.4f, readings %d (reading row %d, scale row %s) -> source %d W" % (it, src, k, *a, f, n, n_rd, n_sc, new))
        if new == src: break
        src = new
    t3 = hist[-1]["source_next_W"] == hist[-1]["source_W"]; print("check 3: the source stands still -> %s" % ("PASS" if t3 else "FAIL")); ok &= t3
    ce, cf = src * Sh * L13.EOL, src * Sh; cl = src * Sh * 0.0049 / 0.00519 * L13.EOL; v_f, v_e = cf / (L13.DOSE * L13.WIDTH), ce / (L13.DOSE * L13.WIDTH)
    W = need["a table slot idling a lot (worst listed)"]
    R["light"] = dict(iterations=hist, source_W=src, laser_kW=round(L13.LASER_KW_PER_W * src, 1), readings_before_lot=n, binding_row="scale across the scan" if (n_sc or 0) >= n_rd else "the per-wafer reading",
                      reading_allotted_nm=round(rd13, 3), scale_row_one_reading_nm=round(per_sc * math.sqrt(10), 3), gap_vs_published=round(PUBLISHED_ONE / (per_sc * math.sqrt(10)), 2),
                      needed_W={k_: [round(x, 3) for x in v] for k_, v in need.items()}, ceiling_W=dict(fresh=round(cf, 3), end_of_life=round(ce, 3)),
                      spare_worst=[round(100 * (ce - max(W)) / ce, 1), round(100 * (ce - min(W)) / ce, 1)], low_share=dict(share_percent=0.49, ceiling_W=round(cl, 3), spare_worst=round(100 * (cl - max(W)) / cl, 1)),
                      speed=dict(fresh=round(v_f, 3), end_of_life=round(v_e, 3)), dose_window_shortest=dict(ms=round(1e3 * L13.STRIP / v_f, 2), pulses_50kHz=round(L13.STRIP / v_f * 5e4)),
                      illuminator_floor_percent=round(100 * 0.66 * max(W) / ce, 1))
    R["overlay"] = dict(heat_factor=round(k, 3), alike=[round(x, 3) for x in a], unlike=[round(x, 3) for x in u], target=T, common_share=round(f, 4),
                        heat_rows_of_chapter2=round(f * k, 3), mask_height_of_chapter2=round(f * m6, 3), other_rows_of_chapter2=round(f, 3))
    # ---------------- heat on one operating point
    H = json.load(open(BP + '/heat/leaf20.results.json')); fr, eol = H["leaf"], H["end_of_life"]; rf, re_ = cf / CH2_WAFER, ce / CH2_WAFER
    mk = eol["mask"]; allowed = [x * (1 - mk["correction_percent"] / 100) for x in mk["raw_nm"]]
    raw_f = [x * rf for x in mk["fresh"]["new_nm"]]; allowed_f = [x * (1 - mk["fresh"]["correction_new_percent"] / 100) for x in mk["fresh"]["new_nm"]]
    raw_e = [x * re_ for x in mk["raw_nm"]]
    R["heat"] = dict(note="taken in proportion to the light on the wafer from Chapter 2's matching state (fresh: leaf zones at the ceiling; end of life: the same at the end of mirror life); the zone figure taken inversely, which is unchecked",
                     fresh=dict(ratio=round(rf, 3), carried_W=round(fr["carried_W"] * rf, 1), zone_mW=round(fr["zone_mW"] / rf, 2)),
                     end_of_life=dict(ratio=round(re_, 3), carried_W=round(eol["state"]["carried_W"] * re_, 1), zone_mW=round(eol["state"]["zone_mW"] / re_, 2)),
                     mask=dict(raw_fresh_nm=[round(x, 3) for x in raw_f], raw_end_of_life_nm=[round(x, 3) for x in raw_e],
                               correction_needed_percent=round(100 * max(1 - af / x for af, x in zip(allowed_f, raw_f)), 1)))
    R["heat"]["binding"] = "fresh" if R["heat"]["fresh"]["zone_mW"] <= R["heat"]["end_of_life"]["zone_mW"] else "end_of_life"
    R["validation_ok"] = bool(ok); return R
if __name__ == "__main__":
    R = build(); I = R["image"]["sweep"]; Lg = R["light"]; O = R["overlay"]; H = R["heat"]
    print("\nIMAGE, 13 nm lines at %.2f nm blur, 80 nm of focus:" % BLUR_BEST)
    for f, s in I.items():
        print("  flare %s: " % f + "; ".join("anchor blur %.2f -> bar %.3f, %d nm %s" % (r["anchor_blur_nm"], r["bar"], r["lines13_nm"], "PASS" if r["passes"] else "fail") for r in s["rows"]))
        print("     passes from anchor blur %s nm (a fifth from %s nm); bar from the 2016 report %.3f; at the old bar 2.0: %d nm" % (s["anchor_blur_where_13nm_passes"], s["anchor_blur_for_a_fifth"], s["bar_from_2016_report"], s["old_bar_2_0_range_nm"]))
    print("LIGHT: source %d W (laser %.1f kW), %d readings before a lot (binding: %s; one reading %.3f nm, %.2fx finer than published); spare worst %s%%, at 0.49%% share %.1f%%; speed %.3f / %.3f m/s; dose window %.2f ms, %d pulses" % (
        Lg["source_W"], Lg["laser_kW"], Lg["readings_before_lot"], Lg["binding_row"], Lg["scale_row_one_reading_nm"], Lg["gap_vs_published"], Lg["spare_worst"], Lg["low_share"]["spare_worst"], Lg["speed"]["fresh"], Lg["speed"]["end_of_life"], Lg["dose_window_shortest"]["ms"], Lg["dose_window_shortest"]["pulses_50kHz"]))
    print("OVERLAY at heat x%.3f: alike %.3f / %.3f, unlike %.3f / %.3f; share %.4f (heat rows %.3f, mask height %.3f, others %.3f of Chapter 2's)" % (O["heat_factor"], *O["alike"], *O["unlike"], O["common_share"], O["heat_rows_of_chapter2"], O["mask_height_of_chapter2"], O["other_rows_of_chapter2"]))
    print("HEAT: fresh %s; end of life %s; binding %s; mask correction needed %.1f%%" % (H["fresh"], H["end_of_life"], H["binding"], H["mask"]["correction_needed_percent"]))
    R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest()
    if not R["validation_ok"]: sys.exit("CHECKS FAILED - nothing written")
    json.dump(R, open(os.path.join(HERE, 'ruling13.results.json'), 'w'), indent=1, sort_keys=True); print("wrote ruling13.results.json")
