#!/usr/bin/env python3
"""Chapter 2, chain 9 run 3 (ledger E53, G28, H19): LIGHT IN ONE CONVENTION, THE CEILING RE-SIZED, AND WHAT THE NEW CEILING COSTS.

The tenth referee's finding 4: counted with every per-wafer cost the claim itself lists, 130 wafers an hour at 20 mJ/cm2 needs
1.335-1.404 W at the wafer (1.451-1.533 W if one table slot idles a lot), against a ceiling of 1.56 W: no fifth to spare, and
the 'reserve' was a second convention. The drafter's ruling U13 (c): light keeps a fifth like every other budget, in ONE
convention, (allowed - needed) / allowed, with every per-wafer cost counted.

A. NEEDED. Watts at the wafer for 130 wafers an hour (a RATING at 20 mJ/cm2, U13 d), 96 fields, 4 s exchange, with: the
   per-wafer readings through the optics (0.16-0.84 s, layer17.py), the plate reading (0.10 s, budget15.py), the gain
   calibration (5 s a lot of 25, tables17.py), and - the worst listed case - one table slot idling a lot under the same-table
   rule. The 60 alignment marks of G27 are read on the table that is not exposing: no exposure-side time, checked against the
   slot's length.
B. ALLOWED. The ceiling is re-sized so that (ceiling - needed) / ceiling is a fifth in the WORST listed case, and the source
   requirement follows from the chain on file (250 W in band at the doorway gives 1.30 W at the wafer with the illuminator at
   its 66% allocation), rounded up to 10 W. ONE convention: there is no separate 'reserve'; the illuminator's unsourced
   allocation is one of the things the fifth covers.
C. WHAT THE CEILING TOUCHES, re-run there with the models on file, none of them edited:
   1 the two tables at the new scan speed (tables17.py's calibration and statistic, fewer seeds; checked at 0.30 m/s);
   2 mirror heat (two17.state and budget15.mirrors at the new level; checked at the old one);
   3 wafer heat and the cooling plates (heat/wafer.py through budget15.field; checked at 0.30 m/s);
   4 mask heat (missing17.py's estimate, scaled);  5 dose (pulses per point).
   Then the overlay budget AS READ (sourced17.py's reading of the rows) at the new ceiling, in two ways: with every requirement
   in percent, milliwatts or millikelvin AS IT STOOD (rows grow), and the requirements that would hold the rows where they were.
Nothing here designs a source, a heater or a table. Writes light17.results.json; table() is the block BLUEPRINT.md carries
between LIGHT17 BEGIN / END. Run: python3 light17.py (several minutes)."""
import sys, os, math, json, hashlib, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
for p in ("", "/../light", "/../stage", "/../heat", "/../throughput", "/../imaging"): sys.path.insert(0, HERE + p)
import budget as LB, budgets17 as BU, budget15 as B15, tables17 as T17, sourced17 as SO, two17 as TW, wafer as W, plates17 as PL, mirror as MH, mask17 as MK, flood17 as FL
def _r(p): return json.load(open(HERE + "/../" + p))
RATING, DOSE, STRIP, FIELDS, EXCH, RULE = 130.0, 200.0, 0.026, 96, 4.0, 0.20       # wafers/hour at 20 mJ/cm2 (the author's, a rating: U13 d); J/m2; m; fields; s; a fifth
P_DESIGN, SRC_DESIGN, CEIL_OLD, SRC_OLD, LASER_KW_AT_250, ILLUM = 1.30, 250.0, 1.56, 360.0, 21.5, 0.66
READ = (0.16, 0.84); REP = 5e4; NSEED = 60
SCAN = LB.scan_length(); STEP = LB.per_field(0.30) - SCAN / 0.30                      # the time between fields; it does not depend on the scan speed below 0.72 m/s (20 m/s2)
def spare(v, t): return 100.0 * (t - v) / t
def watts(cost, target=RATING): t = (3600.0 / target - EXCH - cost) / FIELDS - STEP; return SCAN / t * DOSE * STRIP
def wph(P, cost): return 3600.0 / (FIELDS * (SCAN / (P / (DOSE * STRIP)) + STEP) + EXCH + cost)
def speed(P): return P / (DOSE * STRIP)

