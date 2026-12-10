#!/usr/bin/env python3
"""Chapter 2, chain 7 run 2 (ledger E40): ONE GROUPING OF THE OVERLAY ROWS, BY CAUSE, AND WHAT THE PAIR OF LAYERS THEN COMES TO.

The eighth referee pass (finding 2) showed that the margin claimed for the pair of layers depended on which rows were taken to share a
cause. Here every one of the 16 rows is given its cause in a phrase, rows with one cause are added linearly, and that ONE grouping is
used for every total: identical layers; 17 nm lines over contacts with each layer under its own pole setting (imaging/contact17.py);
and that pair with the fixed difference between the settings corrected in the ways imaging/profile17.py examined.
Both pairs of targets are carried: the strict one (recorded) and the proposed useful one (the author has not ruled).
Also: what can be derived of the three allowances the eighth pass called picked. Writes grouping17.results.json."""
import sys, os, math, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import overlay17 as OV, usecase17 as UC
CAUSE = [  # row (by the start of its name), its cause, its group (None: stands alone)
 ("wafer table", "the settling of the wafer table after it accelerates into the scan", "the scan"),
 ("mask table", "the settling of the mask table in the same scan, four times faster", "the scan"),
 ("wafer heating", "the exposure light absorbed in the wafer", "exposure heat"),
 ("mirror heating", "the exposure light absorbed in the mirrors", "exposure heat"),
 ("mask heating", "the exposure light absorbed in the mask", "exposure heat"),
 ("focus error", "the focus error of the exposure", "focus"),
 ("unequal poles", "the same focus error, through the inequality of the poles", "focus"),
 ("mirror drift", "the temperature of the frame and mounts between calibrations", "frame temperature"),
 ("frame drift", "the temperature of the frame between alignments", "frame temperature"),
 ("alignment sensor to image", "the temperature of the frame between the sensor and the image", "frame temperature"),
 ("mask height", "how the mask seats on its clamp (height)", "mask seating"),
 ("mask clamping", "how the mask seats on its clamp (in-plane strain)", "mask seating"),
 ("wafer alignment", "the alignment sensor and the quality of the wafer's marks", None),
 ("wafer clamp", "how the wafer seats on its burls", None),
 ("mask alignment", "the mask alignment sensor", None),
 ("floor vibration", "the floor, through the isolation", None)]
FIVE = {}
for k, _, g in CAUSE:
    if g: FIVE.setdefault(g, []).append(k)
