#!/usr/bin/env python3
"""Chapter 2, chain 7 run 8 (ledger E44): THE DRAFTER'S RERUNS OF THE NINTH REFEREE PASS.

The ninth hostile referee failed v1.4 (P1-P5 NOT MET, P6 MET; 18 findings, 7 major). This script reruns what can be rerun, with
the referee's own figures as the independent answers to check against. It changes no design figure and supersedes nothing.
  1. the mass condition: what the two tables leave between two layers if the second layer is exposed on the OTHER wafer table
     (its mass error unrelated: 0.03% apart), if a field is scanned in the OPPOSITE direction in the second layer, and if the
     mass error is reversed; and whether the 'same mass error' figure is anything but the model's assumed noise;
  2. the statistic: nine pairs in ten against three standard deviations (the 99.7th percentile and the mean plus 3 sigma);
  3. the calibration of the pair: the 0.3 nm counted as a bias, not in quadrature; a mask-placement figure in its place;
  4. light: the illuminator's floor with the reserve spent and the restated measurement times;
  7, 8, 11, 17 (moderate and minor, arithmetic only): the margins against 1.4 nm; tolerance-type groups counted twice over
     instead of root two; heater steadiness if the channels are not independent; the pair on one basis;
  9. the contradictions the referee quoted: is each quoted string in the current text or in BUILD_TESTS.md?
Stage runs: blueprint/stage/flex.py, 0.30 m/s, 20 m/s2, from 16 ms after the end of acceleration, 120 noise seeds.
Writes ninth17.results.json."""
import sys, os, math, json, hashlib, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
for p in ("", "/../light", "/../stage", "/../heat", "/../throughput", "/../imaging"): sys.path.insert(0, HERE + p)
import budget as LB, budgets17 as BU, overlay17 as OV, usecase17 as UC, grouping17 as GP, flex, design17 as DS
V1, A, MASS, SETTLE, NSEED = 0.30, 20.0, 3e-4, 0.016, 120
FIELD_S = (0.034 + 0.03 - math.sqrt(0.03 ** 2 - 0.013 ** 2)) / V1          # the time the strip takes to cross one field
def traces(kind, ff, seeds, **kw):
    out = []
    for s in seeds:
        base = dict(DS.WAFER, v=V1, amax=A) if kind == "wafer" else dict(DS.MASK, v=4 * V1, amax=4 * A); base.update(kw)
        r = flex.run(ff_err=ff, notch_err=0.0, seed=s, **base); assert r["stable"]; j = r["i0"] + int(round(SETTLE * r["fs"])); out.append(r["ma"][j:] * 1e9)
    n = min(len(t_) for t_ in out); return np.array([t_[:n] for t_ in out])       # the whole trace after settling; the field itself is its first FIELD_S seconds
def st(a): a = np.asarray(a, float); return dict(p90=float(np.percentile(a, 90)), p997=float(np.percentile(a, 99.7)), mean3=float(a.mean() + 3 * a.std()), largest=float(a.max()))
def pairs(P, Q, same):
    n = len(P); idx = itertools.combinations(range(n), 2) if same else ((i, j) for i in range(n) for j in range(n) if i != j)
    return [float(np.abs(P[i] - Q[j]).max()) for i, j in idx]
def opposite(P):
    """Second layer scanned the other way: the point exposed first is now exposed last, and the transient changes sign."""
    n = len(P); return [float(np.abs(P[i] + P[j][::-1]).max()) for i in range(n) for j in range(n) if i != j]
