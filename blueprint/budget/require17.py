#!/usr/bin/env python3
"""Chapter 2, chain 8 run 1 (ledger U9, G20, E45; since run 2 with the cases of tables17.results.json, E46): THE REQUIREMENT, AND EVERY CASE ON FILE AGAINST IT.

On 2026-12-10 the author delegated the choice of the overlay target to the drafter ('do research and make an informed decision
on what "useful" is for overlay') and asked that a 360 W source be adopted if such a source is reasonable. The drafter decided,
from published figures (all REPORTED; expedition/research_notes/useful_target_and_source_2026-12-10.md):

  REQUIREMENT_ONE = 1.4 nm  two layers on ONE machine and the SAME wafer table (the maker's 'dedicated chuck overlay')
  REQUIREMENT_TWO = 2.0 nm  the table or the machine differs (the maker's 'matched-machine overlay')

the maker's figures for the machine on which chips of this generation first went into volume production. The pair used until
now as 'strict' (1.046 / 1.177 nm, scaled from the maker's newest machine) is kept as a COMPARISON. The rule of a fifth to spare
stays. This script computes no new physics. It reads the results the models last wrote and scores every overlay case on file
against the requirement and against the comparison pair, in one table; and it states what a 360 W source buys. The constants
live here for this run; overlay17.py (which eight scripts assert on) takes them over when its rows are rebooked.
BLUEPRINT.md carries the table between the markers REQUIREMENT CASES BEGIN / END; consistency.py fails if they differ."""
import sys, os, json, math, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import overlay17 as OV
REQUIREMENT_ONE, REQUIREMENT_TWO = 1.4, 2.0
COMPARISON_ONE, COMPARISON_TWO = OV.TARGET_ONE, OV.TARGET_TWO
FIFTH = 20.0
SOURCE_W, SOURCE_USED_DESIGN, WAFER_DESIGN, WAFER_CEILING = 360.0, 250.0, 1.30, 1.56
LASER_KW_AT_250 = 21.5          # ledger G1 / K7: the published 2019 operating point, REPORTED
def _r(p): return json.load(open(HERE + "/../" + p))
def spare(v, t): return 100.0 * (t - v) / t
def verdict(lo):
    return "keeps a fifth" if lo >= FIFTH else ("inside, less than a fifth" if lo >= 0 else "OUTSIDE")
