#!/usr/bin/env python3
"""Chapter 2, chain 8 run 3 (ledger E47, G23, U10): THE PAIR OF LAYERS A CHIP USES - WHICH REQUIREMENT, AND WHAT THE DESIGN CAN DO.

The ninth referee's third finding: the pair (17 nm lines under two poles over contacts at 54 nm pitch under four) was scored at
1.165 nm only by counting a 0.3 nm calibration as random and by a measurement no source on file supported. Counted as an offset
it is outside the 1.4 nm machine requirement. This script does three things and changes no booked row.

1. DESIGN OPTIONS, tested with the image model of imaging/contact17.py (thin mask):
   (i)  ONE illumination setting for both layers. Geometry allows exactly one family: four poles at (+-0.794, +-c) with c between
        0.39 and 0.61, so small (radius 0.06 at c = 0.5) that they fill 1.4% of the pupil. Both layers image; the light does not fit.
   (ii) contacts laid out to image under the lines' two poles: needs a pitch across the pole axis of 89 nm or more. A layout
        restriction, not computed further.
   (iii) a correction through the mirrors: only the smooth part (offset, rotation, a bow) can be reached.
   (iv) a correction written into the mask from a measurement on device patterns, now with read figures for the measurement
        (scanning electron microscope on the device, accuracy below 0.4 nm) and for mask pattern placement (below 1 nm at the mask).
2. WHICH REQUIREMENT. The 1.4 nm figure is the maker's machine figure and is like-on-like: both layers printed alike. For two
   UNLIKE layers the need a chip states is the on-product one: about 3.5 nm on the finished wafer at this generation, of which the
   exposure machine may use 2.5 nm (ledger U8, REPORTED). U10 records the drafter's ruling, made under the author's delegation:
   the pair is scored against that 2.5 nm with a fifth to spare, with the difference between the two settings, mask placement
   and the device measurement all charged to it; the machine, like-on-like, stays at 1.4 nm. Both scorings are printed.
3. THE PAIR, every case, on the tables of tables17.py (changing errors with the gain re-identified and 100 ppm of drift).

Checks: the image model reproduces contact17.results.json for the contacts' own setting; the uncorrected pair on the ninth-pass
basis reproduces ninth17.results.json; the geometric limits of the common setting are confirmed by the images.
Writes product17.results.json. BLUEPRINT.md carries the case table between PRODUCT CASES BEGIN / END."""
import sys, os, math, json, hashlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, HERE + "/../imaging")
import contact17 as CT
MACHINE_ONE = 1.4                       # ledger U9: one machine, same wafer table, like-on-like
PRODUCT, SCANNER_SHARE = 3.5, 2.5       # ledger U8 (REPORTED): on-product need at this generation, and the machine's part of it
FIFTH = 20.0
MASK_PLACEMENT_AT_MASK = 1.0            # nm, 'below 1 nm at mask level' (U11, REPORTED, a vendor's page)
SEM_ACCURACY = (0.3, 0.4)               # nm: 0.3 the best total uncertainty read earlier (G14); 'below 0.4 nm' for a high-voltage SEM on device (U11)
NA, LAM, LINE_PITCH, LINE_CD, CONTACT_PITCH, CONTACT_CD = 0.25, 13.5, 34.0, 17.0, 54.0, 27.0
CX = LAM / (LINE_PITCH * NA) / 2        # where the fine lines' poles must sit: 0.794 of the pupil radius
def _r(p): return json.load(open(HERE + "/../" + p))
def spare(v, t): return 100.0 * (t - v) / t
def _pat(p, cd): CT.PITCH, CT.CD = p, cd; CT.D = LAM / (p * NA)
def source(cx, cy, R):
    xs, ys = [], []
    for s1 in (1, -1):
        for s2 in ((1, -1) if cy else (1,)):
            x, y = CT.disc(s1 * cx, s2 * cy, R, step=R / 4); xs.append(x); ys.append(y)
    return np.concatenate(xs), np.concatenate(ys)
def lines(x, y, allow=False):
    _pat(LINE_PITCH, LINE_CD); v = CT.nils(CT.harmonics(x, y, dz=70.0 if allow else 0.0, oned=True), 3.0 if allow else 0.0, 0.05 if allow else 0.0)[0]; _pat(CONTACT_PITCH, CONTACT_CD); return float(v)
def contacts(x, y, allow=False):
    _pat(CONTACT_PITCH, CONTACT_CD); return [float(v) for v in CT.nils(CT.harmonics(x, y, dz=70.0 if allow else 0.0), 3.0 if allow else 0.0, 0.05 if allow else 0.0)]
