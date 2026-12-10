#!/usr/bin/env python3
"""Chapter 2, chain 6 run 4 (ledger E34, E35): THE OVERLAY BUDGET FOR THE LAYER PAIR A DEVICE USES.

17 nm lines printed over an unlike lower layer, on one machine and on two, along and across the scan, with:
  - the rows of overlay17.py (ROWS, CROSS_ROWS), shared causes added linearly in its groups, and the two tables grouped as well;
  - three rows the budget lacked (seventh referee pass, finding 3): floor vibration, mask clamping, the hand-over from the alignment
    sensor to the image - PROPOSED allowances, not computed;
  - the fixed term between unlike patterns from the direct model (imaging/pair17.py), in three states: after an offset and a rotation
    per layer; after a bow as well; and with the remaining profile along the arc measured once and written into the mask;
against the strict targets (1.046 / 1.177 nm) and the proposed useful ones (1.5 / 2.5 nm; the author's to rule on).
Writes usecase17.results.json."""
import sys, os, math, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import overlay17 as OV
NEW = [("floor vibration reaching the mirrors and frame", 0.08, "ALLOWANCE", "a floor at the level called VC-D; isolation not designed", "G10"),
       ("mask clamping, load to load, at wafer scale", 0.10, "ALLOWANCE", "0.4 nm at the mask after mask alignment has removed offset, rotation and scale", "E35"),
       ("alignment sensor to image (hand-over)", 0.10, "ALLOWANCE", "the distance between where the wafer's marks are read and where the image lands, held between calibrations", "E35")]
