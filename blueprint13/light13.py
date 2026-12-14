#!/usr/bin/env python3
"""Chapter 3, chain 11 run 3: LIGHT, SPEED AND HEAT, TOP-DOWN, for the requirement of ledger Y3 - a rating of 120 wafers an hour at
30 mJ/cm2, a fifth to spare in ONE convention, (allowed - needed) / allowed.

THE CHAIN FROM SOURCE TO WAFER, EVERY FACTOR IN WORDS AND COUNTED ONCE (the twelfth referee of Chapter 2 found a factor that lived in
a script and in no text). The source requirement is the light in band at the source's doorway (its intermediate focus), BEFORE any of
it is held back for dose control; the hold-back is one factor of the chain below and nowhere else. Factors are Chapter 2's rows (the
light budget of blueprint/light/budget.py) unless said; none is sourced as a figure for a real machine except where marked.
THE TIME: 96 fields of 26 x 33 mm; the strip is an arc whose radius is the object height over the reduction - 104 mm / 4 = 26 mm on the
recovered Table 14 design, which STANDS IN for a 0.33 design's layout (ledger Y6) - and 1 mm wide (an assumption carried from Chapter 2);
20 m/s2 tables, 26 ms of jerk and settling, 4 s to exchange wafers; per wafer: a reading through the optics (0.16-0.84 s), the plate
reading (0.10 s), the tables' gain calibration (5 s a lot of 25); per lot, from the START OF THE LOT (the lesson of Chapter 2's
twelfth review): ten readings through the optics before the first wafer after a mask load, so that the image's running average starts
full; the worst listed case adds one table slot idling a lot.
WHAT THE CEILING TOUCHES: the two tables at the new speed (tables17.py's calibration and statistic through the routine of light17.py,
copied here with the field's length as an argument; no model edited); the dose window; mirror heat by scaling Chapter 2's state
(SCALED, NOT MODELLED - said with every figure).
CHECKS: 1 the time model reproduces light17.py's watts for Chapter 2 (130 wph at 20 mJ/cm2, its arc); 2 the copied table routine
reproduces light17.py's tables at 0.370 m/s; 3 the chain's product with and without the hold-back equals the twelfth referee's figures
for Chapter 2 (0.873% listed, 0.786% with the 0.90, the 0.519% share once the 66% is applied); 4 watts and wafers an hour invert.
Run: python3 light13.py (about five minutes). Writes light13.results.json."""
import sys, os, math, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); BP = os.path.normpath(HERE + '/../blueprint')
for p in ("/budget", "/light", "/stage", "/heat", "/throughput", "/imaging"): sys.path.insert(0, BP + p)
import numpy as np
import budget as LB, light17 as L17, tables17 as T17
RATING, DOSE, WIDTH, FIELDS, EXCH, RULE, LOT = 120.0, 300.0, 0.026, 96, 4.0, 0.20, 25
ARC13 = 0.104 / 4; FIELD = 0.033; STRIP = 0.001
READ = (0.16, 0.84); PLATE = 0.10; CAL = 5.0 / LOT; START_READS = 10; REP = 5e4
CHAIN = [("four illuminator mirrors at 67% reflectivity each", 0.67 ** 4, "Chapter 2's assumed coating; ledger G4"),
         ("the illuminator's geometry: facet gaps, fill, strip overfill, poles", 0.66, "an ALLOCATION with no source (Chapter 2, ledger G32)"),
         ("the mask: the share of light its clear area returns", 0.65, "Chapter 2's figure, ledger H5"),
         ("six projection mirrors at 67% each", 0.67 ** 6, "as above"),
         ("colour: light the mirrors pass less of than the source's meter counts", 0.80, "ledger E1"),
         ("hydrogen gas in the path", 0.97, "ledger H1"),
         ("light scattered out of the image", 0.95, "an allowance"),
         ("light held back so the source's own loop can hold the dose", 0.90, "an allowance; counted HERE ONCE, not in the source requirement")]