def fill(n, R): return 100.0 * n * R * R
def cases(c_al=None, c_ax=None):
    """c_al, c_ax: the changing errors between two unlike layers along and across the scan; by default those of tables17.py (run 3's basis). budget15.py passes its own."""
    TB, CN, PF, N = _r("budget/tables17.results.json"), _r("imaging/contact17.results.json"), _r("imaging/profile17.results.json"), _r("budget/ninth17.results.json")
    c_al = TB["changing"]["along_drift"] if c_al is None else c_al; c_ax = TB["changing"]["across"] if c_ax is None else c_ax; h = math.hypot
    lin, bow = CN["fixed"]["lin"], CN["fixed"]["bow"]; s17 = sorted(3 * PF[k]["sampled"]["17"] for k in ("f2", "f3"))
    xfix = sorted(3 * PF[k]["across"]["contacts_minus_line_end"] for k in ("f2", "f3"))
    mask2 = math.sqrt(2) * MASK_PLACEMENT_AT_MASK / 4.0          # two masks, each placed to 1 nm at the mask, at wafer scale
    q = lambda *a: math.sqrt(sum(x * x for x in a))
    C = [("identical layers, the machine alone (like-on-like)", [c_al, c_al], c_ax, "machine", "E46"),
         ("lines over contacts, nothing corrected, mask placement not counted (scored as a machine figure)", [h(c_al, lin[0]), h(c_al, lin[1])], None, "machine", "E38, E46"),
         ("lines over contacts, the difference corrected in the mask, device measurement counted as an offset (scored as a machine figure)", [SEM_ACCURACY[0] + h(c_al, s17[0]), SEM_ACCURACY[1] + h(c_al, s17[1])], None, "machine", "E46, E47"),
         ("lines over contacts, nothing corrected", [q(c_al, lin[0], mask2), q(c_al, lin[1], mask2)], [q(c_ax, xfix[0], mask2), q(c_ax, xfix[1], mask2)], "product", "E38, E39, E47"),
         ("lines over contacts, offset, rotation and a bow corrected per layer through the mirrors", [q(c_al, bow[0], mask2), q(c_al, bow[1], mask2)], None, "product", "E38, E47"),
         ("lines over contacts, the difference measured on device patterns and written into the mask", [SEM_ACCURACY[0] + q(c_al, s17[0], mask2), SEM_ACCURACY[1] + q(c_al, s17[1], mask2)], None, "product", "E40, E47")]
    out = []
    for label, al, ax, kind, led in C:
        t = MACHINE_ONE if kind == "machine" else SCANNER_SHARE; worst = max(al + (ax if isinstance(ax, list) else ([ax] if ax is not None else [])))
        out.append(dict(kind=kind, label=label, along=[round(al[0], 3), round(al[1], 3)], across=(None if ax is None else ([round(x, 3) for x in ax] if isinstance(ax, list) else round(ax, 3))), ledger=led, against=t,
                        spare=[round(spare(al[1], t), 1), round(spare(al[0], t), 1)], spare_across=(None if ax is None else round(spare(max(ax) if isinstance(ax, list) else ax, t), 1)),
                        left_for_the_rest=(None if kind == "machine" else round(math.sqrt(PRODUCT ** 2 - worst ** 2), 2)), verdict=("keeps a fifth" if spare(worst, t) >= FIFTH else ("inside, less than a fifth" if spare(worst, t) >= 0 else "OUTSIDE"))))
    basis = dict(changing_along=c_al, changing_across=c_ax, fixed_lin=lin, fixed_bow=bow, fixed_across=[round(x, 3) for x in xfix], left_17_points=[round(x, 3) for x in s17], two_masks_at_wafer=round(mask2, 3), sem_accuracy=list(SEM_ACCURACY))
    ninth = [h(N["finding2"]["changing"]["p90"], lin[0]), h(N["finding2"]["changing"]["p90"], lin[1])]
    return out, basis, ninth, N["moderate"]["uncorrected_pair_on_one_basis"]
