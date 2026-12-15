#!/usr/bin/env python3
"""Chapter 4, run 2: LIGHT, OVERLAY AND HEAT, TOP-DOWN AND ON ONE BASIS, against the requirement of ledger V3 (fixed before any of
this was computed): a rating of 131 wafers an hour at 50 mJ/cm2 (three quarters of the maker's 175 for the EXE:5200B, the fraction the
author took for the 17 nm and 13 nm machines); overlay 0.7 nm (the maker's one figure for the EXE:5200B, kind not stated, read here as
layers alike on one wafer table, the tighter reading) with a fifth to spare (0.56 nm); a fifth to spare on light.

THE METHOD IS CHAPTER 3's, CALLED, NOT COPIED: blueprint13/light13.py's time model and light chain (its module constants swapped inside
a context and put back), Chapter 2's 34 overlay rows at the position it reached (blueprint/budget/pair20.py's rows_of_the_position(),
blueprint/budget/eleventh17.py's draw and total), and the coupled loop of blueprint13/ruling13.py: source -> light at the wafer -> heat
rows of the overlay budget scaled in proportion to that light -> the common share every row must take for a fifth -> the readings
through the optics needed before a lot, sized on the BINDING row (the scale across the scan) at the one published reading, 1.36 nm ->
their time -> the light needed -> the source, until the source stands still. NO ROW IS A FIGURE FOR AN 8 nm MACHINE: every row is
Chapter 2's 17 nm machine's, scaled.

WHAT CHANGES FROM CHAPTER 3, EACH IN WORDS:
- the projection optics has EIGHT mirrors, not six (the makers' high-NA patents claim eight; ledger V1): the chain gains two factors
  of 0.67; the end-of-life loss covers thirteen reflections (four in the illuminator, the mask, eight), not eleven;
- the field is HALF as long along the scan (26 x 16.5 mm, anamorphic optics), so a wafer takes 192 fields, not 96 (the maker: 'twice as
  many exposures');
- the dose is 50 mJ/cm2, not 30;
- the mask's height error moves the image by tan(chief ray) / reduction: 6 degrees at 8x against Chapter 2's 3.86 degrees at 4x, a
  factor 0.778, put on that row.
WHAT STAYS A STAND-IN: the strip's arc (26 mm radius, Chapter 3's stand-in design), the step time between fields, the 4 s exchange,
the per-wafer costs (reading 0.16-0.84 s, plate 0.10 s, calibration 0.2 s), the illuminator's 66% (an allocation with no source), the
heat scaled in proportion to light (NOT modelled), the central obscuration of the pupil (no light factor given to it: NOT counted).
WHAT IS NEW AND NOT MODELLED: the mask table moves EIGHT times as fast as the wafer along the scan (the 8x reduction), against four times
in every earlier chapter: its speed and acceleration are printed as requirements, not simulated.

CHECKS: 1 with Chapter 3's constants the loop reproduces ruling13.py's source, readings and alike figures; 2 the chain with six mirrors
and Chapter 3's values reproduces light13's share; 3 the source stands still; 4 watts and wafers an hour invert at the rating.
Run: python3 budget8.py (a few minutes). Writes budget8.results.json."""
import sys, os, io, math, json, hashlib, contextlib
HERE = os.path.dirname(os.path.abspath(__file__)); BP = os.path.normpath(HERE + '/../blueprint'); B13 = os.path.normpath(HERE + '/../blueprint13')
for p in ("/budget", "/imaging", "/optics", "/light", "/stage", "/heat"): sys.path.insert(0, BP + p)
sys.path.insert(0, B13)
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    import light13 as L13, pair20 as P, eleventh17 as E
RATING8, DOSE8, FIELDS8, FIELD8 = 131.0, 500.0, 192, 0.0165
ONE8, RULE, PUBLISHED_ONE, LOT, CH2_WAFER = 0.7, 0.20, 1.36, 25, 1.924
CHAIN8 = [c for c in L13.CHAIN if not c[0].startswith("six projection")] + [("eight projection mirrors at 67% each", 0.67 ** 8, "eight, as the makers' high-NA patents claim; ledger V1")]
EOL8 = 0.99 ** 13
M8 = (math.tan(math.radians(6.0)) / 8.0) / (math.tan(math.radians(3.86)) / 4.0)
HEAT = ("step of light", "same step", "heat removal by the plates", "zone steadiness", "heater powers", "heating pattern", "each mask's light")
ACCELS = (20.0, 40.0, 80.0)
HEAT_Q = (1.0, 0.7, 0.5, 0.35, 0.25, 0.15)
import budget as LB
@contextlib.contextmanager
def machine(rating, dose, fields, field, chain, eol, accel=20.0):
    """light13's constants and its step time (blueprint/light/budget.py per_field at the wafer table's acceleration) swapped and put back."""
    keep = (L13.RATING, L13.DOSE, L13.FIELDS, L13.FIELD, L13.CHAIN, L13.EOL, L13.step)
    L13.RATING, L13.DOSE, L13.FIELDS, L13.FIELD, L13.CHAIN, L13.EOL = rating, dose, fields, field, chain, eol
    L13.step = lambda v=0.30, a=accel: LB.per_field(v, a=a, L=0.0)
    try: yield
    finally: L13.RATING, L13.DOSE, L13.FIELDS, L13.FIELD, L13.CHAIN, L13.EOL, L13.step = keep