EOL = 0.99 ** 11                                     # every one of the eleven reflections loses one part in a hundred over the mirrors' life (Chapter 2, ledger U28)
LASER_KW_PER_W = 21.5 / 250.0                        # the 2019 efficiency Chapter 2 carries (ledger K7)
def share(chain=CHAIN): return float(np.prod([f for _, f, _ in chain]))
def scan_len(R=ARC13): return LB.scan_length(field=FIELD, strip=STRIP, depth=LB.arc_depth(R=R))
def step(v=0.30): return LB.per_field(v, L=0.0)                         # time between fields: max(2v/a, 2 sqrt(0.026/a)) + jerk + settling; the same below 0.72 m/s (20 m/s2), asserted where used
def watts(cost, target=RATING, dose=DOSE, R=ARC13): t = (3600.0 / target - EXCH - cost) / FIELDS - step(); return scan_len(R) / t * dose * WIDTH
def wph(P, cost, dose=DOSE, R=ARC13): v = P / (dose * WIDTH); return 3600.0 / (FIELDS * (scan_len(R) / v + step()) + EXCH + cost)
def spare(v, t): return 100.0 * (t - v) / t
def tables_at(v, R):
    """light17.tables_at() with the field's travel taken from the arc radius R (field 33 mm + strip 1 mm + the arc's depth); otherwise its lines."""
    keep = (T17.V1, T17.FIELD_S, T17.NF); L = 0.034 + R - math.sqrt(R ** 2 - 0.013 ** 2); T17.V1 = v; T17.FIELD_S = L / v; T17.NF = int(round(T17.FIELD_S * T17.FS)); out = {}
    try:
        seeds = range(1, L17.NSEED + 1)
        for kind in ("wafer", "mask"):
            sens = T17.SENS / T17.base(kind).get("demag", 1.0)
            r0, r1 = T17.run(kind, 0.0, 1, sens=0.0, fdist=0.0), T17.run(kind, 1e-3, 1, sens=0.0, fdist=0.0); w = T17.window(r0); b = r0["err"][:w]; g = (r1["err"][:w] - b) / 1e-3; gg = float(g @ g); beta = float(b @ g) / gg
            def est(ff, s): r = T17.run(kind, ff, s); y = r["err"][:w] + sens * np.random.default_rng(50000 + s).standard_normal(w); return float(y @ g) / gg
            eps = np.array([est(T17.E0, 1000 + s) for s in seeds]) - T17.E0 - beta
            rng = np.random.default_rng(7 + len(kind)); ebar = np.array([rng.choice(eps, T17.NCAL, replace=False).mean() for _ in seeds]); TR, DR, BL = [], [], []
            for i, s in enumerate(seeds):
                r = T17.run(kind, -(beta + ebar[i]), s); j = r["i0"] + int(round(T17.SETTLE * T17.FS)); TR.append(r["ma"][j:j + T17.NF] * 1e9); BL.append(float(np.abs(r["msd"][j:j + T17.NF]).max()) * 1e9)
                DR.append(T17.trace(kind, -(beta + ebar[i]) + 1e-4, 4000 + s)[0])
            TR, DR = np.array(TR), np.array(DR); m3 = lambda a: float(np.mean(a) + 3 * np.std(a))
            out[kind] = dict(one=m3([np.abs(x).max() for x in TR]), pair=m3(T17.pairs(TR)), drift=m3(T17.pairs(TR, DR)), blur=m3(BL), scatter_ppm=1e6 * float(eps.std()))
    finally: T17.V1, T17.FIELD_S, T17.NF = keep
    out["along"] = out["wafer"]["pair"] + out["mask"]["pair"]; out["along_drift"] = out["wafer"]["drift"] + out["mask"]["drift"]; return out