# ---------------------------------------------------------------------------------------------- C1. the tables at a speed
def tables_at(v, nseed=NSEED):
    """tables17.py's calibration and statistic for the two tables along the scan, at scan speed v (wafer table; the mask table moves four times as fast)."""
    keep = (T17.V1, T17.FIELD_S, T17.NF); T17.V1 = v; T17.FIELD_S = (0.034 + 0.03 - math.sqrt(0.03 ** 2 - 0.013 ** 2)) / v; T17.NF = int(round(T17.FIELD_S * T17.FS)); out = {}
    try:
        seeds = range(1, nseed + 1)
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
            out[kind] = dict(one=m3([np.abs(x).max() for x in TR]), pair=m3(T17.pairs(TR)), drift=m3(T17.pairs(TR, DR)), blur=m3(BL), blur_median=float(np.median(BL)), scatter_ppm=1e6 * float(eps.std()), accel_ms=1e3 * r0["t_acc"])
    finally: T17.V1, T17.FIELD_S, T17.NF = keep
    out["along"] = out["wafer"]["pair"] + out["mask"]["pair"]; out["along_drift"] = out["wafer"]["drift"] + out["mask"]["drift"]; out["field_ms"] = 1e3 * (0.034 + 0.03 - math.sqrt(0.03 ** 2 - 0.013 ** 2)) / v
    return out
# ---------------------------------------------------------------------------------------------- C3. wafer heat at a speed
def wafer_at(v, mismatch):
    """budget15.wafer_heat with the scan speed as an argument (that function has 0.30 m/s written in)."""
    b = dict(ks=1e12, dose=DOSE, v=v, slit=1e-3, lp=2.5e-3, gp=PL.h_gap(400.0)); mx = lambda a: float(np.abs(a).max())
    r1, x1, y1 = B15.field(cool=1.0, **b); r0, x0, y0 = B15.field(cool=0.0, **b); r95 = W.run(cool=0.95, **b); rd, xd, yd = B15.field(cool=1 / (1 + B15.LIGHT), **dict(b, dose=DOSE * (1 + B15.LIGHT)))
    m = mismatch / 100.0; a100, a95 = 1e9 * r1["lin_max"], 1e9 * r95["lin_max"]; half = W.run(cool=1.0, **dict(b, gp=PL.h_gap(400.0, a=0.5)))
    return dict(matched=[mx(y1), mx(x1)], per_percent=[mx(y0 - y1) / 100, mx(x0 - x1) / 100], light_direct=[mx(yd - y1), mx(xd - x1)], one_exposure=[mx(y1 + m * (y0 - y1)), mx(x1 + m * (x0 - x1))], mismatch=[m * mx(y0 - y1), m * mx(x0 - x1)],
                matched_largest=a100, short5_largest=a95, match_for_row_percent=(5.0 * (0.20 - a100) / (a95 - a100) if a100 < 0.20 else 0.0), flux_each=DOSE * v / (2 * 2.5e-3), plate_K=-r1["tp"], plate_K_half=-half["tp"], burl_shear_Pa=float(r1["shear"]))
# ---------------------------------------------------------------------------------------------- C2. mirror heat at a level
def mirrors_at(level):
    keep = TW.RES_LEVEL; TW.RES_LEVEL = level
    try:
        F = _r("heat/flood17.results.json"); dip = {k: v for k, v in F["set"].items() if k.startswith("dipole") and "75%" not in k}; w3 = {z: F["useful_envelope"][z] for z in TW.Z3}
        con = {"four diagonal poles, contacts at 54 nm pitch, dense": {z: TW.CORNER for z in TW.Z7 if z.startswith("d")}, "four diagonal poles, contacts a quarter as dense": {z: TW.CORNER / 4 for z in TW.Z7 if z.startswith("d")}}
        w7 = dict(w3, **{z: TW.CORNER for z in TW.Z7 if z.startswith("d")}); S7 = TW.state(TW.Z7, w7, dict(dip, **con)); M = B15.mirror_rows(B15.mirrors())
    finally: TW.RES_LEVEL = keep
    return S7, M
# ---------------------------------------------------------------------------------------------- the overlay rows at a ceiling
def rows_at(Wh, M, S7, level, tab, mismatch, unlike):
    keep = (B15.MASK_RAW, B15.MISMATCH); B15.MASK_RAW = tuple(x * level / 1.2 for x in keep[0]); B15.MISMATCH = mismatch
    try: L = B15.rows(Wh, M, unlike=unlike)
    finally: B15.MASK_RAW, B15.MISMATCH = keep
    out = []
    for c, row, kind, one, src, led in L:
        one = list(one)
        if kind == "two" and tab is not None: one = [tab["along_drift"], one[1]]
        if c == "mask's light known": one = [B15.KNOW / 2.0 * S7["linear"]["know2_lines_corr"], one[1]]
        out.append(dict(cause=c, row=row, kind=kind, one=one, source=src, ledger=led))
    return out