def W_(cost):
    """light13.watts with the rating and dose passed explicitly: its defaults were bound when light13 was imported (Chapter 3's 120 wph
    and 30 mJ/cm2) and do NOT follow the constants machine() swaps in - check 4 caught this on the first run."""
    return L13.watts(cost, target=L13.RATING, dose=L13.DOSE)
def P_(P, cost): return L13.wph(P, cost, dose=L13.DOSE)
def loop(one, mask_factor, src0, seed=29, heat_q=1.0):
    """ruling13.py's coupled loop, with the overlay target and the mask-height factor as arguments; light13's constants as set by machine()."""
    like, un, SD = P.rows_of_the_position(); tot = lambda L: [E.total(L, i, seed=seed) for i in (0, 1)]
    rd = [q for q in like if q["row"].startswith("the per-wafer reading")][0]["one"][0]
    sc = [q for q in like if q["row"].startswith("scale across the scan")][0]["one"][1]; core = math.sqrt(sc ** 2 - rd ** 2)
    T = one * (1 - RULE); Sh = L13.share(L13.CHAIN)
    def at(L, k):
        out = []
        for q in L:
            o = list(q["one"])
            if q["row"].startswith("scale across the scan"): o = [0.0, math.hypot(k * core, rd)]
            elif any(x in q["row"] for x in HEAT): o = [heat_q * k * x for x in o]
            elif q["row"].startswith("mask height"): o = [mask_factor * x for x in o]
            out.append(dict(q, one=o))
        return out
    core = heat_q * core; src = src0; hist = []
    for it in range(12):
        cf = src * Sh; k = cf / CH2_WAFER; a = tot(at(like, k)); u = tot(at(un, k)); f = min(T / x for x in a)
        rdx = f * rd; n_rd = math.ceil((PUBLISHED_ONE / rdx) ** 2)
        sc_al = f * math.hypot(k * core, rd); per_sc = math.sqrt(max(0.0, sc_al ** 2 - (k * core) ** 2)); n_sc = math.ceil((PUBLISHED_ONE / per_sc) ** 2) if per_sc > 0 else None
        n = max(n_rd, n_sc or 0); lot = [n * r / LOT for r in L13.READ]
        need = {"lots falling well": [W_(r + L13.PLATE + L13.CAL + s) for r, s in zip(L13.READ, lot)],
                "a table slot idling a lot (worst listed)": [W_(r + L13.PLATE + L13.CAL + s + 3600.0 / L13.RATING / LOT) for r, s in zip(L13.READ, lot)]}
        worst = max(need["a table slot idling a lot (worst listed)"]); feasible = all(x > 0 for v_ in need.values() for x in v_) and per_sc > 0
        new = 10.0 * math.ceil(worst / (1 - RULE) / (Sh * L13.EOL) / 10.0) if feasible else None
        hist.append(dict(source_W=src, heat_factor=round(k, 3), alike=[round(x, 3) for x in a], unlike=[round(x, 3) for x in u], share=round(f, 4), readings_reading_row=n_rd, readings_scale_row=n_sc,
                         heat_core_nm=round(k * core, 3), scale_row_allotted_nm=round(sc_al, 3), source_next_W=new))
        reason = None if feasible else ("heat: the heat part of the cross-scan scale row exceeds its whole allotment" if per_sc <= 0 else "time: the per-wafer time runs out before the light needed is finite")
        hist[-1]["reason"] = reason if reason else ("diverged: the source passes 20 kW" if (new or 0) > 20000 else None)
        if new is None or new == src or new > 20000: break
        src = new
    conv = hist[-1]["source_next_W"] == hist[-1]["source_W"]
    return dict(converged=conv, hist=hist, src=src, need=need, n=n, n_rd=n_rd, n_sc=n_sc, k=k, a=a, u=u, f=f, rd=rdx, per_sc=per_sc, core=core, Sh=Sh, T=T)
