#!/usr/bin/env python3
"""Chapter 2, chain 9 run 8 (ledger E58): THE DRAFTER'S RERUNS OF THE ELEVENTH REFEREE PASS on version 1.6.

No model is edited. The referee's own figures are in blueprint/referee/eleventh_figures.json (written by the referee's code,
not by this script); each rerun below is compared with them and the comparison is stored. What is rerun:
 1. THE READING AT EVERY WAFER (finding 1): the gap if 0.43 nm is what averaging ten wafers leaves; layers alike across the scan
    with the same sensor's figure also in the scale row; the plate's mark read at the one figure on file for an alignment
    sensor; what averaging 66 readings costs in wafers an hour.
 2. LIGHT (finding 2): the illuminator's five factors of missing17.py (G16) with 'every facet's light steered into the poles'
    replaced by the pole fill over the 20% the maker's slides give as free of loss (U24); the ceiling that leaves; the source
    if 'one percent of reflectivity' is one point and not one part in a hundred.
 3. THE PAIR OF LAYERS (findings 3, 4, 10): conditions (2) and (5) at their stated limits together; the 17 picked rows scaled;
    slow states that cycle; half a lot bound inside a wafer; the fixed term as a bias; the machine's part against 1.4 nm.
 4. THE TABLES' MARK (finding 5): the wafer table's one-exposure figure with 60 and 120 seeds (python3 eleventh17.py --seeds
    computes them, about five minutes; without the flag the figures stored by the last such run are reused).
 5. THE TWO FIRST DESIGNS (finding 6): the temperature drop from glass to water; the stiffness that uses the 100 ppm.
 6. STALE INPUTS (finding 11): the frame's scale at the bound on mean temperature; alignment at the wafer's edge.
The 34 rows are rebuilt exactly as claim16.py rebuilds them (same calls, same three changes), for layers alike and unlike.
Writes eleventh17.results.json. Run: python3 eleventh17.py (about two minutes; --seeds adds about five)."""
import sys, os, json, math, hashlib
import numpy as np
from scipy.special import ndtr
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
def _r(p): return json.load(open(HERE + "/../" + p))
def spare(v, t): return 100.0 * (t - v) / t
ONE, TWO, NEXT = 1.4, 2.0, 1.9
REF = _r("referee/eleventh_figures.json")
def ref(key): return REF[key]["mine"]

STRINGS_BP = ["Maker's acceptance run of 8 hours at 360 W", "each mask placed by its writer to 1.0 nm at the mask", "the writer places patterns to 1.19 nm or better at the mask", "may be ten wafers' average", "averaged over ten wafers", "read at the wafer to 0.7% for each mask",
              "(ledger G12, OPEN-UNVERIFIED: the classing is the drafter's)", "the heating pattern left, 0.202 nm at its largest", "SOURCED BY INFERENCE", "This design allocates", "which the 415 W source covers", "0.111 / 0.074 nm at the mean plus three standard deviations"]
STRINGS_BT = ["this budget's only margin", "a sum of 200 pulses", "1.16 to 1.22 nm against 1.18", "the strict target", "a heat load equal to 20 mJ/cm2 at 0.30 m/s", "Dose repeats to 0.5% (3 sigma)", "the sharpness budget keeps 8% instead of 22%", "the focus budget no longer closes", "The pair then meets",
              "tests are scored against it", "The height of the patterned surface to 11 nm", "steady to 4 pm", "Marks set this way are failed one time in twenty", "no more than a tenth of that", "meets the wall of BT-03"]