def totals(Wh, M, S7, level, tab, mismatch):
    like = SO.reading(rows_at(Wh, M, S7, level, tab, mismatch, False), "read"); un = SO.reading(rows_at(Wh, M, S7, level, tab, mismatch, True), "read")
    return dict(like=[round(SO.total(like, i), 3) for i in (0, 1)], like_once_a_lot=[round(SO.total(SO.once_a_lot(like), i), 3) for i in (0, 1)], unlike=[round(SO.total(un, i), 3) for i in (0, 1)]), like
def wavefront(M):
    rows = list(BU.WAVEFRONT) + [("zero-expansion", 0.035), ("heater reference", M["reference"]["wf"]), ("heater position", math.hypot(M["position"]["along"]["wavefront_nm"], M["position"]["across"]["wavefront_nm"]))]
    return BU.rss(rows)
def dose_at(v):
    d = BU.DOSE; n = 1e-3 / v * REP; at = d["at_point"] * math.sqrt(d["pulses"] / n); tot = math.hypot(at, d["sensor"]); lim = math.sqrt((0.8 * d["allowed"]) ** 2 - d["sensor"] ** 2)
    return dict(pulses=round(n), at_point=round(at, 3), total=round(tot, 3), spare_percent=round(spare(tot, d["allowed"]), 1), pulse_noise_for_a_fifth=round(d["pulse_noise"] * lim / at, 2), rate_for_a_fifth_kHz=round(REP / 1e3 * (at / lim) ** 2, 1))