def build():
    ok = True; R13 = json.load(open(B13 + '/ruling13.results.json')); L13R = json.load(open(B13 + '/light13.results.json'))
    m6 = math.tan(math.radians(6.0)) / math.tan(math.radians(3.86))
    with machine(L13.RATING, L13.DOSE, L13.FIELDS, L13.FIELD, L13.CHAIN, L13.EOL):
        c3 = loop(1.0, m6, 580.0)
    t1 = c3["src"] == R13["light"]["source_W"] and c3["n"] == R13["light"]["readings_before_lot"] and [round(x, 3) for x in c3["a"]] == R13["overlay"]["alike"]
    print("1. Chapter 3's constants: source %d W, %d readings, alike %.3f / %.3f nm (ruling13: %d W, %d, %s) -> %s" % (c3["src"], c3["n"], *c3["a"], R13["light"]["source_W"], R13["light"]["readings_before_lot"], R13["overlay"]["alike"], "PASS" if t1 else "FAIL")); ok &= t1
    s6 = L13.share(L13.CHAIN); s8 = L13.share(CHAIN8); t2 = abs(100 * s6 - 0.519) < 0.0006 and abs(s8 / s6 - 0.67 ** 2) < 1e-12
    print("2. the chain as Chapter 3 has it: %.4f%% (0.519%% on file); with eight mirrors %.4f%% = x0.67^2 -> %s" % (100 * s6, 100 * s8, "PASS" if t2 else "FAIL")); ok &= t2
    sweep = []
    for hq in HEAT_Q:
        for acc in ACCELS:
            with machine(RATING8, DOSE8, FIELDS8, FIELD8, CHAIN8, EOL8, acc):
                cc = loop(ONE8, M8, 1000.0, heat_q=hq); h = cc["hist"][-1]
                sweep.append(dict(heat_q=hq, accel_m_s2=acc, mask_accel_m_s2=8 * acc, step_s=round(L13.step(), 4), converged=cc["converged"], source_W=h["source_W"] if cc["converged"] else None,
                                  readings=cc["n"], alike=h["alike"], heat_factor=h["heat_factor"], heat_core_nm=h["heat_core_nm"], scale_row_allotted_nm=h["scale_row_allotted_nm"], iterations=len(cc["hist"]), reason=h.get("reason"),
                                  sources_tried=[x["source_W"] for x in cc["hist"]]))
                print("   heat corrections at %.2f of Chapter 2's per watt, wafer table %d m/s2: %s" % (hq, acc, ("source %d W, %d readings" % (h["source_W"], cc["n"])) if cc["converged"] else "no solution - %s (sources tried %s)" % (h.get("reason"), [x["source_W"] for x in cc["hist"]])))
    # the design point, by a rule fixed before the sweep was run: the LARGEST heat factor (least improvement asked) that has a solution, and at it the LOWEST acceleration
    best = None
    for hq in HEAT_Q:
        best = next((x for x in sweep if x["heat_q"] == hq and x["converged"]), None)
        if best: break
    if best is None: print("NO POINT IN THE SWEEP GIVES A SOLUTION"); sys.exit(1)
    ACC, HQ = best["accel_m_s2"], best["heat_q"]
    with machine(RATING8, DOSE8, FIELDS8, FIELD8, CHAIN8, EOL8, ACC):
        c = loop(ONE8, M8, 1000.0, heat_q=HQ); Sh = L13.share(L13.CHAIN)
        t3 = c["converged"]; print("3. at heat corrections %.2f of Chapter 2's per watt and %d m/s2, the source stands still at %d W after %d iterations -> %s" % (HQ, ACC, c["src"], len(c["hist"]), "PASS" if t3 else "FAIL")); ok &= t3
        W = c["need"]["a table slot idling a lot (worst listed)"]; Wl = c["need"]["lots falling well"]; lot = [c["n"] * r / LOT for r in L13.READ]
        t4 = all(abs(P_(W_(x), x) - RATING8) < 1e-9 for x in [r + L13.PLATE + L13.CAL + s for r, s in zip(L13.READ, lot)])
        print("4. watts and wafers an hour invert at %d wph -> %s" % (RATING8, "PASS" if t4 else "FAIL")); ok &= t4
        src = c["src"]; cf, ce = src * Sh, src * Sh * L13.EOL; v_f, v_e = cf / (L13.DOSE * L13.WIDTH), ce / (L13.DOSE * L13.WIDTH)
        cl = src * Sh * 0.0049 / 0.00519 * L13.EOL
        wph_ce = [P_(ce, r + L13.PLATE + L13.CAL + s + 3600.0 / RATING8 / LOT) for r, s in zip(L13.READ, lot)]
        sl = L13.scan_len()
    print("ALL PASS" if ok else "CHECKS FAILED - do not use")
    if not ok: sys.exit(1)
    R = dict(validation_ok=True, requirement=dict(rating_wph=RATING8, dose_mJ=DOSE8 / 10, overlay_nm=ONE8, fifth=RULE, overlay_target_nm=round(ONE8 * (1 - RULE), 3)),
             chain=[dict(factor=n_, value=round(v_, 5), source=s_) for n_, v_, s_ in CHAIN8], share_percent=round(100 * Sh, 4), share_chapter3_percent=round(100 * s6, 4),
             end_of_life=round(EOL8, 4), fields=FIELDS8, field_mm=[26.0, 1000 * FIELD8], scan_length_mm=round(1000 * sl, 2), mask_height_factor=round(M8, 3),
             check1=dict(source_W=c3["src"], readings=c3["n"], alike=[round(x, 3) for x in c3["a"]]),
             sweep=sweep, accel_chosen_m_s2=ACC, heat_q_chosen=HQ, step_s_chosen=best["step_s"], time_per_wafer_s=round(3600.0 / RATING8, 2))
    R["light"] = dict(iterations=c["hist"], source_W=src, laser_kW=round(L13.LASER_KW_PER_W * src, 1), readings_before_lot=c["n"], readings_reading_row=c["n_rd"], readings_scale_row=c["n_sc"],
                      binding_row="scale across the scan" if (c["n_sc"] or 0) >= c["n_rd"] else "the per-wafer reading",
                      scale_row_one_reading_nm=round(c["per_sc"] * math.sqrt(10), 3), gap_vs_published=round(PUBLISHED_ONE / (c["per_sc"] * math.sqrt(10)), 2) if c["per_sc"] > 0 else None,
                      needed_W={k_: [round(x, 3) for x in v] for k_, v in c["need"].items()}, ceiling_W=dict(fresh=round(cf, 3), end_of_life=round(ce, 3)),
                      spare_worst=[round(100 * (ce - max(W)) / ce, 1), round(100 * (ce - min(W)) / ce, 1)], low_share=dict(share_percent=round(100 * Sh * 0.0049 / 0.00519, 4), ceiling_W=round(cl, 3), spare_worst=round(100 * (cl - max(W)) / cl, 1)),
                      wph_at_ceiling_worst=[round(x, 1) for x in wph_ce], speed_m_s=dict(fresh=round(v_f, 3), end_of_life=round(v_e, 3)),
                      mask_table_m_s=dict(fresh=round(8 * v_f, 3), end_of_life=round(8 * v_e, 3)), mask_table_accel_m_s2=8 * ACC,
                      dose_window_shortest=dict(ms=round(1e3 * L13.STRIP / v_f, 2), pulses_50kHz=round(L13.STRIP / v_f * 5e4)),
                      illuminator_floor_percent=round(100 * 0.66 * max(W) / ce, 1))
    R["overlay"] = dict(heat_factor=round(c["k"], 3), alike=[round(x, 3) for x in c["a"]], unlike=[round(x, 3) for x in c["u"]], target=round(c["T"], 3), common_share=round(c["f"], 4),
                        heat_rows_of_chapter2=round(c["f"] * c["k"], 3), mask_height_of_chapter2=round(c["f"] * M8, 3), other_rows_of_chapter2=round(c["f"], 3),
                        heat_part_of_scale_row_nm=c["hist"][-1]["heat_core_nm"], scale_row_allotted_nm=c["hist"][-1]["scale_row_allotted_nm"],
                        alike_at_share=[round(c["f"] * x, 3) for x in c["a"]], unlike_at_share=[round(c["f"] * x, 3) for x in c["u"]], unlike_over_target=bool(c["f"] * max(c["u"]) > ONE8), note="every row is Chapter 2's for a 17 nm machine, scaled; none is an 8 nm figure")
    H = json.load(open(BP + '/heat/leaf20.results.json')); fr, eol = H["leaf"], H["end_of_life"]; rf, re_ = cf / CH2_WAFER, ce / CH2_WAFER
    R["heat"] = dict(note="taken in proportion to the light on the wafer from Chapter 2's matching state; the zone figure taken inversely, which is unchecked; NOT modelled",
                     fresh=dict(ratio=round(rf, 3), carried_W=round(fr["carried_W"] * rf, 1), zone_mW=round(fr["zone_mW"] / rf, 2)),
                     end_of_life=dict(ratio=round(re_, 3), carried_W=round(eol["state"]["carried_W"] * re_, 1), zone_mW=round(eol["state"]["zone_mW"] / re_, 2)))
    return R