def _rng(a): return "%.3f" % a[0] if abs(a[0] - a[1]) < 5e-4 else "%.3f-%.3f" % (a[0], a[1])
def _pc(a): return "%+.1f%%" % a[0] if abs(a[0] - a[1]) < 0.05 else "%+.1f%% to %+.1f%%" % (a[0], a[1])
def table(cs=None):
    cs = cases()[0] if cs is None else cs; out = []
    for kind, head in (("machine", "**Scored as a machine figure: %.1f nm, one machine and one wafer table, like-on-like** (U9)" % MACHINE_ONE), ("product", "**Scored as the pair on the finished wafer: the machine's %.1f nm of the %.1f nm a chip of this generation needs** (U8, U10)" % (SCANNER_SHARE, PRODUCT))):
        out += [head, "", "| Case (expected figures; ledger rows) | Along the scan, nm | Across, nm | To spare | Left of %.1f nm for process and the rest | Reading |" % PRODUCT, "|---|---|---|---|---|---|"]
        for c in cs:
            if c["kind"] != kind: continue
            ax = "-" if c["across"] is None else (_rng(c["across"]) if isinstance(c["across"], list) else "%.3f" % c["across"])
            sp = _pc(c["spare"]) + ("" if c["spare_across"] is None else "; across %+.1f%%" % c["spare_across"])
            out.append("| %s (%s) | %s | %s | %s | %s | %s |" % (c["label"], c["ledger"], _rng(c["along"]), ax, sp, "-" if c["left_for_the_rest"] is None else "%.2f nm" % c["left_for_the_rest"], c["verdict"]))
        out.append("")
    return "\n".join(out).rstrip()
def options():
    CN = _r("imaging/contact17.results.json"); LY = _r("budget/layer17.results.json"); O = {}
    S = dict(lines=source(CX, 0.0, 0.18), contacts=CT.quad(), common=source(CX, 0.5, 0.06), common_low=source(CX, 0.3, 0.06))
    for k, (x, y) in S.items():
        O[k] = dict(inside_pupil=bool(np.all(np.hypot(x, y) <= 1.0 + 1e-9)), lines=[round(lines(x, y), 2), round(lines(x, y, True), 2)], contacts=[[round(v, 2) for v in contacts(x, y)], [round(v, 2) for v in contacts(x, y, True)]])
    O["fill_percent"] = dict(lines_two_poles=round(100 * LY["poles"]["two_fill"], 1), contacts_four_poles=round(100 * LY["poles"]["four_fill"], 1), common=round(fill(4, 0.06), 2))
    O["common_c_range"] = [round(1 - math.sqrt(1 - CX * CX), 3), round(math.sqrt(1 - CX * CX), 3)]; O["common_radius_at_half"] = round(1 - math.hypot(CX, 0.5), 3)
    O["light_fraction_common"] = round(min(1.0, 4.0 * fill(4, 0.06) / (100 * LY["poles"]["four_fill"])), 2)       # E43: the source's light fits the poles about four times over at the contacts' fill, for a 0.2 mm plasma
    O["contact_pitch_across_for_two_poles"] = round(LAM / (NA * math.sqrt(1 - CX * CX)), 1)
    O["contact17_four_poles"] = [CN["settings"]["four poles on the diagonals, radius 0.18"]["in_focus"], CN["settings"]["four poles on the diagonals, radius 0.18"]["allowances_70nm"]]
    return O