MEAS = (0.05, 0.10)                                      # nm: how well a printed pattern's position must be measured on a test wafer (a metrology wall: nothing on file shows it)
TABLES = {"tables (both driven by the same scan)": ("wafer table", "mask table")}
PAIRS = ("contacts at 54 nm pitch", "coarse feature")     # 34 nm lines are left out: with only their first pair of beams they sit exactly where 17 nm lines do, by algebra (the image model with all beams gave 0.06-0.07 nm)
def spare(total, target): return 100 * (1 - total / target)
def main():
    P = json.load(open(HERE + "/../imaging/pair17.results.json")); RES = {}; ok = True
    print("VALIDATION")
    base = OV.same_machine(); g0 = OV.grouped(OV.ROWS); t1 = abs(base - 0.83) < 0.006 and abs(g0 - 1.054) < 0.001; ok &= t1
    print("1. the rows on file reproduce the figures on file: %.3f nm independent, %.3f nm with shared causes added -> %s" % (base, g0, "PASS" if t1 else "FAIL"))
    cg0 = OV.grouped(OV.CROSS_ROWS); t2 = abs(cg0 - 1.037) < 0.001; ok &= t2
    print("2. across the scan with shared causes: %.3f nm (1.037 on file) -> %s" % (cg0, "PASS" if t2 else "FAIL"))
    G2 = dict(OV.GROUPS); G2.update(TABLES)
    for tag, rows in (("along", OV.ROWS), ("across", OV.CROSS_ROWS)):
        full = list(rows) + NEW; r = dict(rows_on_file=round(OV.same_machine(rows), 3), with_new_rows=round(OV.same_machine(full), 3), grouped=round(OV.grouped(rows), 3), grouped_with_new_rows=round(OV.grouped(full), 3), grouped_tables_too=round(OV.grouped(full, G2), 3))
        r["_exact"] = (OV.grouped(full), OV.grouped(full, G2)); RES["changing_" + tag] = r
        print("\nCHANGING ERRORS, two layers on one machine, %s the scan: rows on file %.3f nm independent, %.3f with the three new rows; shared causes added: %.3f -> %.3f with the new rows; with the two tables added together as well %.3f"
              % (tag, r["rows_on_file"], r["with_new_rows"], r["grouped"], r["grouped_with_new_rows"], r["grouped_tables_too"]))
    ch, cht = RES["changing_along"]["_exact"]; cx, cxt = RES["changing_across"]["_exact"]
    print("\nFIXED TERM between unlike patterns, along the scan, from the direct model (3 sigma; low-high over the two polishing spectra):"); RES["fixed"] = {}
    for nm_ in PAIRS:
        u = [P[k]["under_17nm_lines"][nm_] for k in ("f2", "f3")]; rng = lambda key: (3 * min(x[key] for x in u), 3 * max(x[key] for x in u))
        two = [P[k]["two_machines"][nm_] for k in ("f2", "f3")]; f = dict(lin=rng("lin"), bow=rng("bow"), o4=rng("o4"), o6=rng("o6"), two_lin=(min(x["lin3"] for x in two), max(x["lin3"] for x in two)), two_bow=(min(x["bow3"] for x in two), max(x["bow3"] for x in two)))
        RES["fixed"][nm_] = {k: [round(v[0], 3), round(v[1], 3)] for k, v in f.items()}; f["_"] = f
        print("   17 nm lines over %-34s one machine: %.2f-%.2f after an offset and a rotation per layer, %.2f-%.2f with a bow, %.2f-%.2f / %.2f-%.2f if a curve of order 4 / 6 is also taken out; two machines %.2f-%.2f (%.2f-%.2f with a bow each)"
              % (nm_ + ":", *f["lin"], *f["bow"], *f["o4"], *f["o6"], *f["two_lin"], *f["two_bow"]))
    like2 = [P[k]["two_machines"]["17 nm lines"] for k in ("f2", "f3")]; RES["fixed"]["17 nm lines"] = dict(two_lin=[round(min(x["lin3"] for x in like2), 3), round(max(x["lin3"] for x in like2), 3)], two_bow=[round(min(x["bow3"] for x in like2), 3), round(max(x["bow3"] for x in like2), 3)])
    print("\nTOTALS (nm; to spare against the strict target / against the proposed useful one). Changing part: shared causes added, new rows in."); RES["totals"] = {}
    def show(label, key, lo_, hi_, strict, useful):
        a, b = math.hypot(lo_[0], lo_[1]), math.hypot(hi_[0], hi_[1]); r = dict(nm=[round(a, 3), round(b, 3)], strict=[round(spare(b, strict), 1), round(spare(a, strict), 1)], useful=[round(spare(b, useful), 1), round(spare(a, useful), 1)]); RES["totals"][key] = r
        print("   %-92s %.2f-%.2f   %+.0f%% to %+.0f%%   /   %+.0f%% to %+.0f%%" % (label, a, b, r["strict"][0], r["strict"][1], r["useful"][0], r["useful"][1]))
    S1, U1, S2, U2 = OV.TARGET_ONE, OV.TARGET_USEFUL_ONE, OV.TARGET_TWO, OV.TARGET_USEFUL_TWO
    show("ONE machine, 17 over 17 nm lines (no fixed term)", "one_like", (ch, 0.0), (ch, 0.0), S1, U1)
    for nm_ in PAIRS[:2]:
        f = RES["fixed"][nm_]; tag = "contacts" if nm_.startswith("contacts") else "coarse"
        show("ONE machine, 17 nm lines over %s: offset and rotation per layer" % nm_, "one_%s_lin" % tag, (ch, f["lin"][0]), (ch, f["lin"][1]), S1, U1)
        show("   ... with a bow per layer as well", "one_%s_bow" % tag, (ch, f["bow"][0]), (ch, f["bow"][1]), S1, U1)
        show("   ... with the profile written into the mask (left: measurement, 0.05-0.10)", "one_%s_mask" % tag, (ch, MEAS[0]), (ch, MEAS[1]), S1, U1)
        show("   ... the same with the two tables' errors added together", "one_%s_mask_tables" % tag, (cht, MEAS[0]), (cht, MEAS[1]), S1, U1)
    show("ONE machine, ACROSS the scan (same pupil points for both patterns: no fixed term in this model)", "one_across", (cx, 0.0), (cx, 0.0), S1, U1)
    f17 = RES["fixed"]["17 nm lines"]; show("TWO machines, 17 over 17 nm lines, a bow each", "two_like", (ch, f17["two_bow"][0]), (ch, f17["two_bow"][1]), S2, U2)
    for nm_ in PAIRS[:2]:
        f = RES["fixed"][nm_]; tag = "contacts" if nm_.startswith("contacts") else "coarse"
        show("TWO machines, 17 nm lines over %s, a bow each" % nm_, "two_%s_bow" % tag, (ch, f["two_bow"][0]), (ch, f["two_bow"][1]), S2, U2)
    show("TWO machines, every mask written for its machine (left: two measurements)", "two_mask", (ch, math.sqrt(2) * MEAS[0]), (ch, math.sqrt(2) * MEAS[1]), S2, U2)
    MK = json.load(open(HERE + "/../heat/mask17.results.json")); RES["heat_row"] = {}
    for load in ("low", "high"):
        tot = {q: math.sqrt(sum((MK["per_watt"]["M%d_%s" % (i, load)]["peak"][q] * MK["steadiness"]["M%d_%s" % (i, load)]["steady_W"]) ** 2 for i in range(1, 7))) for q in ("lines", "coarse_scan")}; RES["heat_row"][load] = {q: round(v, 3) for q, v in tot.items()}
    print("\nMIRROR HEAT along the scan, every mirror stepping by its steadiness figure (heat/mask17.py, the earlier heaters): 17 nm lines %.2f-%.2f nm, a coarse feature %.2f-%.2f nm, against a row of 0.11 (not recomputed for the three-zone heaters)"
          % (RES["heat_row"]["low"]["lines"], RES["heat_row"]["high"]["lines"], RES["heat_row"]["low"]["coarse_scan"], RES["heat_row"]["high"]["coarse_scan"]))
    for k in ("changing_along", "changing_across"): RES[k].pop("_exact")
    RES["new_rows"] = [[n_, v_] for n_, v_, _, _, _ in NEW]; RES["measurement_nm"] = list(MEAS); RES["targets"] = dict(strict_one=round(S1, 3), strict_two=round(S2, 3), useful_one=U1, useful_two=U2)
    RES["validation_ok"] = bool(ok); print("\nvalidation: %s" % ("ALL PASS" if ok else "FAIL"))
    RES["script_sha256"] = hashlib.sha256(open(__file__, "rb").read()).hexdigest(); RES["pair17_sha256"] = P["script_sha256"]; RES["overlay17_sha256"] = hashlib.sha256(open(HERE + "/overlay17.py", "rb").read()).hexdigest()
    json.dump(RES, open(HERE + "/usecase17.results.json", "w"), indent=1, sort_keys=True); return ok
if __name__ == "__main__": sys.exit(0 if main() else 1)
