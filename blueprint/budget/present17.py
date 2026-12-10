#!/usr/bin/env python3
"""Chapter 2, chain 7 run 6 (ledger G18): THE PRESENT DESIGN POINT IN ONE TABLE.

After the eighth referee pass the design moved in five runs (a second pole setting, seven heater zones, the mass condition, the
absolute calibration on device patterns, the isolation restated, the table rows counted over forty exposures), while the design
table, the budget tables and blueprint/budget/overlay17.py still hold the BOOKED figures of v1.3. This script reads the results the
models last wrote and puts every figure that has moved in ONE table, each beside the booked or earlier figure it replaces, so that
no row has two unlabelled values. It computes nothing new except cross-checks of arithmetic. Since chain 7 run 7 it also writes the overlay budget of v1.4 by cause
(overlay_by_cause), summed from the lines of its own table and compared with grouping17's totals. BLUEPRINT.md carries the table
between the markers PRESENT POINT BEGIN / END; blueprint/consistency.py fails if the two differ. Writes present17.results.json."""
import sys, os, json, math, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import overlay17 as OV
def _r(p): return json.load(open(HERE + "/../" + p))
def rows():
    LY, GR, TW, CN, PT, PF = _r("budget/layer17.results.json"), _r("budget/grouping17.results.json"), _r("heat/two17.results.json"), _r("imaging/contact17.results.json"), _r("budget/point17.results.json"), _r("imaging/profile17.results.json")
    tb, g2, r5, vi, me, w = LY["tables"], LY["tables"]["group_two_layers"], GR["run5"], LY["vibration"], LY["measure"], LY["measure"]["wph"]
    z7, z3, q = TW["seven_zones"], TW["three_zones"], CN["settings"]["four poles on the diagonals, radius 0.18"]; c9, bk, rp = r5["condition_p90"], r5["booked"], r5["rows_p90"]
    S1, U1 = OV.TARGET_ONE, OV.TARGET_USEFUL_ONE; cr = dict((r[0], r[1]) for r in OV.CROSS_ROWS); al = dict((r[0], r[1]) for r in OV.ROWS)
    wt = [v for k, v in al.items() if k.startswith("wafer table")][0]; mt = [v for k, v in al.items() if k.startswith("mask table")][0]
    R = [
     ("Scan speed, light at the wafer", "0.30 m/s at 1.56 W (the source's reserve spent); 0.25 m/s at 1.30 W", "0.25 m/s at 1.30 W", "E33, G13"),
     ("Pulses on a point; dose repeatability", "%d pulses; %.2f%% of the 0.5%% allowed (%.1f%% to spare)" % (PT["dose"]["reserve"]["pulses"], PT["dose"]["reserve"]["total"], PT["dose"]["reserve"]["spare_percent"]), "%d pulses; %.2f%%" % (PT["dose"]["design"]["pulses"], PT["dose"]["design"]["total"]), "E33"),
     ("Pole settings", "two: two poles for 17 nm lines (%.1f%% of the pupil), four poles on the diagonals for contacts at 54 nm pitch (%.1f%%; steepness %.2f at 70 nm of defocus)" % (100 * LY["poles"]["two_fill"], 100 * LY["poles"]["four_fill"], min(q["allowances_70nm"])), "one: two poles", "E38, E43"),
     ("Heater zones on each mirror", "seven, heat taken away 15 mm under the surface; each steady to %.1f mW; each mask's zone light known to %.2f%%" % (z7["tightest_mW"], z7["linear"]["knowledge_percent"]), "three zones, each steady to %.1f mW, zone light to %.2f%% (two spots at 50 mm before that)" % (z3["tightest_mW"], z3["quadrature"]["knowledge_percent"]), "H16, H17"),
     ("Wafer table, largest error in one exposure, along the scan / after the sideways step", "%.3f / %.3f nm in nine exposures of ten" % (tb["wafer_along"]["one"]["p90"], tb["wafer_across"]["one"]["p90"]), "%.2f / %.2f nm BOOKED (the median exposure: %.3f / %.3f)" % (wt, cr["wafer table, after the sideways step"], tb["wafer_along"]["one"]["median"], tb["wafer_across"]["one"]["median"]), "E43"),
     ("Mask table, along the scan / standing across it", "%.3f / %.3f nm in nine exposures of ten" % (tb["mask_along"]["one"]["p90"], tb["mask_across"]["one"]["p90"]), "%.2f / %.2f nm BOOKED (the median exposure: %.3f / %.3f)" % (mt, cr["mask table, standing error"], tb["mask_along"]["one"]["median"], tb["mask_across"]["one"]["median"]), "E43"),
     ("The two tables between the two layers of a pair, along / across", "%.3f / %.3f nm in nine pairs of ten, with the assumed mass held to 0.01%% between the layers" % (g2["p90"]["along"]["near"], g2["p90"]["across"]["near"]), "%.3f / %.3f nm BOOKED (the layers taken as unrelated)" % (tb["booked_two_layers"]["along"], tb["booked_two_layers"]["across"]), "E42, E43"),
     ("Changing errors between two layers on one machine, five groups by cause, along / across", "%.3f / %.3f nm with the mass condition (%.3f / %.3f at nine exposures in ten without it)" % (c9["along"], c9["across"], rp["along"], rp["across"]), "%.3f / %.3f nm BOOKED" % (bk["along"], bk["across"]), "E40, E42, G17"),
     ("The same against the strict target of %.3f nm (the recorded one), along / across" % S1, "%+.1f%% / %+.1f%%: NOT met" % (c9["along_strict"], c9["across_strict"]), "%+.1f%% / %+.1f%% BOOKED" % (bk["along_strict"], bk["across_strict"]), "E26, G17"),
     ("The same against the proposed %.1f nm (the author has not ruled)" % U1, "%+.1f%% / %+.1f%% to spare" % (c9["along_useful"], c9["across_useful"]), "%+.1f%% / %+.1f%% BOOKED" % (bk["along_useful"], bk["across_useful"]), "U5, G17"),
     ("17 nm lines over contacts, each under its own poles", "%.3f-%.3f nm along the scan, %.3f across it, with the difference measured on device patterns to 0.3 nm at 17 points and written into the mask" % (c9["pair_along"][0], c9["pair_along"][1], c9["pair_across"]), "%.3f-%.3f nm uncorrected" % tuple(GR["cases"]["pair_uncorrected"]["nm"]), "E38, E40, E42"),
     ("Isolation from the floor, for the 0.08 nm row", "first resonance of what sets a mirror's tilt %d Hz or more at a corner of 1.5 Hz (%d Hz on the harshest reading), or a corner of %.2f Hz at 500 Hz" % (vi["cases"]["design"]["carrier_for_corner_1.5_Hz"]["passive"], vi["cases"]["worst"]["carrier_for_corner_1.5_Hz"]["passive"], vi["cases"]["design"]["500 Hz"]["passive"]), "500 Hz at a corner of 1.5 Hz (which gives %.3f nm)" % r5["vibration_unrestated"]["row"], "G17"),
     ("Measurements through the optics at every wafer", "wait 30 ms, read 40 ms at each position: %.2f-%.2f s a wafer" % (me["best_s"], me["worst_s"]), "wait 16 ms, read 10 ms: %.2f-%.2f s" % tuple(me["was"]), "E43, G17"),
     ("Wafers an hour, a layer at 20 mJ/cm2, measurements included", "%.1f-%.1f at 1.30 W; %.1f-%.1f at 1.56 W" % (*w["20/design"]["wph"], *w["20/reserve"]["wph"]), "%.1f at 1.30 W with no measurement" % LY["layers"]["20"]["design"]["no_measurement"], "G17"),
     ("Wafers an hour, a contact layer at 30 / 50 mJ/cm2, at 1.56 W", "%.1f-%.1f / %.1f-%.1f" % (*w["30/reserve"]["wph"], *w["50/reserve"]["wph"]), "not stated", "G17"),
     ("Light margin", "none: %+.1f%% to %+.1f%% in watts at 20 mJ/cm2 with the whole reserve spent" % tuple(w["20/reserve"]["margin_W"]), "the reserve counted once as the margin (withdrawn at the seventh pass)", "G13, G17"),
     ("Heat taken from the wafer", "matched to the dose within %.1f%%; plates %.1f-%.1f K below the wafer" % (PT["wafer"]["reserve"]["match_for_row_percent"], PT["wafer"]["reserve"]["400_1.0_100"]["plate_K"], PT["wafer"]["reserve"]["400_0.5_100"]["plate_K"]), "within 5%; plates 11-22 K below", "E33, H9"),
    ]
    # three cross-checks of arithmetic, by a second route
    ch = GR["changing"]["five_groups_along"]; cx = GR["changing"]["five_groups_across"]
    a2 = math.sqrt(ch ** 2 - tb["booked_two_layers"]["along"] ** 2 + g2["p90"]["along"]["near"] ** 2); x2 = math.sqrt(cx ** 2 - tb["booked_two_layers"]["across"] ** 2 + g2["p90"]["across"]["near"] ** 2)
    L = 0.034 + 0.03 - math.sqrt(0.03 ** 2 - 0.013 ** 2); wph = 3600 / (96 * (L / 0.30 + 2 * math.sqrt(0.026 / 20) + 0.026) + 4 + me["worst_s"])
    checks = [("changing errors along the scan with the mass condition, from the five-group total and the two scan-group figures", a2, c9["along"], 0.002), ("the same across the scan", x2, c9["across"], 0.002),
              ("wafers an hour at 1.56 W and 20 mJ/cm2 with the longer measurement, from the field time", wph, w["20/reserve"]["wph"][0], 0.06), ("strict margin along the scan", 100 * (1 - c9["along"] / S1), c9["along_strict"], 0.06)]
    return R, checks