def main():
    ok = True; O = options(); cs, basis, ninth, ninth_file = cases(); PF = _r("imaging/profile17.results.json")
    print("VALIDATION")
    t = max(abs(a - b) for a, b in zip(O["contacts"]["contacts"][0] + O["contacts"]["contacts"][1], O["contact17_four_poles"][0] + O["contact17_four_poles"][1])) < 0.015; ok &= t
    print("   the contacts under their own four poles: %.2f / %.2f in focus, %.2f / %.2f with the allowances; contact17.results.json: %.2f / %.2f, %.2f / %.2f -> %s" % (*O["contacts"]["contacts"][0], *O["contacts"]["contacts"][1], *O["contact17_four_poles"][0], *O["contact17_four_poles"][1], "PASS" if t else "FAIL"))
    t = max(abs(a - b) for a, b in zip(ninth, ninth_file)) < 0.002; ok &= t
    print("   the uncorrected pair on the ninth-pass basis: %.3f-%.3f nm; ninth17.results.json: %.3f-%.3f -> %s" % (*ninth, *ninth_file, "PASS" if t else "FAIL"))
    t = O["lines"]["contacts"][0][1] < 2.0 and O["contacts"]["lines"][0] < 0.5 and min(O["common"]["contacts"][1]) >= 2.0 and O["common"]["lines"][1] >= 2.0 and min(O["common_low"]["contacts"][0]) < 2.0 and O["common"]["inside_pupil"]; ok &= t
    print("   geometry confirmed by the images: under the lines' poles the contacts fail across the pole axis (%.2f), under the contacts' poles the lines do not image (%.2f), at c = 0.5 both pass, at c = 0.3 the contacts fail (%.2f) -> %s" % (O["lines"]["contacts"][0][1], O["contacts"]["lines"][0], min(O["common_low"]["contacts"][0]), "PASS" if t else "FAIL"))
    print("\n1. ONE SETTING FOR BOTH LAYERS (steepness; bar 2.0; thin mask; allowances = 5% flare, 3 nm blur, 70 nm of defocus)")
    for k, name in (("lines", "the lines' two poles, radius 0.18"), ("contacts", "the contacts' four poles on the diagonals, radius 0.18"), ("common", "common: four poles at (+-%.3f, +-0.5), radius 0.06" % CX)):
        o = O[k]; print("   %-58s lines %.2f in focus, %.2f with allowances; contacts %.2f / %.2f in focus, %.2f / %.2f with allowances" % (name + ":", *o["lines"], *o["contacts"][0], *o["contacts"][1]))
    print("   the common setting exists only for poles at (+-%.3f, +-c) with c between %.3f and %.3f; at c = 0.5 the poles' radius is at most %.3f: they fill %.2f%% of the pupil (the lines' poles %.1f%%, the contacts' %.1f%%)" % (CX, *O["common_c_range"], O["common_radius_at_half"], O["fill_percent"]["common"], O["fill_percent"]["lines_two_poles"], O["fill_percent"]["contacts_four_poles"]))
    print("   light: for the 0.2 mm plasma assumed in E43 about %.0f%% of the source's light fits such poles -> REJECTED for a machine that must make 130 wafers/hour; an option for a slow machine. Its fixed term on the mirror maps was not computed." % (100 * O["light_fraction_common"]))
    print("2. CONTACTS LAID OUT FOR THE LINES' POLES: a pitch across the pole axis of %.1f nm or more (and one beam on the axis along it): a layout restriction; not computed further" % O["contact_pitch_across_for_two_poles"])
    o = PF["f2"]["orders"], PF["f3"]["orders"]
    print("3. THROUGH THE MIRRORS: what a curve of order 1 / 2 / 3 / 8 along the strip leaves of the difference (3 sigma): %.2f-%.2f / %.2f-%.2f / %.2f-%.2f / %.2f-%.2f nm; the mirrors reach order 2 (a bow)" % tuple(v for k in ("1", "2", "3", "8") for v in sorted((3 * o[0][k], 3 * o[1][k]))))
    print("\n4. THE PAIR, EVERY CASE (changing errors %.3f nm along, %.3f across; difference between the settings %.3f-%.3f nm along, %.3f-%.3f across; two masks %.3f nm at the wafer; device measurement %.1f-%.1f nm as an offset)\n" % (basis["changing_along"], basis["changing_across"], *basis["fixed_lin"], *basis["fixed_across"], basis["two_masks_at_wafer"], *SEM_ACCURACY))
    print(table(cs))
    m = [c for c in cs if c["kind"] == "machine"]; p = [c for c in cs if c["kind"] == "product"]
    print("\n   as a machine figure: %d of %d keep a fifth, %d outside; as the pair on the finished wafer: %d of %d keep a fifth" % (sum(c["verdict"] == "keeps a fifth" for c in m), len(m), sum(c["verdict"] == "OUTSIDE" for c in m), sum(c["verdict"] == "keeps a fifth" for c in p), len(p)))
    tab = table(cs)
    RES = dict(options=O, cases=cs, basis=basis, requirement=dict(machine_one=MACHINE_ONE, product=PRODUCT, scanner_share=SCANNER_SHARE),
               counts=dict(machine=dict(n=len(m), fifth=sum(c["verdict"] == "keeps a fifth" for c in m), outside=sum(c["verdict"] == "OUTSIDE" for c in m)), product=dict(n=len(p), fifth=sum(c["verdict"] == "keeps a fifth" for c in p), outside=sum(c["verdict"] == "OUTSIDE" for c in p))),
               mirror_orders_3sigma={k: [round(v, 2) for v in sorted((3 * o[0][k], 3 * o[1][k]))] for k in ("1", "2", "3", "8")}, table_sha256=hashlib.sha256(tab.encode()).hexdigest(), validation_ok=bool(ok), script_sha256=hashlib.sha256(open(__file__, "rb").read()).hexdigest())
    json.dump(RES, open(HERE + "/product17.results.json", "w"), indent=1, sort_keys=True, ensure_ascii=False); print("\nvalidation: %s" % ("ALL PASS" if ok else "FAIL")); return ok
if __name__ == "__main__": sys.exit(0 if main() else 1)