def rows_both():
    import rows17 as RW
    LT, SO, B15 = RW.LT, RW.SO, RW.B15; R, S17, L17 = _r("budget/rows17.results.json"), _r("budget/sourced17.results.json"), _r("budget/light17.results.json"); v, level = R["ceiling"]["speed"], R["ceiling"]["level"]
    Wh = LT.wafer_at(v, B15.MISMATCH); S7, M = LT.mirrors_at(level); tab = dict(along_drift=R["tables_row"]["at_ceiling"])
    k6 = math.tan(math.radians(RW.ANGLE_SRC)) / 4.0; nc = 0.5 * math.hypot(RW.FRONT_NC / k6, RW.BACK_NC / k6); f_mask = nc / S17["mask_height"]["used_nm"]; ratio = R["ripple"]["%g" % RW.RIPPLE_DESIGN]["ratio_drift"]
    e1 = L17["tables"]["new"]["wafer"]["one"]; yaw = RW.HALF_FIELD * math.sqrt(2) * e1 / RW.BASELINE; tilt = RW.ABBE_ARM * math.sqrt(2) * RW.VERTICAL / RW.BASELINE; fs = RW.FRAME_PPB * 1e-9 * RW.FRAME_MK * 1e-3 * RW.WAFER_R * 1e9
    def rows(unlike):
        out = []
        for r in SO.reading(LT.rows_at(Wh, M, S7, level, tab, B15.MISMATCH, unlike), "read"):
            q = dict(r)
            if r["row"].startswith("mask height"): q["one"] = [f_mask * x for x in r["one"]]
            if r["kind"] == "two": q["one"] = [ratio * r["one"][0], r["one"][1]]
            out.append(q)
        return out + [dict(cause="table attitude", row="table yaw", kind="noise", one=[yaw, 0.0], status="COMPUTED"), dict(cause="table attitude", row="table tilt", kind="noise", one=[tilt, tilt], status="ALLOWANCE"),
                      dict(cause="frame temperature", row="the frame's scale across the wafer between alignments", kind="bound", one=[fs, fs], status="COMPUTED")]
    return rows(False), rows(True), SO, RW, LT

def draw(L, i, shape="uniform", n=1000000, seed=17):
    """sourced17.draw with the distribution of a slow state inside its bound as an argument: 'uniform' (the budget's), 'cycling' (a state that swings between its limits: arcsine), 'limits' (at one limit or the other)."""
    rng = np.random.default_rng(seed); d = np.zeros(n); drv = {}
    def u(z):
        x = 2 * ndtr(z) - 1
        return x if shape == "uniform" else (np.sin(0.5 * np.pi * x) if shape == "cycling" else np.sign(x))
    for r in L:
        if r["cause"] not in drv: drv[r["cause"]] = (rng.standard_normal(n), rng.standard_normal(n))
        za, zb = drv[r["cause"]]; v = r["one"][i]; k = r["kind"]
        if k == "noise": d += v * (za - zb) / 3
        elif k == "bound": d += v * (u(za) - u(zb))
        elif k == "one-sided": d += 0.5 * v * (u(za) - u(zb))
        elif k == "two": d += v * za / 3
        elif k != "repeats": raise ValueError(k)
    return d
def total(L, i=0, **kw): return float(np.percentile(np.abs(draw(L, i, **kw)), 99.73))
def near(a, b, tol): return bool(np.all(np.abs(np.array(a, dtype=float) - np.array(b, dtype=float)) <= tol))

