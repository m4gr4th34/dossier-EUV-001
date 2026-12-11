#!/usr/bin/env python3
"""Chapter 2, chain 10 run 1 (ledger E60, H20): THE LIGHT BUDGET ONCE, with the illuminator's loss counted once.

The eleventh referee pass (finding 2, confirmed in eleventh17.py, ledger E58) showed that version 1.6 justified the share of
light its illuminator passes, 66%, twice: once as every loss that is not a reflection (ledger G16: five factors, with all light
steered into the poles taken as free of loss), and once as the cost of poles that fill 13% of the pupil where the makers report
no loss only down to 20% (ledger U24, U32). This script counts it once, in two ways, and edits no model:

 A. THE POLES ARE ENLARGED TO A FIFTH OF THE PUPIL (imaging/poles20.py, ledger E59): steering into the poles is then inside what
    the makers report as free of loss, and the 66% is again one allocation for everything that is not a reflection.
 B. THE POLES STAY AS IN VERSION 1.6: the illuminator switches channels off in proportion to the fill (packages17.py's
    inference), on top of the 66% - or, in the eleventh referee's reading, on top of the four unsourced factors of G16.

For each: the light at the wafer of a fresh machine and at the end of the mirrors' life with the 415 W source (never raised
here), the spare over what 130 wafers an hour at 20 mJ/cm2 needs with every per-wafer cost counted, as (ceiling - needed) /
ceiling, and the wafers an hour that ceiling makes. Beside the design's own share of 0.52% stand the two ends of the share
inferred for the maker's machine (ledger H4: 0.49% to 0.64%), and the two readings of 'one percent of reflectivity a mirror'
(ledger U28: its sources put ten mirrors at ten percent, which is one part in a hundred each; one point of 67 is carried beside).
The wafer never gets more than the ceiling the tables, heaters and cooling were sized for in light17.py (1.924 W).

 C. MIRROR HEAT (two17.state, as light17.py calls it at the ceiling): the four corner zones of the contact layer enlarged to the
    new poles. The zones of the lines' poles are NOT re-shaped: the heat model draws round spots and a leaf is not round.

CHECKS: 1 the watts needed are light17.py's; 2 case A at the design's share is the margin version 1.6 stated; 3 case B in the
referee's reading is eleventh17.py's ceiling; 4 the seven-zone heat state at the ceiling is light17.py's.
Run: python3 light20.py (under a minute). Writes light20.results.json."""
import sys, os, math, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
for d_ in ("heat", "imaging", "light", "stage", "optics"): sys.path.insert(0, HERE + "/../" + d_)
import light17 as L17
TW = L17.TW
def _r(p): return json.load(open(HERE + "/../" + p))
SRC, REFLECTIONS, MIRROR, FREE = 415.0, 11, 0.67, 0.20              # W in band at the doorway (G30); reflections incl. the mask; reflectivity of a mirror in the count (G5); fill free of loss (U24, U32)
SHARE = L17.P_DESIGN / L17.SRC_DESIGN; H4 = (0.0049, 0.0064); ALLOC = L17.ILLUM; FOUR = 0.90 * 0.88 * 0.95 * 0.95                       # the design's share of the doorway's light at the wafer; the maker's, inferred; G16's factors
EOL_PART = (1 - 0.01) ** REFLECTIONS; EOL_POINT = ((MIRROR - 0.01) / MIRROR) ** REFLECTIONS
def spare(v, t): return 100.0 * (t - v) / t
def build():
    R = {}; ok = True; LT = _r("budget/light17.results.json"); PK = _r("budget/packages17.results.json"); E11 = _r("budget/eleventh17.results.json"); P20 = _r("imaging/poles20.results.json")
    CEIL = LT["new"]["ceiling_W"]; c = LT["cost_s"]; READ = tuple(c["readings"]); e_well = c["calibration"] + c["plate"]; e_worst = e_well + c["idle_slot"]
    well = [L17.watts(r + e_well) for r in READ]; worst = [L17.watts(r + e_worst) for r in READ]; KS = list(LT["new"]["cases"])
    t = [round(x, 3) for x in well] == LT["new"]["cases"][KS[0]]["watts"] and [round(x, 3) for x in worst] == LT["new"]["cases"][KS[1]]["watts"]; ok &= t
    print("check 1: 130 wafers an hour needs %.3f-%.3f W (%.3f-%.3f W in the worst listed case), as in light17.py -> %s" % (*well, *worst, "PASS" if t else "FAIL"))
    R["needed"] = dict(well=[round(x, 3) for x in well], worst=[round(x, 3) for x in worst]); R["ceiling_sized_W"] = CEIL; R["source_W"] = SRC
    R["end_of_life"] = dict(one_part_in_a_hundred=round(EOL_PART, 4), one_point=round(EOL_POINT, 4), reflections=REFLECTIONS)
    fills_B = (PK["illuminator"]["fill_two"], PK["illuminator"]["fill_four"]); steer_B = tuple(min(1.0, f / FREE) for f in fills_B)
    fills_A = (P20["lines"]["leaf20"]["fill_percent"] / 100, P20["contacts"]["r0224"]["fill_percent"] / 100); steer_A = tuple(min(1.0, f / FREE) for f in fills_A)
    R["fill"] = dict(A=[round(100 * f, 1) for f in fills_A], B=[round(100 * f, 1) for f in fills_B], free_of_loss_from=100 * FREE, steering_A=[round(s, 3) for s in steer_A], steering_B=[round(s, 3) for s in steer_B])
    def case(share, steer, eol):
        lo, hi = sorted(SRC * share * s for s in steer); fresh = [min(CEIL, lo), min(CEIL, hi)]; end = [min(CEIL, lo * eol), min(CEIL, hi * eol)]
        return dict(share_percent=round(100 * share, 3), illuminator_percent=[round(100 * ALLOC * share / SHARE * s, 1) for s in sorted(steer)], fresh_W=[round(x, 3) for x in fresh], end_W=[round(x, 3) for x in end],
                    spare_well=[round(spare(well[1], end[0]), 1), round(spare(well[0], end[1]), 1)], spare_worst=[round(spare(worst[1], end[0]), 1), round(spare(worst[0], end[1]), 1)],
                    wph_well=[round(L17.wph(end[0], READ[1] + e_well), 1), round(L17.wph(end[1], READ[0] + e_well), 1)], wph_worst=[round(L17.wph(end[0], READ[1] + e_worst), 1), round(L17.wph(end[1], READ[0] + e_worst), 1)],
                    rating_shown=bool(end[0] >= worst[1]), rating_shown_lots_well=bool(end[0] >= well[1]), keeps=bool(spare(worst[1], end[0]) >= 100 * L17.RULE))
    R["cases"] = {
        "A1": dict(name="A. Poles filling a fifth of the pupil; the illuminator at the design's allocation", **case(SHARE, steer_A, EOL_PART)),
        "A2": dict(name="A, at the low end of the share inferred for the maker's machine", **case(H4[0], steer_A, EOL_PART)),
        "A3": dict(name="A, if one percent of reflectivity is one point of 67", **case(SHARE, steer_A, EOL_POINT)),
        "A4": dict(name="A, at the low end and with one point", **case(H4[0], steer_A, EOL_POINT)),
        "A5": dict(name="A, at the high end of the share inferred for the maker's machine", **case(H4[1], steer_A, EOL_PART)),
        "B1": dict(name="B. Poles as in version 1.6; channels switched off in proportion, on top of the allocation", **case(SHARE, steer_B, EOL_PART)),
        "B2": dict(name="B, on the four unsourced factors of G16 (the eleventh referee's reading)", **case(SHARE * FOUR / ALLOC, steer_B, EOL_PART))}
    A1, B1, B2 = R["cases"]["A1"], R["cases"]["B1"], R["cases"]["B2"]
    t = A1["spare_worst"] == LT["new"]["cases"][KS[1]]["spare_percent"] and A1["wph_worst"] == LT["new"]["cases"][KS[1]]["wph_at_ceiling"] and A1["end_W"] == [CEIL, CEIL]; ok &= t
    print("check 2: case A at the design's share is the margin version 1.6 stated (%+.1f%% to %+.1f%% in the worst listed case, %.1f-%.1f wafers an hour) -> %s" % (*A1["spare_worst"], *A1["wph_worst"], "PASS" if t else "FAIL"))
    t = all(abs(a - b) < 0.002 for a, b in zip(B2["end_W"], E11["light"]["ceiling_415W_end_of_life"])) and abs(FOUR - E11["light"]["other_four_factors"]) < 1e-4 and abs(EOL_POINT - E11["light"]["factor_if_one_point"]) < 1e-4; ok &= t
    print("check 3: case B in the referee's reading is eleventh17.py's ceiling at the end of the mirrors' life (%.3f-%.3f W against %.3f-%.3f W) -> %s" % (*B2["end_W"], *E11["light"]["ceiling_415W_end_of_life"], "PASS" if t else "FAIL"))
    # what the illuminator must pass
    R["floor"] = dict(bare_need_percent=round(100 * ALLOC * worst[1] / (SRC * SHARE * EOL_PART), 1), for_a_fifth_percent=round(100 * ALLOC * worst[1] / (1 - L17.RULE) / (SRC * SHARE * EOL_PART), 1), allocation_percent=100 * ALLOC,
                      inferred_for_the_maker_percent=[round(100 * ALLOC * h / SHARE, 1) for h in H4], four_factors_percent=round(100 * FOUR, 1), share_for_a_fifth_percent=round(100 * worst[1] / (1 - L17.RULE) / (SRC * EOL_PART), 3))
    R["fresh_available_W"] = round(SRC * SHARE, 3); R["source_used_fresh_W"] = round(CEIL / SHARE)
    # C. mirror heat with the corner zones enlarged
    def s7(DRn):
        keep = (TW.RES_LEVEL, TW.DR); TW.RES_LEVEL = LT["new"]["level"]; TW.DR = DRn
        try:
            F = _r("heat/flood17.results.json"); dip = {k: v for k, v in F["set"].items() if k.startswith("dipole") and "75%" not in k}; w3 = {z: F["useful_envelope"][z] for z in TW.Z3}
            Z7 = dict(TW.Z3, **{z: (TW.Z7[z][0], TW.Z7[z][1], DRn) for z in TW.Z7 if z.startswith("d")}); con = {"four diagonal poles, contacts at 54 nm pitch, dense": {z: TW.CORNER for z in Z7 if z.startswith("d")}, "four diagonal poles, contacts a quarter as dense": {z: TW.CORNER / 4 for z in Z7 if z.startswith("d")}}
            S = TW.state(Z7, dict(w3, **{z: TW.CORNER for z in Z7 if z.startswith("d")}), dict(dip, **con))
        finally: TW.RES_LEVEL, TW.DR = keep
        return dict(carried_W=S["carried_W"], hottest_K=S["hottest_K"], trim_mK=S["trim_mK_min"], zone_mW=S["tightest_mW"], binds=S["binds"], tightest_mirror=S["tightest_mirror"], tightest_zone=S["tightest_zone"], know_linear_percent=S["linear"]["knowledge_percent"], contacts_moved_by_2_percent=S["linear"]["know2_contacts_corr"])
    h0 = s7(0.18); h1 = s7(P20["contacts"]["r0224"]["radius"]); m = LT["mirrors"]["new"]
    t = h0["carried_W"] == m["carried_W"] and h0["zone_mW"] == m["zone_mW"] and h0["know_linear_percent"] == m["know_linear_percent"] and h0["trim_mK"] == m["trim_mK"]; ok &= t
    print("check 4: seven zones at the ceiling reproduce light17.py (%.1f W carried, zones steady to %.1f mW, zone light to %.2f%%, trim %.0f mK) -> %s" % (h0["carried_W"], h0["zone_mW"], h0["know_linear_percent"], h0["trim_mK"], "PASS" if t else "FAIL"))
    R["heat"] = dict(corners_as_before=h0, corners_enlarged=h1, lines_zones_reshaped=False); R["validation_ok"] = bool(ok); return R