def build():
    ok = True; L = json.load(open(BP + '/budget/light17.results.json')); T12 = json.load(open(BP + '/budget/twelfth17.results.json'))["chain"]
    ks = list(L["new"]["cases"]); c2 = [L17.watts(r + L["cost_s"]["calibration"] + L["cost_s"]["plate"]) for r in L["cost_s"]["readings"]]
    mine = [watts(r + L["cost_s"]["calibration"] + L["cost_s"]["plate"], target=130.0, dose=200.0, R=0.030) for r in L["cost_s"]["readings"]]
    t1 = all(abs(a - b) < 1e-9 for a, b in zip(c2, mine)) and [round(x, 3) for x in mine] == L["new"]["cases"][ks[0]]["watts"]
    print("1. the time model with Chapter 2's arc, rating and dose gives %.3f-%.3f W, as light17.py -> %s" % (*mine, "PASS" if t1 else "FAIL")); ok &= t1
    tb = tables_at(L["new"]["speed"], 0.030); ref = L["tables"]["new"]
    t2 = all(abs(round(tb[k]["one"], 3) - ref[k]["one"]) < 1e-9 and abs(round(tb[k]["drift"], 3) - ref[k]["drift"]) < 1e-9 for k in ("wafer", "mask")) and abs(round(tb["along_drift"], 3) - ref["along_drift"]) < 1e-9
    print("2. the copied table routine at %.3f m/s and Chapter 2's arc: one exposure %.3f / %.3f nm, two layers with drift %.3f nm (light17.py %.3f / %.3f, %.3f) -> %s" % (L["new"]["speed"], tb["wafer"]["one"], tb["mask"]["one"], tb["along_drift"], ref["wafer"]["one"], ref["mask"]["one"], ref["along_drift"], "PASS" if t2 else "FAIL")); ok &= t2
    no_ill_no_hold = share([c for c in CHAIN if not c[0].startswith(("the illuminator's geometry", "light held back"))]); no_ill = share([c for c in CHAIN if not c[0].startswith("the illuminator's geometry")])
    t3 = abs(100 * no_ill_no_hold - T12["listed_percent"]) < 0.001 and abs(100 * no_ill - T12["with_hold_back_percent"]) < 0.001 and abs(100 * share() - T12["share_percent"]) < 0.001
    print("3. the chain: without the illuminator's 66%% and the hold-back %.3f%%, with the hold-back %.3f%%, all eight factors %.3f%% (twelfth referee of Chapter 2: %.3f / %.3f / %.2f) -> %s" % (100 * no_ill_no_hold, 100 * no_ill, 100 * share(), T12["listed_percent"], T12["with_hold_back_percent"], T12["share_percent"], "PASS" if t3 else "FAIL")); ok &= t3
    lot_start = START_READS * np.array(READ) / LOT
    cases = {"lots falling well, from the start of each lot": [r + PLATE + CAL + s for r, s in zip(READ, lot_start)],
             "the same, and one table slot idling a lot (the worst listed case)": [r + PLATE + CAL + s + 3600.0 / RATING / LOT for r, s in zip(READ, lot_start)]}
    need = {k: [watts(c) for c in v] for k, v in cases.items()}; worst = max(need[list(need)[1]])
    t4 = all(abs(wph(watts(c), c) - RATING) < 1e-9 for v in cases.values() for c in v); print("4. watts for the rating and wafers an hour at those watts invert -> %s" % ("PASS" if t4 else "FAIL")); ok &= t4
    print("ALL PASS" if ok else "CHECKS FAILED - do not use")
    if not ok: sys.exit(1)
    ceil = worst / (1 - RULE); S = share(); src_fresh = ceil / S; src_end = ceil / (S * EOL); SRC = 10.0 * math.ceil(src_end / 10.0); CEIL_EOL = SRC * S * EOL; CEIL_FRESH = SRC * S
    v = CEIL_EOL / (DOSE * WIDTH); vmax = CEIL_FRESH / (DOSE * WIDTH); window = STRIP / v
    assert abs(step(vmax) - step()) < 1e-12, 'scan speed above 0.72 m/s: the time between fields grows with speed'
    out = dict(validation_ok=True, rating_wph=RATING, dose_mJ=DOSE / 10, chain=[dict(factor=n, value=round(f, 5), why=w) for n, f, w in CHAIN], share_percent=round(100 * S, 4),
               end_of_life_factor=round(EOL, 4), arc_radius_mm=1e3 * ARC13, scan_length_mm=round(1e3 * scan_len(), 3), cost_s=dict(readings=list(READ), plate=PLATE, calibration=CAL, lot_start=[round(x, 3) for x in lot_start], idle_slot=round(3600.0 / RATING / LOT, 3)),
               needed_W={k: [round(x, 3) for x in v_] for k, v_ in need.items()}, ceiling_for_a_fifth_W=round(ceil, 3), source_exact_W=dict(fresh=round(src_fresh, 1), end_of_life=round(src_end, 1)), source_W=SRC,
               ceiling_W=dict(end_of_life=round(CEIL_EOL, 3), fresh=round(CEIL_FRESH, 3)), laser_kW=round(LASER_KW_PER_W * SRC, 1),
               spare_percent={k: [round(spare(max(v_), CEIL_EOL), 1), round(spare(min(v_), CEIL_EOL), 1)] for k, v_ in need.items()},
               wph_at_ceiling={k: [round(wph(CEIL_EOL, max(c)), 1), round(wph(CEIL_EOL, min(c)), 1)] for k, c in cases.items()},
               speed_m_s=dict(end_of_life=round(v, 3), fresh=round(vmax, 3)), mask_speed_m_s=round(4 * vmax, 3),
               dose=dict(window_ms=round(1e3 * window, 2), pulses_at_50kHz=round(window * REP), chapter2_pulses=L["dose"]["new"]["pulses"]),
               at_20mJ_wph=[round(wph(CEIL_EOL, max(cases[list(cases)[0]]), dose=200.0), 1), round(wph(CEIL_EOL, min(cases[list(cases)[0]]), dose=200.0), 1)],
               chapter2=dict(ceiling_W=L["new"]["ceiling_W"], source_W=415, level_ratio=round(CEIL_FRESH / L["new"]["ceiling_W"], 3)),
               illuminator_floor_percent=round(100 * 0.66 * worst / CEIL_EOL, 1), illuminator_for_a_fifth_at_maker_source_percent={})
    for s_ in (500.0, 600.0): out["illuminator_for_a_fifth_at_maker_source_percent"]["%d" % s_] = round(100 * 0.66 * ceil / (s_ * S * EOL), 1)
    t_new = tables_at(vmax, ARC13); t_old = tables_at(L["new"]["speed"], ARC13)
    out["tables"] = dict(speed=round(vmax, 3), one=dict(wafer=round(t_new["wafer"]["one"], 3), mask=round(t_new["mask"]["one"], 3)), along_drift=round(t_new["along_drift"], 3), blur=dict(wafer=round(t_new["wafer"]["blur"], 3), mask=round(t_new["mask"]["blur"], 3)),
                         at_chapter2_speed=dict(one=dict(wafer=round(t_old["wafer"]["one"], 3), mask=round(t_old["mask"]["one"], 3)), along_drift=round(t_old["along_drift"], 3)), seeds=L17.NSEED,
                         note="60 seeds, mean + 3 standard deviations; the 100 ppm position-dependent force of Chapter 2 is NOT in this routine (light17's), so these are the calibrated tables without it")
    m = L["mirrors"]["new"]; k = out["chapter2"]["level_ratio"]
    out["mirror_heat_scaled"] = dict(level_ratio=k, carried_W=round(m["carried_W"] * k, 1), zone_mW_if_scaled_inversely=round(m["zone_mW"] / k, 2), note="SCALED from Chapter 2's state at its ceiling (light17.py), NOT modelled: the load on each mirror taken as proportional to the light at the wafer; the steadiness a zone needs taken as inversely proportional to the load it carries")
    wf, mk = L["wafer"]["new"], L["mask"]; left = mk["new_nm"][1] * (1 - mk["correction_new_percent"] / 100)
    out["wafer_heat_scaled"] = dict(flux_each_W_m2=round(wf["flux_each"] * k), plate_K=round(wf["plate_K"] * k, 1), plate_K_half=round(wf["plate_K_half"] * k, 1), matched_pattern_nm=round(wf["matched_largest"] * k, 3),
                                    note="SCALED in proportion to the light at the wafer from Chapter 2's wafer model at its ceiling, NOT modelled")
    out["mask_heat_scaled"] = dict(raw_nm=[round(x * k, 3) for x in mk["new_nm"]], left_after_model_nm=round(left, 3), correction_percent=round(100 * (1 - left / (mk["new_nm"][1] * k)), 1),
                                   note="SCALED in proportion to the light from Chapter 2's estimate, NOT modelled; the model must leave what Chapter 2's leaves")
    return out