def build(seeds=None):
    R = {}; ok = True; RW17, PK, PL, AX, L17, MS, C16 = (_r(p) for p in ("budget/rows17.results.json", "budget/packages17.results.json", "budget/placed17.results.json", "imaging/across17.results.json", "budget/light17.results.json", "budget/missing17.results.json", "budget/claim16.results.json"))
    like, un, SO, RW, LT = rows_both(); f = RW17["final"]; AG = {}
    def agree(name, mine, key, tol, required=True):
        t = near(mine, ref(key), tol); AG[name] = dict(mine=mine, referee=ref(key), agrees=t, required=required); return t or not required
    tl = [round(SO.total(like, i), 3) for i in (0, 1)]; tu = [round(SO.total(un, i), 3) for i in (0, 1)]; t = tl == f["like"] and tu == f["unlike"] and near(tl, [total(like, 0), total(like, 1)], 0.0006); ok &= t
    print("check 0: the rows rebuilt total to rows17.py's figures (%.3f / %.3f alike, %.3f / %.3f unlike) and this script's own draw gives the same -> %s" % (*tl, *tu, "PASS" if t else "FAIL"))
    masks, sem = PL["masks"], PL["sem_as_offset"]; fx = {c["key"]: c["fixed"] for c in PL["cases"]}
    def pair(ch, key="D", m=None, off=None): m = masks if m is None else m; off = sem if off is None else off; return [round(math.sqrt(ch ** 2 + fx[key][j] ** 2 + m ** 2) + off[j], 3) for j in (0, 1)]
    # ---------------------------------------------------------------- 1. the reading at every wafer
    rd = PK["reading"]; one = rd["cases"]["the reported figure if it is what averaging ten wafers leaves (x 3.16 for one)"]; need = rd["largest_for_the_pair_nm"]; gap = one["reading"][0] / need
    row = lambda L, start: [q for q in L if q["row"].startswith(start)][0]
    sc = row(like, "scale across the scan")["one"][1]; rdg = row(like, "the per-wafer reading")["one"]; plate = row(like, "the alignment sensor reading the plate")["one"][0]; SENSOR = 0.035
    def swap(L, start, one_): return [dict(q, one=one_) if q["row"].startswith(start) else q for q in L]
    L43 = swap(swap(like, "the per-wafer reading", [rd["reported"], rd["reported"]]), "scale across the scan", [0.0, math.sqrt(sc ** 2 - SENSOR ** 2 + rd["reported"] ** 2)]); ax43 = round(total(L43, 1), 3)
    Lp = swap(like, "the alignment sensor reading the plate", [1.0, 1.0]); p1 = round(total(Lp, 0), 3); Lp16 = swap(like, "the alignment sensor reading the plate", [0.25, 0.25]); p16 = round(total(Lp16, 0), 3)
    nread = (one["reading"][0] / need) ** 2; cost = (nread - 1) * 3 * 0.070; c = L17["cost_s"]; ev = c["calibration"] + c["plate"]; W = RW17["ceiling"]["W"]; wph66 = [round(LT.wph(W, x + ev + cost), 1) for x in sorted(c["readings"], reverse=True)]
    R["reading"] = dict(one_reading_nm=one["reading"][0], needed_nm=need, gap=round(gap, 1), alike=one["like"], pair_along_D=one["along_D"], without_reading=f["once_a_lot"], across_with_scale_row=ax43, across_printed=rd["cases"]["the reported figure as it stands"]["like"][1],
                        plate_at_1nm=p1, plate_16_readings=p16, readings_to_average=round(nread, 1), seconds_a_wafer=round(cost, 1), wph_at_ceiling=wph66)
    t = agree("gap", round(gap, 1), "gap of the per-wafer reading: published single reading / needed", 0.11) and agree("pair D at 1.36 nm", one["along_D"], "pair along D, reading 1.36 nm (0.43 nm is 'after 10 wafers averaging'), nm", 0.004) and agree("across, scale row too", ax43, "overlay alike ACROSS, reading at 0.43 nm with the same sensor's figure also in the cross-scan scale row", 0.012); ok &= t
    print("1. the reading: one reading %.2f nm against %.3f needed = %.1f times; alike %.3f nm, the pair %.3f-%.3f nm; across the scan with the scale row's sensor changed too %.3f nm (printed %.3f); the plate's mark at 1.0 nm: %.3f nm, sixteen readings averaged %.3f; %.0f readings averaged cost %.1f s a wafer: %.1f-%.1f wafers an hour at the ceiling -> %s"
          % (one["reading"][0], need, gap, one["like"][0], *one["along_D"], ax43, R["reading"]["across_printed"], p1, p16, nread, cost, *wph66, "PASS" if t else "FAIL"))
    # ---------------------------------------------------------------- 2. light
    il = PK["illuminator"]; fac = MS["illuminator"]["factors"]; rest = MS["illuminator"]["product"] / fac[0][1]; steer = [il["fill_two"] / il["free_new"], il["fill_four"] / il["free_new"]]; pas = [rest * s for s in steer]; n = L17["new"]; lg = PK["light"]
    ceil370 = sorted(n["ceiling_W"] * p / il["allocation"] for p in pas); ceil415_end = sorted(lg["fresh_with_new_source"] * lg["factor"] * p / il["allocation"] for p in pas); wl, ww = n["cases"]["every reading, the calibration and the plate reading; lots falling well"], n["cases"]["the same, and one table slot idling a lot (the worst listed case)"]
    point = (0.66 / 0.67) ** lg["reflections"]; src_point = lg["source_was"] / point
    R["light"] = dict(other_four_factors=round(rest, 4), steering=[round(s, 3) for s in steer], passes=[round(p, 3) for p in pas], floor=il["floor"], ceiling_370W=[round(x, 3) for x in ceil370], ceiling_415W_end_of_life=[round(x, 3) for x in ceil415_end], needed_well=wl["watts"], needed_worst=ww["watts"],
                      spare_worst_end_of_life=[round(spare(ww["watts"][1], ceil415_end[0]), 1), round(spare(ww["watts"][0], ceil415_end[1]), 1)], spare_well_end_of_life=[round(spare(wl["watts"][1], ceil415_end[0]), 1), round(spare(wl["watts"][0], ceil415_end[1]), 1)],
                      factor_if_one_point=round(point, 4), source_if_one_point=round(src_point, 1))
    t = agree("ceiling", [round(x, 3) for x in ceil370], "ceiling at the wafer with that illuminator, W (370 W source)", 0.006) and agree("source if a point", round(src_point, 1), "light at end of life if 'one percent of reflectivity' is one POINT (67 to 66): source W", 0.3) and max(pas) < il["floor"]; ok &= t
    print("2. light: the other four factors %.3f; steering %.3f / %.3f; the illuminator passes %.1f%% / %.1f%% (floor %.1f%%); ceiling %.3f-%.3f W with 370 W, %.3f-%.3f W with 415 W at the end of the mirrors' life, against %.3f-%.3f W needed in the worst listed case (%+.1f%% to %+.1f%%); if 1%% is one point of reflectivity: factor %.4f, source %.1f W -> %s"
          % (rest, *steer, 100 * pas[0], 100 * pas[1], 100 * il["floor"], *ceil370, *ceil415_end, *ww["watts"], *R["light"]["spare_worst_end_of_life"], point, src_point, "PASS" if t else "FAIL"))
    # ---------------------------------------------------------------- 3. the pair
    w_lim = PK["writer"]["largest_for_the_pair_nm_at_mask"]; m_lim = math.sqrt(2) * w_lim / 4.0; ch_lim = total(swap(un, "the per-wafer reading", [need, need]), 0); both = pair(ch_lim, m=m_lim)
    pick = lambda q: q.get("status") == "ALLOWANCE"; base = pair(tu[0])
    def upper(fac_): return pair(total(SO.scaled(un, fac_, pick), 0))[1]
    lo, hi = 1.0, 1.2
    for _ in range(18):
        mid = 0.5 * (lo + hi); lo, hi = (mid, hi) if upper(mid) < (1 - 0.2) * TWO else (lo, mid)
    p105 = pair(total(SO.scaled(un, 1.05, pick), 0)); cyc_l, cyc_u = total(like, 0, shape="cycling"), total(un, 0, shape="cycling"); lim_l, lim_u = total(like, 0, shape="limits"), total(un, 0, shape="limits")
    half = lambda L: [dict(q, one=[2.5 * x for x in q["one"]]) if "inside one wafer: a fifth of the bound" in q["row"] else q for q in L]; whole = lambda L: [dict(q, one=[5.0 * x for x in q["one"]]) if "inside one wafer: a fifth of the bound" in q["row"] else q for q in L]
    h_l, h_u, w_l, w_u = total(half(like), 0), total(half(un), 0), total(whole(like), 0), total(whole(un), 0)
    bias = [round(math.hypot(tu[0], masks) + fx["D"][j] + sem[j], 3) for j in (0, 1)]; part = {k: [round(math.hypot(tu[0], fx[k][j]), 3) for j in (0, 1)] for k in ("D", "E")}
    R["pair"] = dict(base=base, depth_of_the_fifth_nm=round((1 - 0.2) * TWO - base[1], 3), both_limits=both, changing_at_reading_limit=round(ch_lim, 3), masks_at_writer_limit=round(m_lim, 3), picked_rows_factor_losing_the_fifth=round(lo, 3), picked_rows_5_percent=p105,
                     cycling=dict(alike=round(cyc_l, 3), pair=pair(cyc_u)), at_limits=dict(alike=round(lim_l, 3), pair=pair(lim_u)), half_lot_bound=dict(alike=round(h_l, 3), pair=pair(h_u)), whole_lot_bound=dict(alike=round(w_l, 3), pair=pair(w_u)),
                     fixed_as_bias=bias, machine_part_against_1p4=part, machine_part_spare={k: [round(spare(v[1], ONE), 1), round(spare(v[0], ONE), 1)] for k, v in part.items()})
    t = agree("both limits", both, "pair along D with conditions 2 and 5 BOTH at their stated limits (writer 1.19 nm, reading 0.167 nm), nm", 0.004) and agree("picked rows factor (NOT reproduced: stated as a difference)", round(lo, 3), "pair D: factor on the 17 picked rows at which the fifth is lost (upper end)", 0.006, required=False) and near(p105, [1.474, 1.605], 0.004) \
        and agree("cycling pair", pair(cyc_u), "pair along D, slow states cycling (arcsine), nm", 0.012) and agree("half lot bound", pair(h_u), "pair along D, a slow state covers half its lot bound inside a wafer, nm", 0.012) and agree("bias", bias, "pair along D with the fixed term added as a bias, nm", 0.008) \
        and agree("cycling and limits, alike", [round(cyc_l, 3), round(lim_l, 3)], "alike, slow states cycling (arcsine) / at limits along nm", 0.012); ok &= t
    print("3. the pair (as printed %.3f-%.3f nm; its fifth is %.3f nm deep): both limits %.3f-%.3f; fifth lost with the picked rows x %.3f (x 1.05: %.3f-%.3f); slow states cycling %.3f-%.3f (alike %.3f), at their limits %.3f-%.3f (alike %.3f); half a lot bound inside a wafer %.3f-%.3f (alike %.3f), the whole %.3f-%.3f (alike %.3f); the fixed term as a bias %.3f-%.3f; the machine's part against 1.4 nm: D %.3f-%.3f, E %.3f-%.3f -> %s"
          % (*base, R["pair"]["depth_of_the_fifth_nm"], *both, lo, *p105, *pair(cyc_u), cyc_l, *pair(lim_u), lim_l, *pair(h_u), h_l, *pair(w_u), w_l, *bias, *part["D"], *part["E"], "PASS" if t else "FAIL"))
    # ---------------------------------------------------------------- 4. the tables' mark
    S = seeds if seeds is not None else (_r("budget/eleventh17.results.json").get("tables", {}).get("by_seeds") if os.path.exists(HERE + "/eleventh17.results.json") else None)
    if S:
        sys.path.insert(0, HERE + "/.."); import build_tests as BT_
        R["tables"] = dict(by_seeds=S, carried=RW17["ripple"]["%g" % RW.RIPPLE_DESIGN]["wafer"]["one"], mark=BT_.MARKS9["wafer"], pair_row_carried=RW17["tables_row"]["with_ripple"]["%g" % RW.RIPPLE_DESIGN])
        rs = ref("wafer table one exposure, mean+3sd, nm: 30 / 60 / 120 / 240 seeds"); t = near([S["60"]["wafer_one"], S["120"]["wafer_one"]], rs[1:3], 0.004) and min(S["60"]["wafer_one"], S["120"]["wafer_one"]) > BT_.MARKS9["wafer"]; ok &= t; AG["tables seeds"] = dict(mine=[S["60"]["wafer_one"], S["120"]["wafer_one"]], referee=rs[1:3], agrees=t)
        print("4. the wafer table's one exposure, mean plus three standard deviations: %.3f nm on 30 seeds (carried), %.3f on 60, %.3f on 120 (the referee: %.3f, %.3f): above the mark of %.3f nm, so a machine behaving as the model fails it more often than not -> %s" % (R["tables"]["carried"], S["60"]["wafer_one"], S["120"]["wafer_one"], rs[1], rs[2], BT_.MARKS9["wafer"], "PASS" if t else "FAIL"))
    else: print("4. the tables' seeds: NOT RUN (use --seeds)")
    # ---------------------------------------------------------------- 5. the two first designs
    co = PK["cooling"]; Lc, kw = 0.2, 0.6; area = co["channels"] * math.pi * co["channel_mm"] * 1e-3 * Lc; drop = [1e3 * co["first_mirror_W"] / (nu * kw / (co["channel_mm"] * 1e-3) * area) for nu in (4.36, 3.66)]
    fsd = PK["fine_stage"]; force = 20.0 * 20.0; stiff = fsd["allowed_ppm"] * 1e-6 * force / (fsd["follow_um"] * 1e-6)
    R["designs"] = dict(film_drop_mK=[round(x) for x in drop], channel_length_m_assumed=Lc, trim_mK=co["trim_mK"], times_the_trim=[round(x / co["trim_mK"], 1) for x in drop], stiffness_N_per_m=round(stiff), force_N=force)
    t = near(round(stiff), ref("fine stage: parasitic stiffness between coarse and fine stage that alone uses 100 ppm, N/m"), 1) and drop[0] > 3 * co["trim_mK"]; ok &= t
    print("5. first designs: glass to water, fully developed laminar flow in %d channels of %.0f mm taken as %.1f m long: %d-%d mK, %.1f-%.1f times the %d mK trim (the referee, with developing flow as well: %d-%d mK); a stiffness of %d N/m between the stages uses all of the 100 ppm over 8 micrometres -> %s"
          % (co["channels"], co["channel_mm"], Lc, *R["designs"]["film_drop_mK"], *R["designs"]["times_the_trim"], co["trim_mK"], *ref("cooling: film drop glass to water in laminar flow, mK"), stiff, "PASS" if t else "FAIL"))
    # ---------------------------------------------------------------- 6. stale inputs
    fs15 = RW.FRAME_PPB * 1e-9 * 15e-3 * RW.WAFER_R * 1e9; Lf = swap(like, "the frame's scale across the wafer", [fs15, fs15]); a_fs = round(total(Lf, 0), 3); S17 = _r("budget/sourced17.results.json"); edge = S17["alignment"]["at_edge"]; a_edge = round(total(swap(like, "alignment sensor and mark quality", [edge, edge]), 0), 3)
    R["stale"] = dict(frame_scale_at_15mK=round(fs15, 4), frame_scale_carried=RW17["missing"]["frame_scale"], alike_with_it=a_fs, alignment_at_edge=edge, alike_at_edge=a_edge, plates_mismatch_carried=L17["wafer"]["mismatch_carried"], plates_mismatch_derived_at_ceiling=L17["wafer"]["new"]["match_for_row_percent"],
                      mask_row=C16["mask_row"])
    t = abs(fs15 - 0.045) < 0.0006 and abs(a_edge - 0.953) < 0.006; ok &= t
    print("6. stale inputs: the frame's scale at the 15 mK bound on mean temperature %.3f nm (carried %.4f), layers alike then %.3f nm; alignment at the wafer's edge %.3f nm: layers alike %.3f nm (the referee: 0.953); the plates' mismatch carried %.1f%%, its own derivation at the ceiling %.1f%% -> %s"
          % (fs15, RW17["missing"]["frame_scale"], a_fs, edge, a_edge, L17["wafer"]["mismatch_carried"], L17["wafer"]["new"]["match_for_row_percent"], "PASS" if t else "FAIL"))
    # ---------------------------------------------------------------- 7. contradictions and wording, by search of the documents as refereed
    cur = open(HERE + "/../referee/BLUEPRINT.as_refereed_eleventh.md", encoding="utf-8").read(); bt = open(HERE + "/../referee/BUILD_TESTS.as_refereed_eleventh.md", encoding="utf-8").read()
    found = [x for x in STRINGS_BP if x in cur] + [x for x in STRINGS_BT if x in bt]; R["strings"] = dict(searched=len(STRINGS_BP) + len(STRINGS_BT), present=len(found)); t = len(found) == len(STRINGS_BP) + len(STRINGS_BT); ok &= t
    print("7. contradictions and wording above label: %d of the %d strings searched are present in the documents as refereed -> %s" % (len(found), len(STRINGS_BP) + len(STRINGS_BT), "PASS" if t else "FAIL"))
    # ---------------------------------------------------------------- 8. the checker: the referee's own list, run again by the drafter on a copy of the commit refereed
    p_ = HERE + "/../referee/eleventh_tamper.rerun.json"
    if os.path.exists(p_):
        tr = json.load(open(p_)); R["checker"] = tr; t = near([tr["blueprint"][0], tr["blueprint"][1], tr["build_tests"][0], tr["build_tests"][1]], ref("checker: single changes to the current part of BLUEPRINT.md caught") + ref("checker: single changes to BUILD_TESTS.md caught"), 0) and near(tr["other"], ref("checker: other changes (results alone, two files together, ledger, History, notes) caught"), 0); ok &= t
        print("8. the checker, the referee's list run again: %d of %d in the current part, %d of %d in the build tests, %d of %d other changes -> %s" % (*tr["blueprint"], *tr["build_tests"], *tr["other"], "PASS" if t else "FAIL"))
    R["against_referee"] = AG; R["validation_ok"] = bool(ok and all(v["agrees"] for v in AG.values() if v.get("required", True)))
    return R
def run_seeds():
    import rows17 as RW; v = _r("budget/rows17.results.json")["ceiling"]["speed"]; out = {}
    for n in (60, 120):
        tb = RW.tables_with(RW.RIPPLE_DESIGN, v, nseed=n); out[str(n)] = dict(wafer_one=round(tb["wafer"]["one"], 4), mask_one=round(tb["mask"]["one"], 4), along_drift=round(tb["along_drift"], 4)); print("   %d seeds: %s" % (n, out[str(n)]), flush=True)
    return out
if __name__ == "__main__":
    R = build(run_seeds() if "--seeds" in sys.argv else None); R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest()
    json.dump(R, open(HERE + "/eleventh17.results.json", "w"), indent=1, sort_keys=True)
    for k, v in R["against_referee"].items(): print("   %-28s mine %s  referee %s  %s" % (k, v["mine"], v["referee"], "agrees" if v["agrees"] else ("DIFFERS (stated)" if not v.get("required", True) else "DIFFERS")))
    print("\nvalidation: %s" % ("ALL PASS" if R["validation_ok"] else "FAILED")); sys.exit(0 if R["validation_ok"] else 1)