def cases():
    N, GR, UC, PF = _r("budget/ninth17.results.json"), _r("budget/grouping17.results.json"), _r("budget/usecase17.results.json"), _r("imaging/profile17.results.json")
    TB = _r("budget/tables17.results.json"); assert TB["requirement"] == dict(one=REQUIREMENT_ONE, two=REQUIREMENT_TWO) and TB["validation_ok"]; tc = TB["changing"]
    f1, f2, f3, md, r5 = N["finding1"], N["finding2"], N["finding3"], N["moderate"], GR["run5"]
    s17 = sorted(3 * PF[k]["sampled"]["17"] for k in ("f2", "f3"))                    # left between 17 points, 3 sigma
    two_lin, two_bow = UC["fixed"]["17 nm lines"]["two_lin"], UC["fixed"]["17 nm lines"]["two_bow"]
    pair2 = sorted(PF[k]["two_machines_fixed3"] for k in ("f2", "f3"))
    ot, ot3 = f1["other_table"]["p90"]["changing"], f1["other_table"]["p997"]["changing"]
    h = math.hypot
    C = [  # (scope, label, along [lo, hi], across or None, ledger rows)
     ("one", "identical layers, five groups by cause, as booked (no condition on the tables)", [r5["booked"]["along"]] * 2, r5["booked"]["across"], "E40"),
     ("one", "the same, table rows at nine exposures in ten", [r5["rows_p90"]["along"]] * 2, r5["rows_p90"]["across"], "E43"),
     ("one", "the same with the mass condition (same table, same scan direction, force calibration held to 0.01%), nine pairs in ten", [f1["moved"]["p90"]["changing"]] * 2, r5["condition_p90"]["across"], "E42, E44"),
     ("one", "the same at three standard deviations", [f2["changing"]["p997"]] * 2, None, "E44"),
     ("one", "same table, the field scanned the opposite way in the second layer (nine in ten / 3 sigma)", [f1["opposite_direction"]["p90"]["changing"], f1["opposite_direction"]["p997"]["changing"]], None, "E44"),
     ("one", "same table, force calibration drifted the wrong way between layers (nine in ten / 3 sigma)", [f1["reversed"]["p90"]["changing"], f1["reversed"]["p997"]["changing"]], r5["reversed_p90"]["across"], "E44"),
     ("one", "no condition on the tables, rows at three standard deviations", sorted([f2["without_condition"]["p997"], f2["without_condition"]["mean3"]]), None, "E44"),
     ("one", "mass condition, with the frame-temperature and mask-seating groups at twice their size", [md["groups_counted_twice"]["frame_and_mask_seating"]] * 2, None, "E44"),
     ("one", "lines over contacts, the difference between settings taken out to 0.3 nm, counted as random", list(f3["in_quadrature"]), f3["across_with_left"][1], "E38, E42"),
     ("one", "lines over contacts, the 0.3 nm counted as the offset it is (nine in ten / 3 sigma)", [f3["as_bias"][0], f3["as_bias_3sigma"][1]], None, "E44"),
     ("one", "lines over contacts, 0.5 nm of mask placement in place of the 0.3 nm (one mask / two masks)", [f3["mask_placement_0p5"], f3["two_masks_0p71"]], None, "E44"),
     ("one", "lines over contacts, the difference between settings left in", list(md["uncorrected_pair_on_one_basis"]), None, "E38, E44"),
     ("one", "the tables' gain re-identified before each lot, identical layers, three standard deviations", [tc["along"]] * 2, tc["across"], "E46"),
     ("one", "the same, the second layer scanned and stepped the opposite way", [tc["along_opposite"]] * 2, tc["across_opposite"], "E46"),
     ("one", "the same, the gain drifting 100 ppm inside the lot (the figure carried)", [tc["along_drift"]] * 2, None, "E46, G22"),
     ("one", "lines over contacts with those tables, 0.3 nm counted as random", list(TB["pair"]["random"]), None, "E46"),
     ("one", "lines over contacts with those tables, 0.3 nm counted as the offset it is", list(TB["pair"]["offset"]), None, "E46"),
     ("two", "the other wafer table, identical layers (nine in ten / 3 sigma)", [ot, ot3], None, "E44"),
     ("two", "the other wafer table, gain re-identified on each table (errors fixed to a table are in no row)", [tc["along"], tc["along_drift"]], None, "E46"),
     ("two", "the other wafer table, lines over contacts, 0.3 nm counted as random", list(f1["other_table"]["p90"]["pair"]), None, "E44"),
     ("two", "the other wafer table, lines over contacts, 0.3 nm counted as an offset", [0.3 + h(ot, s17[0]), 0.3 + h(ot, s17[1])], None, "E44, E45"),
     ("two", "two machines, identical layers, offset and rotation corrected per layer", [h(ot, two_lin[0]), h(ot, two_lin[1])], None, "E27, E35, E45"),
     ("two", "two machines, identical layers, a bow corrected as well (its cost across the scan is not budgeted)", [h(ot, two_bow[0]), h(ot, two_bow[1])], None, "E35, E45"),
     ("two", "two machines, lines over contacts, the difference between settings left in", [h(ot, pair2[0]), h(ot, pair2[1])], None, "E39, E45"),
    ]
    out = []
    for scope, label, al, ax, led in C:
        req, cmp_ = (REQUIREMENT_ONE, COMPARISON_ONE) if scope == "one" else (REQUIREMENT_TWO, COMPARISON_TWO)
        worst = max(al + ([ax] if ax is not None else []))
        out.append(dict(scope=scope, label=label, along=[round(al[0], 3), round(al[1], 3)], across=(None if ax is None else round(ax, 3)), ledger=led, requirement=req,
                        spare=[round(spare(al[1], req), 1), round(spare(al[0], req), 1)], spare_across=(None if ax is None else round(spare(ax, req), 1)),
                        comparison=[round(spare(al[1], cmp_), 1), round(spare(al[0], cmp_), 1)], verdict=verdict(spare(worst, req))))
    return out, dict(left_17_points=[round(x, 3) for x in s17], two_lin=two_lin, two_bow=two_bow, pair_two_machines=[round(x, 3) for x in pair2])