if __name__ == "__main__":
    R = build(); Lg, O, H = R["light"], R["overlay"], R["heat"]
    for h in Lg["iterations"]: print("   source %d W -> heat x%.3f, alike %s, share %.4f, readings %d / %s -> %d W" % (h["source_W"], h["heat_factor"], h["alike"], h["share"], h["readings_reading_row"], h["readings_scale_row"], h["source_next_W"]))
    print("LIGHT: chain %.4f%% (Chapter 3 %.4f%%); source %d W (laser %.1f kW); needed %s; ceiling %s; worst spare %s%%; low share %s; speed %s; mask table %s m/s; dose window %s; wph at the ceiling, worst %s" % (
        R["share_percent"], R["share_chapter3_percent"], Lg["source_W"], Lg["laser_kW"], Lg["needed_W"], Lg["ceiling_W"], Lg["spare_worst"], Lg["low_share"], Lg["speed_m_s"], Lg["mask_table_m_s"], Lg["dose_window_shortest"], Lg["wph_at_ceiling_worst"]))
    print("READINGS: %d before a lot (binding: %s); one reading must be good to %.3f nm, %.2f x finer than the published 1.36" % (Lg["readings_before_lot"], Lg["binding_row"], Lg["scale_row_one_reading_nm"], Lg["gap_vs_published"] or 0))
    print("OVERLAY: heat x%.3f; alike %s vs %.2f; unlike %s; share %.4f (heat rows %.3f, mask height %.3f, others %.3f of Chapter 2's)" % (O["heat_factor"], O["alike"], O["target"], O["unlike"], O["common_share"], O["heat_rows_of_chapter2"], O["mask_height_of_chapter2"], O["other_rows_of_chapter2"]))
    print("HEAT: fresh %s, end of life %s" % (H["fresh"], H["end_of_life"]))
    R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest()
    json.dump(R, open(HERE + '/budget8.results.json', 'w'), indent=1, sort_keys=True); print("wrote budget8.results.json")
