#!/usr/bin/env python3
"""Chapter 2, chain 9 run 1 (ledger E51, U13, G26): THE PAIR OF LAYERS A CHIP USES, AS A MACHINE PLACES IT, AGAINST 2.0 nm.

The drafter's ruling U10 (unlike layers scored against 2.5 nm of the 3.5 nm on-product need) was judged a widened tolerance by the
tenth referee and is STRUCK (U13, made under the author's delegation of 2026-12-11). The pair - 17 nm lines under two poles over
contacts at 54 nm pitch under four - is scored here as a MACHINE figure against 2.0 nm (U9's figure when anything but like layers
on one wafer table is in play), a fifth to spare, with 1.9 nm (the cited article's scanner budget for the next generation, U8)
beside it. product17.py is the record of U10 and is not changed.

follow17.py (E50) shows that no mark an optical sensor can read moves as the lines do. So each layer is placed from marks, and
what the marks get wrong is either left in, or measured once on the device patterns themselves and taken out. Five cases:
  A  placed from plain marks, nothing else (the design as it stood): marks17.py's term, nine marks to two ends;
  B  + the offset and rotation that marks get wrong measured once per machine and pair of settings on device patterns
       (a fab's electron-microscope overlay; its accuracy charged as an OFFSET, not in quadrature);
  C  + a bow by the mirror movements;
  D  + the profile along the arc written into one mask of the pair, to a smooth curve of order 8;
  E  as D, the profile taken as measured at 17 places.
pair = sqrt(changing^2 + fixed^2 + both masks^2) + offset. Changing errors are budget15.py's for unlike layers, UNCHANGED here
(18 of its 31 rows are allowances: the tenth referee's finding 3 stands against them; chain 9 run 2 reads for sourced figures).
Across the scan the corrected cases are NOT computed: profile17.py has the upper line's end at nine places only.
Writes placed17.results.json; table() is the block BLUEPRINT.md carries between PLACED17 BEGIN / END."""
import sys, os, math, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
def _r(p): return json.load(open(HERE + "/../" + p))
TARGET, NEXT, STRUCK, RULE = 2.0, 1.9, 2.5, 0.20
def spare(v, t): return 100.0 * (t - v) / t
def build():
    B = _r("budget/budget15.results.json")["pair_basis"]; MK = _r("imaging/marks17.results.json"); PF = _r("imaging/profile17.results.json"); FW = _r("imaging/follow17.results.json")
    ch, chx, masks, sem = B["changing_along"], B["changing_across"], B["two_masks_at_wafer"], B["sem_accuracy"]
    s3 = lambda key, *path: sorted(3 * _dig(PF[k], path) for k in ("f2", "f3"))
    marks = sorted([3 * MK[k]["from_marks_nine"] for k in ("f3", "f2")] + [3 * MK[k]["from_marks_ends"] for k in ("f3", "f2")]); marks = [marks[0], marks[-1]]
    bias = sorted(3 * MK[k]["bias_marks_to_device"] for k in ("f2", "f3"))
    fixed = dict(A=marks, B=B["fixed_lin"], C=B["fixed_bow"], D=s3(None, "orders", "8"), E=s3(None, "sampled", "17"))
    name = dict(A="placed from plain marks, nothing calibrated (the design as it stood)",
                B="+ what marks get wrong (offset, rotation) measured once on device patterns",
                C="+ a bow by the mirror movements",
                D="+ the profile along the arc written into one mask, to a curve of order 8",
                E="as the last, the profile taken as measured at 17 places")
    cases = []
    for k in "ABCDE":
        off = [0.0, 0.0] if k == "A" else list(sem); f = fixed[k]
        pair = [math.sqrt(ch ** 2 + f[0] ** 2 + masks ** 2) + off[0], math.sqrt(ch ** 2 + f[1] ** 2 + masks ** 2) + off[1]]
        cases.append(dict(key=k, name=name[k], fixed=[round(x, 3) for x in f], offset=off, pair=[round(x, 3) for x in pair],
                          spare=[round(spare(pair[1], TARGET), 1), round(spare(pair[0], TARGET), 1)], spare_next=[round(spare(pair[1], NEXT), 1), round(spare(pair[0], NEXT), 1)],
                          spare_struck=[round(spare(pair[1], STRUCK), 1), round(spare(pair[0], STRUCK), 1)],
                          keeps=bool(pair[1] <= (1 - RULE) * TARGET), keeps_next=bool(pair[1] <= (1 - RULE) * NEXT), outside=bool(pair[1] > TARGET)))
    fx = B["fixed_across"]; ax = [math.sqrt(chx ** 2 + fx[0] ** 2 + masks ** 2) + sem[0], math.sqrt(chx ** 2 + fx[1] ** 2 + masks ** 2) + sem[1]]
    cx = s3(None, "across", "orders", "8"); axc = [math.sqrt(chx ** 2 + c ** 2 + masks ** 2) + o for c, o in zip(cx, sem)]
    al = _r("imaging/profile17.results.json"); iff = [math.sqrt(chx ** 2 + f ** 2 + masks ** 2) + o for f, o in zip(fixed["D"], sem)]
    room = math.sqrt(max(0.0, ((1 - RULE) * TARGET - sem[1]) ** 2 - ch ** 2 - masks ** 2))
    R = dict(target=TARGET, next=NEXT, struck=STRUCK, changing=[ch, chx], masks=masks, sem_as_offset=list(sem), marks_get_wrong=[round(x, 2) for x in bias], cases=cases,
             across=dict(calibrated=[round(x, 3) for x in ax], spare=[round(spare(ax[1], TARGET), 1), round(spare(ax[0], TARGET), 1)], outside=bool(ax[1] > TARGET), fixed=fx,
                         contacts_alone_order8=[round(x, 3) for x in cx], corrected_computed=False, if_no_larger_than_along=[round(x, 3) for x in iff], spare_if=[round(spare(iff[1], TARGET), 1), round(spare(iff[0], TARGET), 1)]),
             fixed_term_room_for_a_fifth=round(room, 3), allowed=round((1 - RULE) * TARGET, 3),
             kept=[c["key"] for c in cases if c["keeps"]], kept_next=[c["key"] for c in cases if c["keeps_next"]],
             mark_test=dict(lines=FW["device_lines"], least_coarse_minus_lines=FW["least_coarse_minus_lines"], best=FW["best_design"], none_follows=FW["no_coarse_reading_follows"], fine_follows=FW["fine_follows"]))
    return R