def _rng(a, fmt="%.3f"):
    return fmt % a[0] if abs(a[0] - a[1]) < 5e-4 else (fmt + "-" + fmt) % (a[0], a[1])
def _pc(a):
    return "%+.1f%%" % a[0] if abs(a[0] - a[1]) < 0.05 else "%+.1f%% to %+.1f%%" % (a[0], a[1])
def table(cs=None):
    cs = cases()[0] if cs is None else cs; out = []
    for scope, head in (("one", "**One machine, same wafer table: requirement %.1f nm** (comparison %.3f nm)" % (REQUIREMENT_ONE, COMPARISON_ONE)), ("two", "**Another wafer table or another machine: requirement %.1f nm** (comparison %.3f nm)" % (REQUIREMENT_TWO, COMPARISON_TWO))):
        out += [head, "", "| Case (expected figures; ledger rows) | Along the scan, nm | Across, nm | To spare under the requirement | Against the comparison | Reading |", "|---|---|---|---|---|---|"]
        for c in cs:
            if c["scope"] != scope: continue
            sp = _pc(c["spare"]) + ("" if c["spare_across"] is None else "; across %+.1f%%" % c["spare_across"])
            out.append("| %s (%s) | %s | %s | %s | %s | %s |" % (c["label"], c["ledger"], _rng(c["along"]), "-" if c["across"] is None else "%.3f" % c["across"], sp, _pc(c["comparison"]), c["verdict"]))
        out.append("")
    return "\n".join(out).rstrip()
def source():
    N, LY = _r("budget/ninth17.results.json"), _r("budget/layer17.results.json")
    need = N["finding4"]["watts_for_130"]; w = LY["measure"]["wph"]
    used_at_ceiling = SOURCE_USED_DESIGN * WAFER_CEILING / WAFER_DESIGN
    full = [FIFTH / 100 + 1, FIFTH / 100 + 1]; ceil_full = [1.2 * need[0], 1.2 * need[1]]
    return dict(source_W=SOURCE_W, used_at_design_W=SOURCE_USED_DESIGN, used_at_ceiling_W=round(used_at_ceiling, 1), reserve_percent=round(100 * (SOURCE_W / used_at_ceiling - 1), 1),
                wafer_design_W=WAFER_DESIGN, wafer_ceiling_W=WAFER_CEILING, watts_for_130=need, margin_watts_percent=list(N["finding4"]["reserve_margin_W"]), margin_watts_recomputed=[round(100 * (WAFER_CEILING / need[1] - 1), 1), round(100 * (WAFER_CEILING / need[0] - 1), 1)],
                wph_at_ceiling=w["20/reserve"]["wph"], wph_at_design=w["20/design"]["wph"], margin_wafers_percent=[round(100 * (w["20/reserve"]["wph"][0] / 130 - 1), 1), round(100 * (w["20/reserve"]["wph"][1] / 130 - 1), 1)],
                illuminator_floor_percent=round(66.0 * used_at_ceiling / SOURCE_W, 1), laser_kW=round(LASER_KW_AT_250 * SOURCE_W / 250.0, 1),
                for_a_full_fifth=dict(ceiling_W=[round(x, 3) for x in ceil_full], source_W=[round(SOURCE_USED_DESIGN * x / WAFER_DESIGN * 1.2) for x in ceil_full], laser_kW=[round(LASER_KW_AT_250 * SOURCE_USED_DESIGN * x / WAFER_DESIGN * 1.2 / 250.0, 1) for x in ceil_full]))