def build():
    t0 = time.time(); R = {}; ok = True; T10 = _r("budget/tenth17.results.json")["finding4"]; T17R = _r("budget/tables17.results.json"); B15R = _r("budget/budget15.results.json"); S17 = _r("budget/sourced17.results.json"); PT = _r("budget/point17.results.json"); TWR = _r("heat/two17.results.json")
    CAL = T17R["rule"]["calibration_s"] / T17R["rule"]["lot"]; PLATE = B15R["per_wafer"]["extra_read_s"]; SLOT = 3600.0 / RATING / T17R["rule"]["lot"]
    # ------------------------------------------------------------------ A
    cases = (("every reading, the calibration and the plate reading; lots falling well", CAL + PLATE), ("the same, and one table slot idling a lot (the worst listed case)", CAL + PLATE + SLOT))
    need = {n: [watts(c + e) for c in READ] for n, e in cases}; worst = need[cases[1][0]][1]; common = need[cases[0][0]]
    t = abs(common[0] - T10["cases"]["with the calibration and the plate reading"]["watts"][0]) < 0.002 and abs(common[1] - T10["cases"]["with the calibration and the plate reading"]["watts"][1]) < 0.002 and abs(worst - T10["cases"]["and one slot idling a lot"]["watts"][1]) < 0.002; ok &= t
    print("check 1: the watts 130 wafers an hour needs reproduce tenth17.py (%.3f-%.3f W; %.3f W with a slot idling) -> %s" % (*common, worst, "PASS" if t else "FAIL"))
    # ------------------------------------------------------------------ B
    ceil_exact = worst / (1 - RULE); src_exact = SRC_DESIGN * ceil_exact / P_DESIGN; SRC = 10.0 * math.ceil(src_exact / 10.0); CEIL = SRC * P_DESIGN / SRC_DESIGN; level = CEIL / P_DESIGN; v_new, v_old = speed(CEIL), speed(CEIL_OLD)
    def light(ceil):
        o = {}
        for n, e in cases:
            w = need[n]; o[n] = dict(watts=[round(x, 3) for x in w], spare_percent=[round(spare(w[1], ceil), 1), round(spare(w[0], ceil), 1)], wph_at_ceiling=[round(wph(ceil, READ[1] + e), 1), round(wph(ceil, READ[0] + e), 1)],
                                     wph_at_design=[round(wph(P_DESIGN, READ[1] + e), 1), round(wph(P_DESIGN, READ[0] + e), 1)], illuminator_floor_percent=round(100 * ILLUM * w[1] / ceil, 1), keeps=bool(spare(w[1], ceil) >= 100 * RULE))
        return o
    R["cost_s"] = dict(readings=list(READ), calibration=CAL, plate=PLATE, idle_slot=round(SLOT, 3)); R["old"] = dict(ceiling_W=CEIL_OLD, source_W=SRC_OLD, used_W=round(SRC_DESIGN * CEIL_OLD / P_DESIGN), speed=round(v_old, 3), cases=light(CEIL_OLD))
    R["all_of_360"] = dict(ceiling_W=round(SRC_OLD * P_DESIGN / SRC_DESIGN, 3), cases=light(SRC_OLD * P_DESIGN / SRC_DESIGN))
    R["new"] = dict(ceiling_exact_W=round(ceil_exact, 3), source_exact_W=round(src_exact, 1), source_W=SRC, ceiling_W=round(CEIL, 3), level=round(level, 4), speed=round(v_new, 3), mask_speed=round(4 * v_new, 2), laser_kW=round(LASER_KW_AT_250 * SRC / 250.0, 1),
                    laser_kW_old=round(LASER_KW_AT_250 * SRC_OLD / 250.0, 1), share_percent=round(100 * P_DESIGN / SRC_DESIGN, 2), cases=light(CEIL), per_field_ms=round(1e3 * LB.per_field(v_new), 1), per_field_ms_old=round(1e3 * LB.per_field(v_old), 1))
    H4 = (0.49, 0.64); R["new"]["at_real_share"] = dict(share_percent=list(H4), ceiling_W=[round(SRC * s / 100, 3) for s in H4], spare_worst_percent=[round(spare(worst, SRC * s / 100), 1) for s in H4])
    # the alignment marks: read on the idle table, inside one slot
    slot = 3600.0 / wph(CEIL, READ[0] + CAL + PLATE); path = 0.7124 * math.sqrt(60 * math.pi * 0.15 ** 2); hop = path / 60; per_mark = 2 * math.sqrt(hop / 20.0) + 0.030 + 0.040
    R["marks"] = dict(marks=60, slot_s=round(slot, 1), per_mark_s=round(per_mark, 3), all_s=round(60 * per_mark, 1), hop_mm=round(1e3 * hop, 1), fits=bool(60 * per_mark < slot - EXCH))
    print("A/B: needed %.3f-%.3f W (%.3f W worst); ceiling for a fifth %.3f W -> source %.1f W -> %.0f W, ceiling %.3f W, %.3f m/s, laser %.1f kW   (%.0f s)" % (*common, worst, ceil_exact, src_exact, SRC, CEIL, v_new, R["new"]["laser_kW"], time.time() - t0), flush=True)
    # ------------------------------------------------------------------ C1 tables
    tb0 = tables_at(v_old); tb1 = tables_at(v_new); ref = T17R["tables"]; g = T17R["group"]
    t = abs(tb0["wafer"]["one"] / ref["wafer"]["one"]["mean3"] - 1) < 0.15 and abs(tb0["mask"]["one"] / ref["mask"]["one"]["mean3"] - 1) < 0.15 and abs(tb0["along"] / g["along"] - 1) < 0.12 and abs(tb0["along_drift"] / g["along_drift"] - 1) < 0.12; ok &= t
    print("check 2: the tables at 0.30 m/s with %d seeds against tables17.py's 120 (one exposure %.3f / %.3f nm against %.3f / %.3f; two layers %.3f against %.3f; with drift %.3f against %.3f) -> %s   (%.0f s)"
          % (NSEED, tb0["wafer"]["one"], tb0["mask"]["one"], ref["wafer"]["one"]["mean3"], ref["mask"]["one"]["mean3"], tb0["along"], g["along"], tb0["along_drift"], g["along_drift"], "PASS" if t else "FAIL", time.time() - t0), flush=True)
    rnd = lambda d: {k: (rnd(v) if isinstance(v, dict) else round(v, 3)) for k, v in d.items()}
    R["tables"] = dict(old=rnd(tb0), new=rnd(tb1), on_file=dict(along=g["along"], along_drift=g["along_drift"], across=g["across"]), jitter_assumed=BU.IMAGE["jitter"], drift_ratio=round(tb1["along_drift"] / tb0["along_drift"], 3))
    tab_new = dict(along_drift=g["along_drift"] * tb1["along_drift"] / tb0["along_drift"])       # the figure on file (120 seeds) scaled by the ratio found at 60 seeds
    R["tables"]["row_new"] = round(tab_new["along_drift"], 3)
    # ------------------------------------------------------------------ C3 wafer
    mis_old = B15.MISMATCH; Wh0 = wafer_at(v_old, mis_old); Wh1 = wafer_at(v_new, mis_old); wf = B15R["wafer"]
    t = all(abs(Wh0["matched"][i] - wf["matched"][i]) < 0.002 and abs(Wh0["per_percent"][i] - wf["per_percent"][i]) < 2e-4 for i in (0, 1)) and abs(Wh0["match_for_row_percent"] - PT["wafer"]["reserve"]["match_for_row_percent"]) < 0.15; ok &= t
    print("check 3: wafer heat at 0.30 m/s reproduces budget15.py and point17.py (pattern %.3f / %.3f nm; %.4f nm per percent; removal matched to %.1f%%) -> %s   (%.0f s)" % (*Wh0["matched"], Wh0["per_percent"][0], Wh0["match_for_row_percent"], "PASS" if t else "FAIL", time.time() - t0), flush=True)
    R["wafer"] = dict(old=rnd({k: v for k, v in Wh0.items() if not isinstance(v, list)}), new=rnd({k: v for k, v in Wh1.items() if not isinstance(v, list)}), old_rows={k: [round(x, 4) for x in v] for k, v in Wh0.items() if isinstance(v, list)}, new_rows={k: [round(x, 4) for x in v] for k, v in Wh1.items() if isinstance(v, list)}, mismatch_carried=mis_old)
    # ------------------------------------------------------------------ C2 mirrors
    S70, M0 = mirrors_at(1.2); z7 = TWR["seven_zones"]; mr = B15R["mirrors"]
    t = abs(S70["carried_W"] - z7["carried_W"]) < 0.06 and abs(S70["linear"]["knowledge_percent"] - z7["linear"]["knowledge_percent"]) < 0.006 and abs(M0["level"]["lines"] - mr["level"]["lines"]) < 2e-4 and abs(M0["reference"]["lines"] - B15R["rows"][7]["one"][0]) < 2e-4; ok &= t
    print("check 4: mirror heat at the old level reproduces two17.py and budget15.py (%.1f W carried; zone light to %.2f%%; a 0.5%% step of light moves lines %.4f nm) -> %s   (%.0f s)" % (S70["carried_W"], S70["linear"]["knowledge_percent"], M0["level"]["lines"], "PASS" if t else "FAIL", time.time() - t0), flush=True)
    S71, M1 = mirrors_at(level)
    def mir(S, M): return dict(carried_W=S["carried_W"], hottest_K=S["hottest_K"], trim_mK=S["trim_mK_min"], zone_mW=S["tightest_mW"], zone_percent=S["tightest_percent"], binds=S["binds"], know_linear_percent=S["linear"]["knowledge_percent"], know_quadrature_percent=S["quadrature"]["knowledge_percent"],
                               level_lines=round(M["level"]["lines"], 4), level_cross=round(M["level"]["cross_shape"], 4), reference_lines=round(M["reference"]["lines"], 4), reference_cross=round(M["reference"]["cross_shape"], 4), reference_wf=round(M["reference"]["wf"], 4), knowledge_across=round(M["knowledge_across"], 4),
                               heater_may_move_um=[M["position"]["across"]["tightest_um"], M["position"]["along"]["tightest_um"]], wavefront=round(wavefront(M), 4), wavefront_spare=round(spare(wavefront(M), BU.WAVEFRONT_TARGET), 1))
    R["mirrors"] = dict(old=mir(S70, M0), new=mir(S71, M1)); wf0 = _r("budget/claim15.results.json")["wavefront"]; t = abs(R["mirrors"]["old"]["wavefront"] - wf0) < 5e-4; ok &= t
    print("check 5: the wavefront sum at the old level is the one on file (%.4f nm against %.4f) -> %s" % (R["mirrors"]["old"]["wavefront"], wf0, "PASS" if t else "FAIL"))
    R["mirrors"]["wavefront_room_nm"] = [round(0.8 * BU.WAVEFRONT_TARGET - R["mirrors"]["old"]["wavefront"], 4), round(0.8 * BU.WAVEFRONT_TARGET - R["mirrors"]["new"]["wavefront"], 4)]
    # ------------------------------------------------------------------ C4 mask, C5 dose
    raw = [x * level / 1.2 for x in B15.MASK_RAW]; R["mask"] = dict(old_nm=list(B15.MASK_RAW), new_nm=[round(x, 3) for x in raw], correction_old_percent=round(100 * (1 - 0.20 / B15.MASK_RAW[1]), 1), correction_new_percent=round(100 * (1 - 0.20 / raw[1]), 1), front_K=[round(2.0 * level, 1), round(7.0 * level, 1)])
    R["dose"] = dict(old=dose_at(v_old), new=dose_at(v_new), rated=dict(speed=[round(speed(common[0]), 3), round(speed(worst), 3)], best=dose_at(speed(common[0])), worst=dose_at(speed(worst)))); pd = PT["dose"]["reserve"]
    lw = lambda tot: BU.rss([(n_, v_ * (tot / math.hypot(BU.DOSE["at_point"], BU.DOSE["sensor"]) if n_ == "dose" else 1.0)) for n_, v_ in BU.LINEWIDTH]); R["linewidth"] = dict(old=round(lw(R["dose"]["old"]["total"]), 3), new=round(lw(R["dose"]["new"]["total"]), 3), allowed=BU.LINEWIDTH_ALLOWED, spare_new=round(spare(lw(R["dose"]["new"]["total"]), BU.LINEWIDTH_ALLOWED), 1)); t = R["dose"]["old"]["pulses"] == pd["pulses"] and abs(R["dose"]["old"]["spare_percent"] - pd["spare_percent"]) < 0.06; ok &= t
    print("check 6: dose at 0.30 m/s reproduces point17.py (%d pulses, %+.1f%%) -> %s" % (R["dose"]["old"]["pulses"], R["dose"]["old"]["spare_percent"], "PASS" if t else "FAIL"))
    # ------------------------------------------------------------------ the overlay budget as read, at each ceiling
    T0, like0 = totals(Wh0, M0, S70, 1.2, None, mis_old); t = all(abs(T0["like"][i] / [S17["like"]["read"]["per_wafer"]["along"], S17["like"]["read"]["per_wafer"]["across"]][i] - 1) < 0.01 for i in (0, 1)) and abs(T0["unlike"][0] / S17["unlike"]["read"]["along"] - 1) < 0.01; ok &= t
    print("check 7: the rows rebuilt at the old ceiling give sourced17.py's figures (alike %.3f / %.3f nm against %.3f / %.3f; unlike %.3f against %.3f) -> %s   (%.0f s)" % (*T0["like"], S17["like"]["read"]["per_wafer"]["along"], S17["like"]["read"]["per_wafer"]["across"], T0["unlike"][0], S17["unlike"]["read"]["along"], "PASS" if t else "FAIL", time.time() - t0), flush=True)
    T1, like1 = totals(Wh1, M1, S71, level, tab_new, mis_old)                                   # every requirement in percent, mW, mK as it stood
    T1t, _ = totals(wafer_at(v_new, Wh1["match_for_row_percent"]) if Wh1["match_for_row_percent"] > 0 else Wh1, M1, S71, level, tab_new, Wh1["match_for_row_percent"] or mis_old)
    R["overlay"] = dict(old=T0, new=T1, requirement_one=1.4, requirement_two=2.0)
    for k in ("old", "new"):
        o = R["overlay"][k]; o["spare_like"] = [round(spare(x, 1.4), 1) for x in o["like"]]; o["spare_once_a_lot"] = [round(spare(x, 1.4), 1) for x in o["like_once_a_lot"]]; o["keeps"] = bool(max(o["like"]) <= 1.12)
        cs, ax, room, masks, sem = SO.pair_cases(o["unlike"][0], o["unlike"][1]); o["pair"] = {c["key"]: dict(pair=c["pair"], spare=c["spare"], keeps=c["keeps"], outside=c["outside"]) for c in cs}; o["pair_kept"] = [c["key"] for c in cs if c["keeps"]]
    grown = []
    for a, b in zip(like0, like1):
        if max(abs(b["one"][i] - a["one"][i]) for i in (0, 1)) > 5e-4: grown.append(dict(cause=a["cause"], row=a["row"].split(" (")[0], old=[round(x, 4) for x in a["one"]], new=[round(x, 4) for x in b["one"]]))
    R["overlay"]["rows_changed"] = grown
    # the requirements that would hold the rows where they were
    mo, mn = R["mirrors"]["old"], R["mirrors"]["new"]
    R["requirements"] = [dict(what="each heater zone steady to", old="%.1f mW" % mo["zone_mW"], new="%.1f mW" % mn["zone_mW"], unit="mW", o=mo["zone_mW"], n=mn["zone_mW"]),
        dict(what="each mask's light known, zone by zone, to", old="%.2f%%" % mo["know_linear_percent"], new="%.2f%%" % mn["know_linear_percent"], unit="%", o=mo["know_linear_percent"], n=mn["know_linear_percent"]),
        dict(what="zero-expansion temperature trimmed to", old="%.0f mK" % mo["trim_mK"], new="%.0f mK" % mn["trim_mK"], unit="mK", o=mo["trim_mK"], n=mn["trim_mK"]),
        dict(what="heater pattern placed on the first mirror to", old="%d um" % mo["heater_may_move_um"][0], new="%d um" % mn["heater_may_move_um"][0], unit="um", o=mo["heater_may_move_um"][0], n=mn["heater_may_move_um"][0]),
        dict(what="heat removal by the cooling plates matched to", old="%.1f%%" % Wh0["match_for_row_percent"], new="%.1f%%" % Wh1["match_for_row_percent"], unit="%", o=round(Wh0["match_for_row_percent"], 1), n=round(Wh1["match_for_row_percent"], 1)),
        dict(what="share of the mask's heating its model must take out", old="%.0f%%" % R["mask"]["correction_old_percent"], new="%.0f%%" % R["mask"]["correction_new_percent"], unit="%", o=R["mask"]["correction_old_percent"], n=R["mask"]["correction_new_percent"]),
        dict(what="pulse-to-pulse noise of the source, for a fifth in the dose budget", old="%.2f%%" % R["dose"]["old"]["pulse_noise_for_a_fifth"], new="%.2f%%" % R["dose"]["new"]["pulse_noise_for_a_fifth"], unit="%", o=R["dose"]["old"]["pulse_noise_for_a_fifth"], n=R["dose"]["new"]["pulse_noise_for_a_fifth"])]
    # ------------------------------------------------------------------ the largest ceiling the wavefront's fifth survives, by interpolation between the two levels (rows that grow do so as the square of the level)
    w0_, w1_ = mo["wavefront"], mn["wavefront"]; lim = 0.8 * BU.WAVEFRONT_TARGET
    if w1_ > lim:
        k = (w1_ ** 2 - w0_ ** 2) / (level ** 4 - 1.2 ** 4); lv = (1.2 ** 4 + (lim ** 2 - w0_ ** 2) / k) ** 0.25; R["wavefront_limit"] = dict(level=round(lv, 3), ceiling_W=round(lv * P_DESIGN, 3), spare_worst_percent=round(spare(worst, lv * P_DESIGN), 1), spare_common_percent=round(spare(common[1], lv * P_DESIGN), 1))
    else: R["wavefront_limit"] = None
    R["validation_ok"] = bool(ok); print("(%d s)" % (time.time() - t0)); return R