def _dig(d, path):
    for p in path: d = d[p]
    return d
def table(R):
    L = ["| Case (along the scan) | Fixed term, nm | Offset, nm | The pair, nm | To spare under 2.0 nm | Under 1.9 nm | Under the struck 2.5 nm | A fifth under 2.0? |", "|---|---|---|---|---|---|---|---|"]
    for c in R["cases"]:
        L.append("| %s. %s | %.2f-%.2f | %s | %.3f-%.3f | %+.1f%% to %+.1f%% | %+.1f%% to %+.1f%% | %+.1f%% to %+.1f%% | %s |" % (c["key"], c["name"], *c["fixed"], ("%.1f-%.1f" % tuple(c["offset"])) if c["offset"][1] else "none", *c["pair"], *c["spare"], *c["spare_next"], *c["spare_struck"],
                 "expected, under the conditions below" if c["keeps"] else ("NO: outside 2.0 nm at the upper end" if c["outside"] else "NO")))
    return "\n".join(L)
def main():
    R = build(); ok = True
    T49 = _r("budget/tenth17.results.json")["finding2"]
    a = R["cases"][0]["pair"]; t = abs(a[0] - T49["nine marks"]["pair"][0]) < 0.002 and abs(a[1] - T49["two ends"]["pair"][1]) < 0.002; ok &= t
    print("check 1: case A reproduces tenth17.py's pair placed from marks (%.3f-%.3f against %.3f-%.3f) -> %s" % (*a, T49["nine marks"]["pair"][0], T49["two ends"]["pair"][1], "PASS" if t else "FAIL"))
    P17 = _r("budget/product17.results.json") if os.path.exists(HERE + "/product17.results.json") else None
    b = R["cases"][1]; nooff = [b["pair"][0] - b["offset"][0], b["pair"][1] - b["offset"][1]]; B15 = _r("budget/budget15.results.json")
    ref = [c for c in B15["pair_cases"] if c["label"] == "lines over contacts, nothing corrected"][0]["along"]; t = abs(nooff[0] - ref[0]) < 0.002 and abs(nooff[1] - ref[1]) < 0.002; ok &= t
    print("check 2: case B without its offset is budget15.py's 'nothing corrected' pair (%.3f-%.3f against %.3f-%.3f): that case had the calibration inside it -> %s" % (*nooff, *ref, "PASS" if t else "FAIL"))
    t = all(abs(math.sqrt(f ** 2 + w ** 2) / m - 1) < 0.02 for f, w, m in zip(R["cases"][1]["fixed"], R["marks_get_wrong"], sorted([3 * _r("imaging/marks17.results.json")[k]["from_marks_nine"] for k in ("f2", "f3")]))); ok &= t
    print("check 3: the device-fitted term and what marks get wrong (%.2f-%.2f nm) add in quadrature to the from-marks term within 2%% -> %s" % (*R["marks_get_wrong"], "PASS" if t else "FAIL"))
    d = R["cases"][3]; t = abs(d["pair"][1] - (math.sqrt(1.008 ** 2 + d["fixed"][1] ** 2 + 0.354 ** 2) + 0.4)) < 0.002 and d["keeps"] and not R["cases"][2]["keeps"] and not R["cases"][0]["keeps"]; ok &= t
    print("check 4: case D by hand, sqrt(1.008^2 + %.3f^2 + 0.354^2) + 0.4 = %.3f; A and C do not keep a fifth, D does -> %s" % (d["fixed"][1], d["pair"][1], "PASS" if t else "FAIL"))
    print("\n" + table(R))
    x = R["across"]; print("\nacross the scan, calibrated on device patterns and nothing else: %.3f-%.3f nm (%+.1f%% to %+.1f%%)%s; corrected: NOT computed (contacts alone leave %.2f-%.2f after order 8; if the pair leaves no more than along the scan, %.3f-%.3f nm)" % (*x["calibrated"], *x["spare"], ": OUTSIDE at the upper end" if x["outside"] else "", *x["contacts_alone_order8"], *x["if_no_larger_than_along"]))
    print("for a fifth under 2.0 nm with the calibration as a 0.4 nm offset the fixed term may be no more than %.3f nm (3 sigma)" % R["fixed_term_room_for_a_fifth"])
    R["validation_ok"] = bool(ok); R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest()
    json.dump(R, open(HERE + "/placed17.results.json", "w"), indent=1, sort_keys=True)
    print("\nvalidation: %s" % ("ALL PASS" if ok else "FAIL")); return 0 if ok else 1
if __name__ == "__main__": sys.exit(main())