def main():
    cs, basis = cases(); S = source(); ok = True
    N, GR = _r("budget/ninth17.results.json"), _r("budget/grouping17.results.json")
    checks = [("the mass-condition case reproduces the 19.9% the ninth pass computed against 1.4 nm", [c for c in cs if "mass condition (same table" in c["label"]][0]["spare"][0], N["moderate"]["against_1p4"]["changing"], 0.06),
              ("the corrected pair reproduces its 16.8%", [c for c in cs if "counted as random" in c["label"] and c["scope"] == "one"][0]["spare"][0], N["moderate"]["against_1p4"]["pair_along"], 0.06),
              ("the comparison column reproduces the booked case's -17.2% on file", [c for c in cs if "as booked" in c["label"]][0]["comparison"][0], GR["run5"]["booked"]["along_strict"], 0.06),
              ("the margin in watts at the ceiling, recomputed from the rounded need, is the 13.6-19.3% on file (low end)", S["margin_watts_recomputed"][0], N["finding4"]["reserve_margin_W"][0], 0.15),
              ("the same (high end)", S["margin_watts_recomputed"][1], N["finding4"]["reserve_margin_W"][1], 0.15),
              ("300 W are used at the ceiling", S["used_at_ceiling_W"], 300.0, 0.05)]
    print("VALIDATION")
    for name, got, want, tol in checks:
        t = abs(got - want) <= tol; ok &= t; print("   %s: %.2f against %.2f -> %s" % (name, got, want, "PASS" if t else "FAIL"))
    print("\nEVERY OVERLAY CASE ON FILE AGAINST THE REQUIREMENT (expected figures, 3 sigma or as stated; a fifth to spare is asked)\n"); print(table(cs))
    one = [c for c in cs if c["scope"] == "one"]; two = [c for c in cs if c["scope"] == "two"]
    print("\n   one machine, same table: %d of %d cases keep a fifth; %d are outside the requirement" % (sum(c["verdict"] == "keeps a fifth" for c in one), len(one), sum(c["verdict"] == "OUTSIDE" for c in one)))
    print("   other table or machine:  %d of %d cases keep a fifth; %d are outside the requirement" % (sum(c["verdict"] == "keeps a fifth" for c in two), len(two), sum(c["verdict"] == "OUTSIDE" for c in two)))
    print("\nTHE SOURCE AT %.0f W" % SOURCE_W)
    print("   used at the design level %.0f W (%.2f W at the wafer); at the ceiling of %.2f W at the wafer %.0f W; left in reserve %.1f%%" % (S["used_at_design_W"], WAFER_DESIGN, WAFER_CEILING, S["used_at_ceiling_W"], S["reserve_percent"]))
    print("   130 wafers/hour with the per-wafer measurements needs %.3f-%.3f W at the wafer: margin at the ceiling %.1f-%.1f%% in watts (%.1f-%.1f%% in wafers: %.1f-%.1f wafers/hour) - NOT a full fifth" % (*S["watts_for_130"], *S["margin_watts_percent"], *S["margin_wafers_percent"], *S["wph_at_ceiling"]))
    print("   with the reserve the illuminator may pass %.1f%% instead of 66%% and the wafer still gets %.2f W" % (S["illuminator_floor_percent"], WAFER_CEILING))
    print("   drive laser at the published 2019 efficiency (21.5 kW for 250 W): %.1f kW on the droplets (the maker's supplier describes up to 40 kW)" % S["laser_kW"])
    f = S["for_a_full_fifth"]; print("   a full fifth of margin in watts AND a fifth in reserve: ceiling %.3f-%.3f W at the wafer, source %d-%d W, laser %.1f-%.1f kW; tables, mirrors and wafer are NOT designed for that ceiling" % (*f["ceiling_W"], *f["source_W"], *f["laser_kW"]))
    tab = table(cs)
    RES = dict(requirement=dict(one=REQUIREMENT_ONE, two=REQUIREMENT_TWO), comparison=dict(one=round(COMPARISON_ONE, 3), two=round(COMPARISON_TWO, 3)), cases=cs, basis=basis, source=S,
               counts=dict(one=dict(n=len(one), fifth=sum(c["verdict"] == "keeps a fifth" for c in one), outside=sum(c["verdict"] == "OUTSIDE" for c in one)), two=dict(n=len(two), fifth=sum(c["verdict"] == "keeps a fifth" for c in two), outside=sum(c["verdict"] == "OUTSIDE" for c in two))),
               table_sha256=hashlib.sha256(tab.encode()).hexdigest(), validation_ok=bool(ok), script_sha256=hashlib.sha256(open(__file__, "rb").read()).hexdigest())
    json.dump(RES, open(HERE + "/require17.results.json", "w"), indent=1, sort_keys=True, ensure_ascii=False); print("\nvalidation: %s" % ("ALL PASS" if ok else "FAIL")); return ok
if __name__ == "__main__": sys.exit(0 if main() else 1)