FIVE = {g: tuple(v) for g, v in FIVE.items()}
def spare(total, target): return 100 * (1 - total / target)
def main():
    RES = {}; ok = True; C = json.load(open(HERE + "/../imaging/contact17.results.json")); P = json.load(open(HERE + "/../imaging/profile17.results.json"))
    along = list(OV.ROWS) + UC.NEW; across = list(OV.CROSS_ROWS) + UC.NEW; S1, U1 = OV.TARGET_ONE, OV.TARGET_USEFUL_ONE
    t = all(sum(r[0].startswith(k) for k, _, _ in CAUSE) == 1 for r in along + across) and len(along) == 16; ok &= t
    print("VALIDATION\n1. every one of the %d rows along the scan and the %d across it has exactly one cause in the list -> %s" % (len(along), len(across), "PASS" if t else "FAIL"))
    t = abs(OV.grouped(along) - 1.0788) < 0.0005 and abs(OV.grouped(across) - 1.0619) < 0.0005; ok &= t
    print("2. with the claim's three groups the totals on file are reproduced: %.3f along, %.3f across -> %s" % (OV.grouped(along), OV.grouped(across), "PASS" if t else "FAIL"))
    print("\nTHE ROWS BY CAUSE (nm along the scan / across it)"); RES["rows"] = []
    for k, cause, g in CAUSE:
        a = [r[1] for r in along if r[0].startswith(k)]; b = [r[1] for r in across if r[0].startswith(k)]
        RES["rows"].append(dict(row=k, cause=cause, group=g, along=sum(a), across=round(sum(b), 3))); print("   %-26s %.3f / %.3f   %-78s %s" % (k, sum(a), sum(b), cause, g or "alone"))
    print("\nGROUP SUMS (one exposure, added linearly)"); RES["groups"] = {}
    for g, keys in FIVE.items():
        a = sum(r[1] for r in along if any(r[0].startswith(k) for k in keys)); b = sum(r[1] for r in across if any(r[0].startswith(k) for k in keys)); RES["groups"][g] = dict(along=round(a, 3), across=round(b, 3)); print("   %-18s %.3f / %.3f" % (g, a, b))
    ch = OV.grouped(along, FIVE); cx = OV.grouped(across, FIVE); ind = OV.same_machine(along); RES["changing"] = dict(independent=round(ind, 3), three_groups=round(OV.grouped(along), 3), five_groups_along=round(ch, 3), five_groups_across=round(cx, 3))
    print("\nTWO LAYERS ON ONE MACHINE, the changing part: rows independent %.3f; the claim's three groups %.3f; the five groups by cause %.3f along the scan, %.3f across it" % (ind, OV.grouped(along), ch, cx))
    fx = C["fixed"]["lin"]; RES["cases"] = {}
    def case(key, label, c, lo, hi=None):
        hi = lo if hi is None else hi; a, b = math.hypot(c, lo), math.hypot(c, hi); RES["cases"][key] = dict(fixed=[round(lo, 3), round(hi, 3)], nm=[round(a, 3), round(b, 3)], strict=[round(spare(b, S1), 1), round(spare(a, S1), 1)], useful=[round(spare(b, U1), 1), round(spare(a, U1), 1)])
        print("   %-78s fixed %.2f-%.2f -> %.3f-%.3f nm; strict %+.1f%% to %+.1f%%; proposed 1.5: %+.1f%% to %+.1f%%" % (label + ":", lo, hi, a, b, spare(b, S1), spare(a, S1), spare(b, U1), spare(a, U1)))
    print("\nTHE CASES, five groups by cause, along the scan unless said (fixed term 3 sigma, added in quadrature)")
    case("identical", "identical layers (no fixed term)", ch, 0.0)
    case("identical_across", "identical layers, across the scan", cx, 0.0)
    case("pair_uncorrected", "17 nm lines over contacts, each under its own poles, offset and rotation only", ch, fx[0], fx[1])
    mk = sorted(3 * P[k]["marks"]["left_if_corrected_from_marks"] for k in ("f2", "f3")); case("pair_from_marks", "... corrected from overlay MARKS (what marks do not see is left)", ch, mk[0], mk[1])
    s9 = sorted(3 * P[k]["sampled"]["9"] for k in ("f2", "f3")); s17 = sorted(3 * P[k]["sampled"]["17"] for k in ("f2", "f3"))
    case("pair_device_9", "... corrected from the device patterns, measured to 0.3 nm at 9 points of the arc", ch, math.hypot(0.3, s9[0]), math.hypot(0.3, s9[1]))
    case("pair_device_17", "... the same at 17 points", ch, math.hypot(0.3, s17[0]), math.hypot(0.3, s17[1]))
    case("pair_device_all", "... the same at every point (run 1's figure, now with five groups)", ch, 0.3)
    ax = sorted(3 * P[k]["across"]["contacts_minus_line_end"] for k in ("f2", "f3")); case("pair_across_uncorrected", "contacts against the ends of upper-layer lines, ACROSS the scan, uncorrected", cx, ax[0], ax[1])
    case("pair_across_device_all", "... corrected from the device patterns, measured to 0.3 nm", cx, 0.3)
    need = 0.8 * U1; RES["for_a_fifth"] = dict(total_allowed=round(need, 3), changing_allowed_with_0p3=round(math.sqrt(need ** 2 - 0.09), 3), changing_now=round(ch, 3), shortfall_percent=round(100 * (ch / math.sqrt(need ** 2 - 0.09) - 1), 1), identical_layers_spare=round(spare(ch, U1), 1))
    f5 = RES["for_a_fifth"]; print("\nFOR A FIFTH under the proposed 1.5 nm the total may be %.3f nm. The changing part alone is %.3f nm (%.1f%% to spare): NOT a fifth even for identical layers." % (need, ch, spare(ch, U1)))
    print("   with the fixed term corrected to 0.3 nm the changing part would have to be %.3f nm: %.1f%% less than it is" % (f5["changing_allowed_with_0p3"], f5["shortfall_percent"]))
    g = RES["groups"]; big = sorted(g.items(), key=lambda kv: -kv[1]["along"]); print("   the groups in order of size along the scan: " + ", ".join("%s %.2f" % (k, v["along"]) for k, v in big))
    # chain 7 run 3: offset and rotation taken from marks; and what the two tables really leave between two layers (stage/repeat17.py)
    M = json.load(open(HERE + "/../imaging/marks17.results.json")); T = json.load(open(HERE + "/../stage/repeat17.results.json")); print("\nRUN 3. IF A LAYER'S OFFSET AND ROTATION COME FROM PLAIN MARKS, not from the device patterns (imaging/marks17.py)")
    for key, label, k in (("pair_marks_nine", "17 nm lines over contacts, offset and rotation from marks at nine points of the arc", "from_marks_nine"), ("pair_marks_ends", "... from marks at the two ends of the arc only", "from_marks_ends")):
        f = sorted(3 * M[z][k] for z in ("f2", "f3")); case(key, label, ch, f[0], f[1])
    print("\nRUN 3. THE SCAN GROUP BETWEEN TWO LAYERS, simulated (stage/repeat17.py), in place of the square root of two times 0.38 = %.3f nm" % (2 ** 0.5 * 0.38)); RES["scan"] = {}; g = T["scan_group_two_layers"]
    booked2 = 2 * 0.38 ** 2; s17b = sorted(3 * P[k]["sampled"]["17"] for k in ("f2", "f3"))
    for key, label, v in (("unchanged", "the mass error of the feedforward the same in both layers", g["same_mass_error"]), ("changed_0p01", "the mass error moved by 0.01% of the mass between the layers", g["changed_by_0p01_percent"]), ("opposite", "the mass error of opposite sign in the two layers (0.03% each way)", g["opposite_mass_error"])):
        c2 = math.sqrt(ch ** 2 - booked2 + v ** 2); pa, pb = (math.sqrt(c2 ** 2 + 0.09 + x ** 2) for x in s17b)
        RES["scan"][key] = dict(scan_two_layers=v, changing=round(c2, 3), identical_strict=round(spare(c2, S1), 1), identical_useful=round(spare(c2, U1), 1), pair_nm=[round(pa, 3), round(pb, 3)], pair_strict=[round(spare(pb, S1), 1), round(spare(pa, S1), 1)], pair_useful=[round(spare(pb, U1), 1), round(spare(pa, U1), 1)])
        print("   %-66s scan group %.3f -> changing part %.3f nm (identical layers: strict %+.1f%%, proposed 1.5: %+.1f%%); the corrected pair %.3f-%.3f nm (%+.1f%% to %+.1f%%; strict %+.1f%% to %+.1f%%)" % (label + ":", v, c2, spare(c2, S1), spare(c2, U1), pa, pb, spare(pb, U1), spare(pa, U1), spare(pb, S1), spare(pa, S1)))
    # chain 7 run 4: is linear addition right inside the heat group?
    H = json.load(open(HERE + "/../heat/two17.results.json")); DOSE = 0.005; WAFER_RAW = 6.0; MASK_RAW = 0.693            # the dose budget (E15); the wafer's uncorrected in-slit movement, upper end (E5); the mask's at the reserve, upper end (H15)
    rows = {r[0].split(" ")[0] + " " + r[0].split(" ")[1].rstrip(","): r[1] for r in along if any(r[0].startswith(k) for k in FIVE["exposure heat"])}
    common = dict(wafer=DOSE * WAFER_RAW, mask=DOSE * MASK_RAW, mirrors=0.25 * H["three_zones"]["linear"]["know2_lines_corr"]); csum = sum(common.values()); own = dict(wafer=math.sqrt(0.20 ** 2 - common["wafer"] ** 2), mask=math.sqrt(0.20 ** 2 - common["mask"] ** 2), mirrors=math.sqrt(0.11 ** 2 - common["mirrors"] ** 2))
    var_split = csum ** 2 + sum(v * v for v in own.values()); var_lin = 0.51 ** 2; RES["heat_split"] = dict(common={k: round(v, 4) for k, v in common.items()}, common_sum=round(csum, 3), own={k: round(v, 3) for k, v in own.items()}, group_equivalent=round(math.sqrt(var_split), 3), booked_linear=0.51, cases={})
    print("\nRUN 4. THE HEAT GROUP. What the three rows share is the light itself, known to the dose budget (%.1f%%): %.3f nm of the wafer row, %.4f of the mask row, %.3f of the mirror row; added linearly %.3f nm. The rest of each row is its own correction's error (%.3f / %.3f / %.3f nm), added in quadrature: the group is then worth %.3f nm in one exposure, against %.2f booked." % (100 * DOSE, common["wafer"], common["mask"], common["mirrors"], csum, own["wafer"], own["mask"], own["mirrors"], math.sqrt(var_split), 0.51))
    for key, label, scan2 in (("booked_tables", "tables as booked", 2 * 0.38 ** 2), ("tables_condition", "tables with the mass condition of run 3", T["scan_group_two_layers"]["changed_by_0p01_percent"] ** 2)):
        for hk, hl, hv in (("heat_linear", "heat rows added linearly (the grouping by cause)", var_lin), ("heat_split", "heat rows split as above", var_split)):
            c2 = math.sqrt(ch ** 2 - booked2 + scan2 - 2 * var_lin + 2 * hv); pa, pb = (math.sqrt(c2 ** 2 + 0.09 + x ** 2) for x in s17b)
            RES["heat_split"]["cases"][key + "/" + hk] = dict(changing=round(c2, 3), identical_strict=round(spare(c2, S1), 1), identical_useful=round(spare(c2, U1), 1), pair_nm=[round(pa, 3), round(pb, 3)], pair_strict=[round(spare(pb, S1), 1), round(spare(pa, S1), 1)], pair_useful=[round(spare(pb, U1), 1), round(spare(pa, U1), 1)])
            print("   %-42s %-50s changing part %.3f nm (identical layers: strict %+.1f%%, proposed 1.5: %+.1f%%); corrected pair %.3f-%.3f nm (strict %+.1f%% to %+.1f%%; proposed %+.1f%% to %+.1f%%)" % (label + ",", hl + ":", c2, spare(c2, S1), spare(c2, U1), pa, pb, spare(pb, S1), spare(pa, S1), spare(pb, U1), spare(pa, U1)))
    # chain 7 run 5: the tables over forty exposures in both directions (budget/layer17.py), and the vibration row if the isolation were left as proposed in G16
    LY = json.load(open(HERE + "/layer17.results.json")); G2 = LY["tables"]["group_two_layers"]; cr5 = dict((r[0], r[1]) for r in OV.CROSS_ROWS); bookedx = 2 * (cr5["wafer table, after the sideways step"] + cr5["mask table, standing error"]) ** 2; RES["run5"] = {}
    print("\nRUN 5. THE TABLES OVER %d EXPOSURES, ALONG AND ACROSS THE SCAN (budget/layer17.py). Changing part, two layers on one machine; strict %.3f nm, proposed %.1f nm" % (LY["tables"]["seeds"], S1, U1))
    opts = (("booked", "rows of 0.19 nm, the two layers unrelated (as booked)", booked2, bookedx),
            ("rows_p90", "rows at nine exposures in ten, the two layers unrelated", 2 * sum(G2["p90"]["along"]["rows"]) ** 2, 2 * sum(G2["p90"]["across"]["rows"]) ** 2),
            ("condition_p90", "mass condition (moved 0.01%), nine pairs of exposures in ten", G2["p90"]["along"]["near"] ** 2, G2["p90"]["across"]["near"] ** 2),
            ("condition_largest", "mass condition, the largest pair of 1,560", G2["largest"]["along"]["near"] ** 2, G2["largest"]["across"]["near"] ** 2),
            ("reversed_p90", "mass error reversed between the layers, nine pairs in ten", G2["p90"]["along"]["flip"] ** 2, G2["p90"]["across"]["flip"] ** 2))
    for key, label, va, vx in opts:
        ca = math.sqrt(ch ** 2 - booked2 + va); cxx = math.sqrt(cx ** 2 - bookedx + vx); pa, pb = (math.sqrt(ca ** 2 + 0.09 + x ** 2) for x in s17b); px = math.hypot(cxx, 0.3)
        RES["run5"][key] = dict(scan_group=[round(math.sqrt(va), 3), round(math.sqrt(vx), 3)], along=round(ca, 3), across=round(cxx, 3), along_strict=round(spare(ca, S1), 1), along_useful=round(spare(ca, U1), 1), across_strict=round(spare(cxx, S1), 1), across_useful=round(spare(cxx, U1), 1),
                                pair_along=[round(pa, 3), round(pb, 3)], pair_along_strict=[round(spare(pb, S1), 1), round(spare(pa, S1), 1)], pair_along_useful=[round(spare(pb, U1), 1), round(spare(pa, U1), 1)], pair_across=round(px, 3), pair_across_strict=round(spare(px, S1), 1), pair_across_useful=round(spare(px, U1), 1))
        print("   %-62s along %.3f nm (strict %+.1f%%, proposed %+.1f%%), across %.3f nm (%+.1f%%, %+.1f%%); corrected pair along %.3f-%.3f (%+.1f%% to %+.1f%% proposed), across %.3f (%+.1f%%)"
              % (label + ":", ca, spare(ca, S1), spare(ca, U1), cxx, spare(cxx, S1), spare(cxx, U1), pa, pb, spare(pb, U1), spare(pa, U1), px, spare(px, U1)))
    t = abs(RES["run5"]["booked"]["along"] - ch) < 6e-4 and abs(RES["run5"]["booked"]["across"] - cx) < 6e-4; ok &= t; print("   CHECK: the booked line reproduces the five-group totals above -> %s" % ("PASS" if t else "FAIL"))
    vg = LY["vibration"]["gains"]["sixth mirror tilted by the bending over 0.3 m"]["row_from_0p25Hz"]; c0 = RES["run5"]["condition_p90"]["along"]; cv = math.sqrt(c0 ** 2 + 2 * (vg ** 2 - 0.08 ** 2)); cvb = math.sqrt(ch ** 2 + 2 * (vg ** 2 - 0.08 ** 2))
    RES["run5"]["vibration_unrestated"] = dict(row=vg, along_booked=round(cvb, 3), along_condition=round(cv, 3), condition_strict=round(spare(cv, S1), 1), condition_useful=round(spare(cv, U1), 1))
    print("   IF the isolation stayed as G16 proposed it (corner 1.5 Hz, carriers at 500 Hz) the vibration row would be %.3f nm, not 0.08: changing part %.3f nm booked, %.3f with the mass condition (strict %+.1f%%, proposed %+.1f%%)" % (vg, cvb, cv, spare(cv, S1), spare(cv, U1)))
    print("\nTHE THREE ALLOWANCES THE EIGHTH PASS CALLED PICKED")
    h = [L * 20e-9 * 0.010 * 1e9 for L in (0.25, 0.5)]; RES["handover_derived_nm"] = [round(h[0], 3), round(h[1], 3)]
    print("   hand-over: a sensor %.2f-%.2f m from the image on a frame of 20 ppb/K whose temperature moves 10 mK between calibrations: %.2f-%.2f nm (row 0.10). DERIVED, on the frame row's own premise; same cause as the frame rows" % (0.25, 0.5, h[0], h[1]))
    print("   floor vibration 0.08 nm: NOT derived - it is the allocation from which the isolation requirement was sized (G16), and the eighth pass's finding 12 disputes that sizing")
    print("   mask clamping 0.10 nm: NOT derived - no source on file for how repeatably a mask seats; stays picked")
    RES["validation_ok"] = bool(ok); RES["script_sha256"] = hashlib.sha256(open(__file__, "rb").read()).hexdigest(); json.dump(RES, open(HERE + "/grouping17.results.json", "w"), indent=1, sort_keys=True)
    print("\nvalidation: %s" % ("ALL PASS" if ok else "FAIL")); return ok
if __name__ == "__main__": sys.exit(0 if main() else 1)