if __name__ == "__main__":
    R = build(); ks = list(R["needed_W"])
    print("\nTHE CHAIN (all eight factors, each once): %s -> %.3f%% of the doorway's light reaches the wafer; %.3f at the end of the mirrors' life (11 reflections x 0.99)" % (" x ".join("%.3f" % c["value"] for c in R["chain"]), R["share_percent"], R["end_of_life_factor"]))
    for k in ks: print("NEEDED, %s: %.3f-%.3f W at the wafer for %.0f wafers an hour at %.0f mJ/cm2" % (k, *R["needed_W"][k], R["rating_wph"], R["dose_mJ"]))
    print("CEILING for a fifth in the worst case: %.3f W; SOURCE needed %.0f W fresh, %.0f W at the end of the mirrors' life -> %.0f W in band at the doorway (laser %.1f kW at the 2019 efficiency)" % (R["ceiling_for_a_fifth_W"], R["source_exact_W"]["fresh"], R["source_exact_W"]["end_of_life"], R["source_W"], R["laser_kW"]))
    for k in ks: print("   %s: spare %+.1f%% to %+.1f%%, %.1f-%.1f wafers an hour at the end-of-life ceiling" % (k, *R["spare_percent"][k], *R["wph_at_ceiling"][k]))
    print("   if the source were 500 / 600 W the illuminator would have to pass %.1f / %.1f%% for a fifth (66%% allotted, no source)" % (R["illuminator_for_a_fifth_at_maker_source_percent"]["500"], R["illuminator_for_a_fifth_at_maker_source_percent"]["600"]))
    print("SPEED %.3f m/s (fresh), mask table %.2f m/s; dose window %.2f ms, %d pulses at 50 kHz (Chapter 2: %d)" % (R["speed_m_s"]["fresh"], R["mask_speed_m_s"], R["dose"]["window_ms"], R["dose"]["pulses_at_50kHz"], R["dose"]["chapter2_pulses"]))
    t = R["tables"]; print("TABLES at %.3f m/s: one exposure %.3f / %.3f nm, two layers with drift %.3f nm (at Chapter 2's speed, same arc: %.3f / %.3f, %.3f); blur %.3f / %.3f nm" % (t["speed"], t["one"]["wafer"], t["one"]["mask"], t["along_drift"], t["at_chapter2_speed"]["one"]["wafer"], t["at_chapter2_speed"]["one"]["mask"], t["at_chapter2_speed"]["along_drift"], t["blur"]["wafer"], t["blur"]["mask"]))
    h = R["mirror_heat_scaled"]; print("MIRROR HEAT, SCALED not modelled: %.3f x Chapter 2's level: %.1f W carried by the heaters, zones steady to about %.2f mW" % (h["level_ratio"], h["carried_W"], h["zone_mW_if_scaled_inversely"]))
    w_, m_ = R["wafer_heat_scaled"], R["mask_heat_scaled"]; print("WAFER HEAT, SCALED: %d W/m2 a plate, plates %.1f K below the wafer (%.1f at half accommodation), pattern with matched plates %.3f nm" % (w_["flux_each_W_m2"], w_["plate_K"], w_["plate_K_half"], w_["matched_pattern_nm"]))
    print("MASK HEAT, SCALED: %.3f-%.3f nm raw; to leave %.3f nm the model must take out %.1f%%" % (*m_["raw_nm"], m_["left_after_model_nm"], m_["correction_percent"]))
    R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest()
    json.dump(R, open(HERE + '/light13.results.json', 'w'), indent=1, sort_keys=True); print("wrote light13.results.json")