def table(R):
    n, o, a = R["new"], R["old"], R["all_of_360"]; L = ["| Light at the wafer, 130 wafers an hour at 20 mJ/cm2 | Needed, W | To spare of 1.56 W (as refereed) | To spare of %.3f W (all of 360 W) | To spare of %.3f W (the new ceiling, %d W) | Wafers an hour at the new ceiling |" % (a["ceiling_W"], n["ceiling_W"], n["source_W"]), "|---|---|---|---|---|---|"]
    for k in n["cases"]:
        c = n["cases"][k]; L.append("| %s | %.3f-%.3f | %+.1f%% to %+.1f%% | %+.1f%% to %+.1f%% | %+.1f%% to %+.1f%% | %.1f-%.1f |" % (k, *c["watts"], *o["cases"][k]["spare_percent"], *a["cases"][k]["spare_percent"], *c["spare_percent"], *c["wph_at_ceiling"]))
    M = ["| What the ceiling touches | At 1.56 W (0.30 m/s) | At %.3f W (%.3f m/s) | Reading |" % (n["ceiling_W"], n["speed"]), "|---|---|---|---|"]
    t0, t1 = R["tables"]["old"], R["tables"]["new"]; w0, w1 = R["wafer"]["old"], R["wafer"]["new"]; m0, m1 = R["mirrors"]["old"], R["mirrors"]["new"]; d0, d1 = R["dose"]["old"], R["dose"]["new"]; k0, k1 = R["mask"], R["mask"]
    M += ["| Tables along the scan, one exposure (wafer / mask), nm | %.3f / %.3f | %.3f / %.3f | model, 60 seeds |" % (t0["wafer"]["one"], t0["mask"]["one"], t1["wafer"]["one"], t1["mask"]["one"]),
          "| Tables between two layers, with 100 ppm of drift, nm | %.3f | %.3f | the overlay row moves from %.3f to %.3f |" % (t0["along_drift"], t1["along_drift"], R["tables"]["on_file"]["along_drift"], R["tables"]["row_new"]),
          "| Image blur from the wafer table, nm (0.2 assumed in the image margin) | %.3f | %.3f | %s |" % (t0["wafer"]["blur"], t1["wafer"]["blur"], "inside" if t1["wafer"]["blur"] <= 0.2 else "OUTSIDE the 0.2 nm assumed"),
          "| Heat carried by the heater zones of six mirrors, W | %.1f | %.1f | scales with the light |" % (m0["carried_W"], m1["carried_W"]),
          "| Each heater zone steady to, mW | %.1f | %.1f | REQUIREMENT TIGHTENS |" % (m0["zone_mW"], m1["zone_mW"]),
          "| Each mask's light known zone by zone to | %.2f%% | %.2f%% | REQUIREMENT TIGHTENS |" % (m0["know_linear_percent"], m1["know_linear_percent"]),
          "| Zero-expansion temperature trimmed to, mK | %.0f | %.0f | REQUIREMENT TIGHTENS |" % (m0["trim_mK"], m1["trim_mK"]),
          "| Wavefront budget (0.30 nm; a fifth to spare is 0.240), nm | %.4f (%+.1f%%) | %.4f (%+.1f%%) | %s |" % (m0["wavefront"], m0["wavefront_spare"], m1["wavefront"], m1["wavefront_spare"], "keeps its fifth" if m1["wavefront"] <= 0.24 else "THE FIFTH IS LOST unless the heater reference is held tighter"),
          "| Each cooling plate removes, W/m2; plates below the wafer, K | %.0f; %.1f (%.1f) | %.0f; %.1f (%.1f) | the second figure if half the gas molecules take the wall's temperature |" % (w0["flux_each"], w0["plate_K"], w0["plate_K_half"], w1["flux_each"], w1["plate_K"], w1["plate_K_half"]),
          "| Wafer heating left with the plates matched, nm; removal matched to | %.3f; %.1f%% | %.3f; %.1f%% | %s |" % (w0["matched_largest"], w0["match_for_row_percent"], w1["matched_largest"], w1["match_for_row_percent"], "REQUIREMENT TIGHTENS" if w1["match_for_row_percent"] > 0 else "ABOVE the 0.20 nm one exposure was once allowed, even with the plates perfectly matched; the budget of record carries the pattern itself"),
          "| Mask heating before correction, nm; share its model must take out | %.2f-%.2f; %.0f%% | %.2f-%.2f; %.0f%% | REQUIREMENT TIGHTENS |" % (*k0["old_nm"], k0["correction_old_percent"], *k0["new_nm"], k0["correction_new_percent"]),
          "| Pulses on a point; dose budget to spare | %d; %+.1f%% | %d; %+.1f%% | NOT A FIFTH at either; at the rated speed (%.3f-%.3f m/s) %+.1f%% to %+.1f%%; a fifth at the ceiling needs pulse noise %.2f%% (1.5%% assumed), or %.0f kHz |" % (d0["pulses"], d0["spare_percent"], d1["pulses"], d1["spare_percent"], *R["dose"]["rated"]["speed"], R["dose"]["rated"]["worst"]["spare_percent"], R["dose"]["rated"]["best"]["spare_percent"], d1["pulse_noise_for_a_fifth"], d1["rate_for_a_fifth_kHz"]),
          "| Line-width budget (0.34 nm), nm | %.3f | %.3f | keeps its fifth (%+.1f%%) |" % (R["linewidth"]["old"], R["linewidth"]["new"], R["linewidth"]["spare_new"])]
    ov0, ov1 = R["overlay"]["old"], R["overlay"]["new"]
    N = ["| Overlay with the rows as read (run 2), every requirement in percent, mW and mK as it stood | At 1.56 W | At %.3f W |" % n["ceiling_W"], "|---|---|---|",
         "| Layers printed alike, image re-zeroed at every wafer, along / across, nm (1.4 nm) | %.3f / %.3f (%+.1f%% / %+.1f%%) | %.3f / %.3f (%+.1f%% / %+.1f%%) |" % (*ov0["like"], *ov0["spare_like"], *ov1["like"], *ov1["spare_like"]),
         "| The same, image re-zeroed once a lot, along the scan, nm | %.3f (%+.1f%%) | %.3f (%+.1f%%) |" % (ov0["like_once_a_lot"][0], ov0["spare_once_a_lot"][0], ov1["like_once_a_lot"][0], ov1["spare_once_a_lot"][0]),
         "| Changing errors between unlike layers, along / across, nm | %.3f / %.3f | %.3f / %.3f |" % (*ov0["unlike"], *ov1["unlike"]),
         "| The pair of layers a chip uses, best case computed (profile at 17 places), nm (2.0 nm) | %.3f-%.3f (%+.1f%% to %+.1f%%) | %.3f-%.3f (%+.1f%% to %+.1f%%) |" % (*ov0["pair"]["E"]["pair"], *ov0["pair"]["E"]["spare"], *ov1["pair"]["E"]["pair"], *ov1["pair"]["E"]["spare"])]
    return "\n".join(L) + "\n\n" + "\n".join(M) + "\n\n" + "\n".join(N)

def main():
    R = build(); print("\n" + table(R)); n = R["new"]
    print("\nmarks:", R["marks"]); print("new:", {k: v for k, v in n.items() if k != "cases"}); print("requirements:", [(q["what"], q["old"], q["new"]) for q in R["requirements"]]); print("rows changed:"); [print("   ", g) for g in R["overlay"]["rows_changed"]]
    print("mirrors:", R["mirrors"]); print("wavefront limit:", R["wavefront_limit"]); print("tables:", R["tables"]); print("pair new:", R["overlay"]["new"]["pair"])
    R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest(); json.dump(R, open(HERE + "/light17.results.json", "w"), indent=1, sort_keys=True)
    print("\nvalidation: %s" % ("ALL PASS" if R["validation_ok"] else "FAIL")); return 0 if R["validation_ok"] else 1
if __name__ == "__main__": sys.exit(main())
