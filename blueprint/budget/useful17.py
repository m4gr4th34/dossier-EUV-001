#!/usr/bin/env python3
"""Chapter 2, chain 6 run 1 (ledger E32, U1-U5): every overlay case the design has, against TWO pairs of targets.
STRICT: 1.046 nm on one machine, 1.18 nm between two - the maker's newest 13 nm machine (0.8 / 0.9 nm) scaled by 17/13.
USEFUL (proposed here, the author's to adopt): 1.5 nm and 2.5 nm - what the maker specified for the machine it sold for 16 nm
lines (ledger U1, REPORTED), unscaled.
No new modelling: arithmetic on the rows of overlay17.py and the saved results of the placement models. The rule asked of a budget
is a fifth to spare. Also: the time the speed claim leaves per wafer for the machine's own scale measurement, at 130 and at 125
wafers an hour.  Run: python3 useful17.py. Writes useful17.results.json."""
import sys, os, math, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, HERE + '/../light')
import overlay17 as OV, budget as LB
DR = json.load(open(HERE + '/../imaging/direct17.results.json')); CR = json.load(open(HERE + '/../imaging/cross17.results.json'))
S1, S2, U1, U2 = OV.TARGET_ONE, OV.TARGET_TWO, OV.TARGET_USEFUL_ONE, OV.TARGET_USEFUL_TWO
sp = lambda x, t: 100 * (1 - x / t)
RES = {"targets": dict(strict_one=round(S1, 3), strict_two=round(S2, 3), useful_one=U1, useful_two=U2), "cases": {}}
def case(name, lo, hi, strict, useful, note=""):
    a, b = (sp(hi, strict), sp(lo, strict)), (sp(hi, useful), sp(lo, useful))
    verdict = lambda m: "keeps a fifth" if m[0] >= 20 else ("OVER the target" if m[1] < 0 else ("straddles the target" if m[0] < 0 else ("straddles a fifth to spare" if m[1] >= 20 else "inside, short of a fifth")))
    rng = ("%.2f" % lo) if abs(hi - lo) < 0.005 else "%.2f-%.2f" % (lo, hi)
    fm = lambda m: ("%.0f%%" % m[0]) if abs(m[1] - m[0]) < 0.5 else (("%.1f to %.1f%%" if 0 <= m[0] < 20 <= m[1] else "%.0f to %.0f%%") % (m[0], m[1]))
    print("   %-66s %-10s nm | strict %.2f: %-14s %-26s | useful %.1f: %-13s %s%s" % (name, rng, strict, fm(a), verdict(a), useful, fm(b), verdict(b), ("  [" + note + "]") if note else ""))
    RES["cases"][name] = dict(nm=[round(lo, 3), round(hi, 3)], strict_spare=[round(a[0], 1), round(a[1], 1)], useful_spare=[round(b[0], 1), round(b[1], 1)], strict=verdict(a), useful=verdict(b))
one = OV.same_machine(); g = OV.grouped(OV.ROWS); un = OV.UNLIKE["17 nm lines over a coarse feature"]
G2 = dict(OV.GROUPS); G2["tables (both driven by the same scan)"] = ("wafer table", "mask table"); gt = OV.grouped(OV.ROWS, G2)
print("ONE MACHINE, ALONG THE SCAN (two layers; per cent to spare; the rule is 20)")
case("17 nm lines over 17 nm lines, rows independent", one, one, S1, U1)
case("17 nm lines over a coarse feature, rows independent", math.hypot(one, un[0]), math.hypot(one, un[1]), S1, U1)
case("like lines, rows that share a cause added linearly", g, g, S1, U1)
case("THE REAL CASE: fine over coarse WITH shared causes", math.hypot(g, un[0]), math.hypot(g, un[1]), S1, U1)
case("the real case, unlike-pattern figure a tenth higher", math.hypot(g, 1.1 * un[0]), math.hypot(g, 1.1 * un[1]), S1, U1, "the 36-shape model reads about a tenth low")
case("the real case, the two tables grouped as well", math.hypot(gt, un[0]), math.hypot(gt, un[1]), S1, U1, "the design argues the tables independent")
room = lambda t, base: math.sqrt(max((0.8 * t) ** 2 - base ** 2, 0.0) / 2)
r_u = [room(U1, math.hypot(g, f)) for f in (un[1], un[0])]
print("   room in the real case for one more independent row per exposure before the fifth is lost: none under the strict target; under the useful one %.2f to %.2f nm" % tuple(r_u))
RES["room_real_case_useful"] = [round(x, 3) for x in r_u]
print("ONE MACHINE, ACROSS THE SCAN")
c1 = OV.same_machine(OV.CROSS_ROWS); cg = OV.grouped(OV.CROSS_ROWS); MK = json.load(open(HERE + '/../heat/mask17.results.json'))
lot_rows = [(r[0], (math.hypot(MK["rows"]["low"]["s690"], OV.SCALE_SENSOR) if "scale between" in r[0] else r[1])) + tuple(r[2:]) for r in OV.CROSS_ROWS]
cl, clg = OV.same_machine(lot_rows), OV.grouped(lot_rows)
case("scale measured at every wafer, rows independent", c1, c1, S1, U1)
case("scale measured at every wafer, shared causes added linearly", cg, cg, S1, U1)
case("scale measured once a lot, rows independent", cl, cl, S1, U1)
case("scale measured once a lot, shared causes added linearly", clg, clg, S1, U1)
print("   NOT COMPUTED: unlike patterns across the scan (the unlike-pattern model was run along the scan only).")
print("TWO MACHINES")
pub = [3 * DR[k][1] for k in ("seed21", "seed22", "seed23", "b2_f1.25", "b3_f1.25")]      # the spectra consistency.py calls published
allb = [3 * v[1] for k, v in DR.items() if isinstance(v, list)]
two = lambda fixed, changing: math.sqrt(changing ** 2 + 2 * fixed ** 2)
case("along the scan, like lines, published polishing spectra", two(min(pub), one), two(max(pub), one), S2, U2)
case("along the scan, like lines, every spectrum tried", two(min(allb), one), two(max(allb), one), S2, U2)
case("along the scan, like lines, shared causes added linearly", two(min(pub), g), two(max(pub), g), S2, U2)
xf = (1.1, 1.3)
case("across the scan, fixed part 1.1-1.3 nm plus changing errors", math.hypot(xf[0], c1), math.hypot(xf[1], c1), S2, U2)
case("across the scan, the same with shared causes added linearly", math.hypot(xf[0], cg), math.hypot(xf[1], cg), S2, U2)
print("   NOT COMPUTED: two machines with unlike patterns.")
print("SPEED AND THE MACHINE'S OWN MEASUREMENT")
w0, v0 = LB.wph(1.30, 200.0); T = 3600.0 / w0
for req in (130.0, 125.0):
    print("   requirement %.0f wafers/hour allows %.3f s a wafer; the design takes %.3f s; %.3f s to spare for measuring the image scale at each wafer" % (req, 3600 / req, T, 3600 / req - T))
RES["speed"] = dict(design_wph=round(w0, 2), seconds_per_wafer=round(T, 3), spare_at_130=round(3600 / 130.0 - T, 3), spare_at_125=round(3600 / 125.0 - T, 3))
RES["script_sha256"] = hashlib.sha256(open(__file__, 'rb').read()).hexdigest(); json.dump(RES, open(HERE + '/useful17.results.json', 'w'), indent=1, sort_keys=True)