def add(d1, d2): return {k: d1[k] + d2[k] for k in d1}
def main():
    RES = {}; ok = True; seeds = tuple(range(1, NSEED + 1))
    LY = json.load(open(HERE + "/layer17.results.json")); GR = json.load(open(HERE + "/grouping17.results.json")); PF = json.load(open(HERE + "/../imaging/profile17.results.json")); CN = json.load(open(HERE + "/../imaging/contact17.results.json"))
    along = list(OV.ROWS) + UC.NEW; across = list(OV.CROSS_ROWS) + UC.NEW; ch, cx = OV.grouped(along, GP.FIVE), OV.grouped(across, GP.FIVE); booked2 = 2 * 0.38 ** 2; S1, U1 = OV.TARGET_ONE, OV.TARGET_USEFUL_ONE
    s17 = sorted(3 * PF[k]["sampled"]["17"] for k in ("f2", "f3")); sp = lambda x, t: 100 * (1 - x / t)
    chg = lambda v: math.sqrt(ch ** 2 - booked2 + v ** 2)
    pair_q = lambda c, cal=0.3: [math.sqrt(c ** 2 + cal ** 2 + x ** 2) for x in s17]
    print("STAGE RUNS (%d seeds, two tables, four mass errors) ..." % NSEED)
    FULL = {}; NF = int(round(FIELD_S * 20000.0))
    for kind in ("wafer", "mask"):
        FULL[kind] = {k: traces(kind, f, seeds) for k, f in (("P", MASS), ("Z", 0.0), ("N", -MASS), ("Q", MASS - 1e-4))}
    T = {k: {q: v[:, :NF] for q, v in FULL[k].items()} for k in FULL}       # every figure below is over the field's own length
    def group(fn):                                      # the two tables added linearly, statistic by statistic
        return add(st(fn(T["wafer"])), st(fn(T["mask"])))
    G = dict(same=group(lambda t: pairs(t["P"], t["P"], True)), moved=group(lambda t: pairs(t["P"], t["Q"], False)), other_table=group(lambda t: pairs(t["P"], t["Z"], False)),
             reversed=group(lambda t: pairs(t["P"], t["N"], False)), opposite_direction=group(lambda t: opposite(t["P"])))
    one = {k: st([float(np.abs(x).max()) for x in T[k]["P"]]) for k in T}
    print("VALIDATION")
    f40 = {k: {q: v[:40] for q, v in FULL[k].items()} for k in FULL}; near40 = float(np.percentile(pairs(f40["wafer"]["P"], f40["wafer"]["Q"], False), 90) + np.percentile(pairs(f40["mask"]["P"], f40["mask"]["Q"], False), 90))
    one40 = [float(np.percentile([np.abs(x).max() for x in f40[k]["P"]], 90)) for k in ("wafer", "mask")]; tb = LY["tables"]
    t = abs(near40 - tb["group_two_layers"]["p90"]["along"]["near"]) < 0.004 and abs(one40[0] - tb["wafer_along"]["one"]["p90"]) < 0.004 and abs(one40[1] - tb["mask_along"]["one"]["p90"]) < 0.004; ok &= t
    nf40 = float(np.percentile(pairs(T["wafer"]["P"][:40], T["wafer"]["Q"][:40], False), 90) + np.percentile(pairs(T["mask"]["P"][:40], T["mask"]["Q"][:40], False), 90)); RES["field_length"] = dict(whole_trace=round(near40, 3), field_only=round(nf40, 3))
    print("   (layer17.py read each trace to its end, 0.4 s; a field lasts %.3f s. Over the field alone the same forty seeds give %.3f nm, so the figure on file is high by %.3f)" % (FIELD_S, nf40, near40 - nf40))
    print("1. the first forty seeds reproduce layer17.py by its own method: scan group %.3f (%.3f on file), rows %.3f / %.3f (%.3f / %.3f) -> %s" % (near40, tb["group_two_layers"]["p90"]["along"]["near"], one40[0], one40[1], tb["wafer_along"]["one"]["p90"], tb["mask_along"]["one"]["p90"], "PASS" if t else "FAIL"))
    REF = dict(moved_3sigma=(0.269, 0.274), other_p90=0.42, other_3sigma=0.51, opposite_p90=0.451, opposite_p997=0.515, reversed_p90=0.77, reversed_3sigma=0.86, rows_mean3=(0.259, 0.219))
    cmp_ = [("scan group with the mass condition at 3 sigma", G["moved"]["p997"], 0.5 * sum(REF["moved_3sigma"])), ("other wafer table, nine in ten", G["other_table"]["p90"], REF["other_p90"]), ("other wafer table, 3 sigma", G["other_table"]["p997"], REF["other_3sigma"]),
            ("opposite scan direction, nine in ten", G["opposite_direction"]["p90"], REF["opposite_p90"]), ("opposite scan direction, 3 sigma", G["opposite_direction"]["p997"], REF["opposite_p997"]),
            ("mass error reversed, nine in ten", G["reversed"]["p90"], REF["reversed_p90"]), ("mass error reversed, 3 sigma", G["reversed"]["p997"], REF["reversed_3sigma"]),
            ("wafer-table row at the mean plus 3 sigma", one["wafer"]["mean3"], REF["rows_mean3"][0]), ("mask-table row at the mean plus 3 sigma", one["mask"]["mean3"], REF["rows_mean3"][1])]
    RES["against_referee"] = {}
    for name, mine, ref in cmp_:
        t = abs(mine / ref - 1) < 0.12; ok &= t; RES["against_referee"][name] = dict(mine=round(mine, 3), referee=ref, agrees=bool(t)); print("2. %-48s %.3f nm (the referee: %.3f) -> %s" % (name + ":", mine, ref, "AGREES" if t else "DIFFERS"))

    print("\nFINDING 1. THE MASS CONDITION (the two tables between two layers, added linearly; nm). Changing errors along the scan and the corrected pair as the document counts it (0.3 nm in quadrature), to spare under the proposed %.1f nm" % U1)
    RES["finding1"] = {}
    for key, label in (("moved", "the document's case: same table, same direction, mass moved 0.01%"), ("same", "mass error unchanged"), ("other_table", "the OTHER wafer table (mass error 0.03% apart)"), ("opposite_direction", "the same field scanned the OPPOSITE way"), ("reversed", "mass error reversed (0.03% each way)")):
        g = G[key]; row = {}
        for q in ("p90", "p997"):
            c = chg(g[q]); pr = pair_q(c); row[q] = dict(scan_group=round(g[q], 3), changing=round(c, 3), strict=round(sp(c, S1), 1), proposed=round(sp(c, U1), 1), pair=[round(pr[0], 3), round(pr[1], 3)], pair_proposed=round(sp(pr[1], U1), 1))
        RES["finding1"][key] = row
        print("   %-68s nine in ten: group %.3f -> %.3f nm (pair %.3f, %+.1f%%); 3 sigma: group %.3f -> %.3f nm (pair %.3f, %+.1f%%)" % (label + ":", row["p90"]["scan_group"], row["p90"]["changing"], row["p90"]["pair"][1], row["p90"]["pair_proposed"], row["p997"]["scan_group"], row["p997"]["changing"], row["p997"]["pair"][1], row["p997"]["pair_proposed"]))
    # is the 'same mass error' figure anything but the assumed noise? double the model's sensor and force noise
    D = {k: traces(k, MASS, seeds[:40], sens=120e-12, fdist=10e-3)[:, :NF] for k in ("wafer", "mask")}; d2 = sum(np.percentile(pairs(D[k], D[k], True), 90) for k in D); d1 = sum(np.percentile(pairs(T[k]["P"][:40], T[k]["P"][:40], True), 90) for k in T)
    RES["finding1"]["noise_doubled"] = dict(same_p90=round(float(d1), 3), with_noise_doubled=round(float(d2), 3), ratio=round(float(d2 / d1), 2))
    print("   the 'same mass error' figure with the model's sensor and force noise doubled: %.3f -> %.3f nm (x%.2f): it is the assumed noise (60 pm and 5 mN, unsourced) and scales with it" % (d1, d2, d2 / d1))
    t = "two tables so that one is measured while the other is exposed" in open(HERE + "/../build_tests.py", encoding="utf-8").read(); RES["finding1"]["two_tables_in_sheet"] = bool(t)
    print("   the wafer-table sheet specifies two tables ('one is measured while the other is exposed'): %s; nothing in the design says a wafer returns to the same table or is scanned the same way" % ("CONFIRMED" if t else "not found"))

    print("\nFINDING 2. THE STATISTIC. The budget's heading says 'largest or three standard deviations'; the scan group was entered at nine pairs in ten")
    m3 = G["moved"]; c90, c997, cm3 = chg(m3["p90"]), chg(m3["p997"]), chg(m3["mean3"]); r3 = math.sqrt(ch ** 2 - booked2 + 2 * (one["wafer"]["mean3"] + one["mask"]["mean3"]) ** 2); r997 = math.sqrt(ch ** 2 - booked2 + 2 * (one["wafer"]["p997"] + one["mask"]["p997"]) ** 2)
    RES["finding2"] = dict(scan_group=dict(p90=round(m3["p90"], 3), p997=round(m3["p997"], 3), mean3=round(m3["mean3"], 3), largest=round(m3["largest"], 3)), changing=dict(p90=round(c90, 3), p997=round(c997, 3), mean3=round(cm3, 3)), strict_p997=round(sp(c997, S1), 1), proposed_p997=round(sp(c997, U1), 1),
                           pair_p997=[round(x, 3) for x in pair_q(c997)], pair_proposed_p997=[round(sp(x, U1), 1) for x in pair_q(c997)][::-1], rows=dict(wafer={k: round(v, 3) for k, v in one["wafer"].items()}, mask={k: round(v, 3) for k, v in one["mask"].items()}),
                           without_condition=dict(p997=round(r997, 3), mean3=round(r3, 3), proposed=[round(sp(r3, U1), 1), round(sp(r997, U1), 1)]))
    print("   scan group with the mass condition: %.3f (nine in ten), %.3f (99.7th percentile), %.3f (mean + 3 sigma), %.3f (largest of %d pairs)" % (m3["p90"], m3["p997"], m3["mean3"], m3["largest"], NSEED * (NSEED - 1)))
    print("   changing errors along the scan: %.3f -> %.3f nm at 3 sigma (strict %+.1f%%, proposed %+.1f%%); corrected pair %.3f-%.3f nm (%+.1f%% to %+.1f%%)" % (c90, c997, sp(c997, S1), sp(c997, U1), *pair_q(c997), sp(pair_q(c997)[1], U1), sp(pair_q(c997)[0], U1)))
    print("   one-exposure rows over %d seeds: wafer %.3f (nine in ten) / %.3f (99.7th) / %.3f (mean + 3 sigma); mask %.3f / %.3f / %.3f; the booked 0.19 is the median" % (NSEED, one["wafer"]["p90"], one["wafer"]["p997"], one["wafer"]["mean3"], one["mask"]["p90"], one["mask"]["p997"], one["mask"]["mean3"]))
    print("   without the condition, rows at 3 sigma: %.3f-%.3f nm (proposed %+.1f%% to %+.1f%%)" % (min(r3, r997), max(r3, r997), sp(max(r3, r997), U1), sp(min(r3, r997), U1)))

    print("\nFINDING 3. THE CALIBRATION OF THE PAIR (changing errors %.3f nm, the document's; left between 17 points %.3f-%.3f nm)" % (c90, s17[0], s17[1]))
    bias = [0.3 + math.hypot(c90, x) for x in s17]; bias3 = [0.3 + math.hypot(c997, x) for x in s17]; m05, m071 = pair_q(c90, 0.5)[1], pair_q(c90, 0.5 * 2 ** 0.5)[1]; px = math.sqrt(cx ** 2 - 2 * 0.23 ** 2 + LY["tables"]["group_two_layers"]["p90"]["across"]["near"] ** 2); pxl = [math.sqrt(px ** 2 + 0.09 + x ** 2) for x in s17]
    tr = PF["f2"].get("transfer") or {}
    RES["finding3"] = dict(in_quadrature=[round(x, 3) for x in pair_q(c90)], as_bias=[round(x, 3) for x in bias], as_bias_strict=[round(sp(x, S1), 1) for x in bias][::-1], as_bias_proposed=[round(sp(x, U1), 1) for x in bias][::-1], as_bias_3sigma=[round(x, 3) for x in bias3],
                           mask_placement_0p5=round(m05, 3), mask_placement_0p5_proposed=round(sp(m05, U1), 1), two_masks_0p71=round(m071, 3), two_masks_proposed=round(sp(m071, U1), 1), across_with_left=[round(x, 3) for x in pxl], across_in_document=GR["run5"]["condition_p90"]["pair_across"])
    print("   0.3 nm in quadrature (the document): %.3f-%.3f nm. As a BIAS under 'mean plus three standard deviations': %.3f-%.3f nm (strict %+.1f%% to %+.1f%%; proposed %+.1f%% to %+.1f%%); with the scan group at 3 sigma %.3f-%.3f" % (*pair_q(c90), *bias, sp(bias[1], S1), sp(bias[0], S1), sp(bias[1], U1), sp(bias[0], U1), *bias3))
    print("   with 0.5 nm (a mask's placement at the wafer, the only figure on file) in place of 0.3: %.3f nm (%+.1f%%); with two masks, 0.71 nm: %.3f nm (%+.1f%%)" % (m05, sp(m05, U1), m071, sp(m071, U1)))
    print("   across the scan the document's %.3f nm leaves out what is left between the 17 points: %.3f-%.3f nm with it" % (GR["run5"]["condition_p90"]["pair_across"], *pxl))
    t = abs(bias[0] - 1.43) < 0.01 and abs(m05 - 1.233) < 0.004 and abs(m071 - 1.332) < 0.004; ok &= t; print("   CHECK against the referee's 1.43-1.44, 1.233 and 1.332 nm -> %s" % ("AGREES" if t else "DIFFERS"))

    print("\nFINDING 4. LIGHT")
    ms = LY["measure"]; need = lambda swap: next(P for P in np.arange(1.2, 1.6, 0.0005) if LB.wph(P, 200.0, swap=swap)[0] >= 130.0); nb, nw = need(4.0 + ms["best_s"]), need(4.0 + ms["worst_s"]); g = BU.geometry(); fl = [g * nb / 1.56, g * nw / 1.56]
    RES["finding4"] = dict(watts_for_130=[round(float(nb), 3), round(float(nw), 3)], illuminator_floor_percent=[round(100 * float(fl[0]), 1), round(100 * float(fl[1]), 1)], design_level_wph=ms["wph"]["20/design"]["wph"], reserve_margin_W=ms["wph"]["20/reserve"]["margin_W"])
    print("   130 wafers/hour needs %.3f-%.3f W with the restated measurements; with the reserve spent the illuminator may fall to %.1f-%.1f%% of its light before the requirement is missed (the allocation is %.0f%%, unsourced); the design level gives %.1f-%.1f wafers/hour" % (nb, nw, 100 * fl[0], 100 * fl[1], 100 * g, *ms["wph"]["20/design"]["wph"]))
    t = abs(100 * fl[0] - 55.3) < 0.3 and abs(100 * fl[1] - 58.1) < 0.3; ok &= t; print("   CHECK against the referee's 55.3-58.1%% -> %s" % ("AGREES" if t else "DIFFERS"))

    print("\nFINDINGS 7, 8, 11, 17 (arithmetic)")
    p14 = [sp(c90, 1.4), sp(pair_q(c90)[1], 1.4), sp(GR["run5"]["condition_p90"]["pair_across"], 1.4)]
    grp = {g_: (sum(r[1] for r in along if any(r[0].startswith(k) for k in ks)),) for g_, ks in GP.FIVE.items()}; alone = [r[1] for r in along if not any(r[0].startswith(k) for ks in GP.FIVE.values() for k in ks)]
    def total(double):
        v = m3["p90"] ** 2
        for g_, (a1,) in grp.items():
            if g_ != "the scan": v += ((2.0 if g_ in double else 2 ** 0.5) * a1) ** 2
        for a1, nm in zip(alone, [r[0] for r in along if not any(r[0].startswith(k) for ks in GP.FIVE.values() for k in ks)]): v += ((2.0 if nm.split(",")[0] in double else 2 ** 0.5) * a1) ** 2
        return math.sqrt(v)
    t0 = total(()); t1 = total(("frame temperature", "mask seating")); t2 = total(("frame temperature", "mask seating", "wafer clamp")); t3 = total(("frame temperature", "mask seating", "wafer clamp", "exposure heat"))
    z = 3.0 * math.sqrt(42); un = [math.hypot(c90, x) for x in CN["fixed"]["lin"]]
    RES["moderate"] = dict(against_1p4=dict(changing=round(p14[0], 1), pair_along=round(p14[1], 1), pair_across=round(p14[2], 1)), groups_counted_twice=dict(as_document=round(t0, 3), frame_and_mask_seating=round(t1, 3), and_wafer_clamp=round(t2, 3), and_heat=round(t3, 3), proposed=[round(sp(t1, U1), 1), round(sp(t2, U1), 1), round(sp(t3, U1), 1)]),
                           heater_mW=dict(independent=3.0, linear_over_six_mirrors=round(z / (6 * math.sqrt(7)), 2), all_in_common=round(z / 42, 2)), uncorrected_pair_on_one_basis=[round(un[0], 3), round(un[1], 3)])
    print("   7. against the 1.4 nm also on file (U2): changing errors %+.1f%%, corrected pair %+.1f%% along and %+.1f%% across - none a fifth" % tuple(p14))
    print("   8. if the frame-temperature and mask-seating groups differ between layers by twice their size, not root two: %.3f nm (%+.1f%% under 1.5); with the wafer clamp too %.3f; with exposure heat too %.3f (document: %.3f)" % (t1, sp(t1, U1), t2, t3, t0))
    print("   11. each heater zone steady to 3.0 mW assumes 42 independent channels; added linearly over six mirrors %.2f mW; all 42 in common %.2f mW" % (z / (6 * math.sqrt(7)), z / 42))
    print("   17. the uncorrected pair on the same basis as the corrected one (with the mass condition): %.3f-%.3f nm (the document's 1.687-1.835 is on the booked basis)" % (un[0], un[1]))
    t = abs(t0 - c90) < 0.002 and abs(p14[0] - 19.8) < 0.3 and abs(t1 - 1.323) < 0.004 and abs(un[0] - 1.613) < 0.004 and abs(un[1] - 1.768) < 0.004; ok &= t; print("   CHECK: the group sum reproduces the document's total (%.3f), and the referee's 19.8%%, 1.323 and 1.613-1.768 -> %s" % (t0, "AGREES" if t else "DIFFERS"))

    print("\nFINDING 9. THE CONTRADICTIONS QUOTED: is each string in the current part of BLUEPRINT.md or in BUILD_TESTS.md?")
    B = open(HERE + "/../BLUEPRINT.md", encoding="utf-8").read(); i = B.find("## History"); cur = " ".join(B[:i].split()); bt = " ".join(open(HERE + "/../BUILD_TESTS.md", encoding="utf-8").read().split())
    Q = [("tests", "only margin"), ("tests", "116 wafers/hour"), ("tests", "from 1.079 to 1.091"), ("tests", "from 21% to 8%"), ("tests", "0.96 nm"), ("tests", "the whole 1.05 nm target"), ("tests", "the budget uses 250 W"), ("tests", "with two poles"),
         ("tests", "%.3f nm along the scan and %.3f across it without the mass condition" % (GR["run5"]["booked"]["along"], GR["run5"]["booked"]["across"])), ("current", "matched to 5%"), ("current", "Nothing in this design corrects the rest"), ("current", "11.5 minutes"), ("current", "0.83 of 1.05 nm"),
         ("current", "one family of masks"), ("current", "130 wafers/hour at 20 mJ/cm2 |"), ("current", "could be used as they stand"), ("current", "G12"), ("current", "the rule is a fifth"), ("tests", "the same figures pass")]
    found = [(w, s, (s in (bt if w == "tests" else cur))) for w, s in Q]; RES["finding9"] = dict(quoted=len(Q), found=sum(1 for f in found if f[2]), items=[[w, s, bool(f)] for w, s, f in found])
    for w, s, f in found: print("   %-8s %-80s %s" % (w, "'" + s + "'", "PRESENT" if f else "not found"))
    print("   %d of %d quoted strings are present" % (RES["finding9"]["found"], len(Q)))
    RES["seeds"] = NSEED; RES["validation_ok"] = bool(ok); print("\nvalidation: %s" % ("ALL PASS" if ok else "FAIL"))
    RES["script_sha256"] = hashlib.sha256(open(__file__, "rb").read()).hexdigest(); json.dump(RES, open(HERE + "/ninth17.results.json", "w"), indent=1, sort_keys=True); return ok
if __name__ == "__main__": sys.exit(0 if main() else 1)