def table(R=None):
    R = rows()[0] if R is None else R
    out = ["| What | Present design point | Booked in the tables below, or earlier | Ledger |", "|---|---|---|---|"] + ["| %s | %s | %s | %s |" % r for r in R]
    return "\n".join(out)
def overlay_by_cause():
    """The v1.4 overlay budget: the rows as held in overlay17.py and usecase17.py, grouped by cause (grouping17.FIVE), each group's
    rows added linearly; between two layers every group counts the square root of two times, EXCEPT the scan, which is entered as
    what the two tables are simulated to leave between the two layers of a pair when the assumed mass is held to 0.01% (layer17.py).
    The totals are summed here from the lines of the table itself and compared with grouping17's run-5 figures."""
    LY, GR, PF = _r("budget/layer17.results.json"), _r("budget/grouping17.results.json"), _r("imaging/profile17.results.json"); g2 = LY["tables"]["group_two_layers"]["p90"]; S1, U1 = OV.TARGET_ONE, OV.TARGET_USEFUL_ONE
    lines = []; names = {"the scan": "The scan (the two tables)", "exposure heat": "Exposure heat", "frame temperature": "Frame temperature", "mask seating": "How the mask seats", "focus": "Focus"}
    for g in ("the scan", "exposure heat", "frame temperature", "mask seating", "focus"):
        rws = [r for r in GR["rows"] if r["group"] == g]; a1, x1 = sum(r["along"] for r in rws), sum(r["across"] for r in rws)
        if g == "the scan": a2, x2, how = g2["along"]["near"], g2["across"]["near"], "as simulated between the two layers of a pair, mass held to 0.01% (nine pairs in ten)"
        else: a2, x2, how = 2 ** 0.5 * a1, 2 ** 0.5 * x1, "rows added linearly; the two layers unrelated"
        lines.append((names[g], "; ".join("%s %.3g / %.3g" % (r["row"], r["along"], r["across"]) for r in rws), a1, x1, a2, x2, how))
    for r in GR["rows"]:
        if r["group"] is None: lines.append((r["row"].capitalize(), "one row", r["along"], r["across"], 2 ** 0.5 * r["along"], 2 ** 0.5 * r["across"], "alone; the two layers unrelated"))
    ta, tx = math.sqrt(sum(l[4] ** 2 for l in lines)), math.sqrt(sum(l[5] ** 2 for l in lines)); s17 = sorted(3 * PF[k]["sampled"]["17"] for k in ("f2", "f3"))
    pa = [math.sqrt(ta ** 2 + 0.3 ** 2 + x ** 2) for x in s17]; px = math.hypot(tx, 0.3)
    out = ["| Cause | Rows, one exposure, along / across (nm) | One exposure, along / across | Between two layers, along / across | How the two layers are counted |", "|---|---|---|---|---|"]
    out += ["| %s | %s | %.3f / %.3f | %.3f / %.3f | %s |" % l for l in lines]
    out += ["| **Changing errors, two layers on one machine (in quadrature)** | | | **%.3f / %.3f** | |" % (ta, tx),
            "| against the strict target of %.3f nm (the recorded one) | | | %+.1f%% / %+.1f%%: NOT met | negative means over the target |" % (S1, 100 * (1 - ta / S1), 100 * (1 - tx / S1)),
            "| against the proposed %.1f nm (the author has not ruled) | | | %+.1f%% / %+.1f%% to spare | the rule is a fifth |" % (U1, 100 * (1 - ta / U1), 100 * (1 - tx / U1)),
            "| **17 nm lines over contacts, corrected** (fixed difference known to 0.3 nm at 17 points) | | | **%.3f-%.3f / %.3f** | strict %+.1f%% to %+.1f%% / %+.1f%%; proposed %+.1f%% to %+.1f%% / %+.1f%% |" % (pa[0], pa[1], px, 100 * (1 - pa[1] / S1), 100 * (1 - pa[0] / S1), 100 * (1 - px / S1), 100 * (1 - pa[1] / U1), 100 * (1 - pa[0] / U1), 100 * (1 - px / U1))]
    c9 = GR["run5"]["condition_p90"]; checks = [("overlay by cause, along the scan, summed from the table's own lines", ta, c9["along"], 0.002), ("the same across the scan", tx, c9["across"], 0.002), ("the corrected pair along the scan", pa[1], c9["pair_along"][1], 0.002), ("the corrected pair across the scan", px, c9["pair_across"], 0.002)]
    return "\n".join(out), checks, dict(along=round(ta, 3), across=round(tx, 3), pair_along=[round(pa[0], 3), round(pa[1], 3)], pair_across=round(px, 3), groups=[[l[0], round(l[2], 3), round(l[3], 3), round(l[4], 3), round(l[5], 3)] for l in lines])
def main():
    R, checks = rows(); ok = True; otab, ochecks, osum = overlay_by_cause(); checks = checks + ochecks
    print("VALIDATION")
    for name, got, want, tol in checks:
        t = abs(got - want) <= tol; ok &= t; print("   %s: %.3f against %.3f on file -> %s" % (name, got, want, "PASS" if t else "FAIL"))
    print("\nTHE PRESENT DESIGN POINT (%d rows)\n" % len(R)); print(table(R))
    print("\nOVERLAY BY CAUSE\n"); print(otab)
    RES = dict(rows=[list(r) for r in R], overlay=osum, overlay_sha256=hashlib.sha256(otab.encode()).hexdigest(), validation_ok=bool(ok), table_sha256=hashlib.sha256(table(R).encode()).hexdigest(), script_sha256=hashlib.sha256(open(__file__, "rb").read()).hexdigest())
    json.dump(RES, open(HERE + "/present17.results.json", "w"), indent=1, sort_keys=True, ensure_ascii=False); print("\nvalidation: %s" % ("ALL PASS" if ok else "FAIL")); return ok
if __name__ == "__main__": sys.exit(0 if main() else 1)