def table(R):
    rg = lambda v, f="%.3f": (f % v[0]) if abs(v[0] - v[1]) < 5e-4 else (f + " to " + f) % tuple(v); sp = lambda v: "%+.1f%% to %+.1f%%" % tuple(v) if v[0] != v[1] else "%+.1f%%" % v[0]
    out = ["| Case | Share of the doorway's light at the wafer, fresh | The illuminator passes | At the wafer, fresh (W) | At the wafer at the end of the mirrors' life, 415 W (W) | Spare over the need, lots falling well | Spare, worst listed case | Wafers an hour at that ceiling, worst listed case | Does the ceiling cover the need in the worst listed case? |", "|---|---|---|---|---|---|---|---|---|"]
    for k in ("A1", "A2", "A3", "A4", "A5", "B1", "B2"):
        c = R["cases"][k]; shown = ("yes, with a fifth to spare" if c["keeps"] else "yes, with less than a fifth") if c["rating_shown"] else ("NO; only if lots fall well" if c["rating_shown_lots_well"] else "NO")
        out.append("| %s | %.2f%% | %s | %s | %s | %s | %s | %s | %s |" % (c["name"], c["share_percent"], rg(c["illuminator_percent"], "%.1f%%"), rg(c["fresh_W"]), rg(c["end_W"]), sp(c["spare_well"]), sp(c["spare_worst"]), rg(c["wph_worst"], "%.1f"), shown))
    return "\n".join(out)
if __name__ == "__main__":
    R = build(); R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest(); json.dump(R, open(HERE + '/light20.results.json', 'w'), indent=1, sort_keys=True)
    print(table(R)); print(json.dumps(R["floor"])); print(json.dumps(R["heat"])); print(json.dumps(R["fill"])); print("\nvalidation: %s" % ("ALL PASS" if R["validation_ok"] else "FAIL")); sys.exit(0 if R["validation_ok"] else 1)
