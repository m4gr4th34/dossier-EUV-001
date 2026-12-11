#!/usr/bin/env python3
"""Chapter 2, chain 8 run 6 (ledger E49): THE DRAFTER'S RERUNS OF THE TENTH REFEREE PASS.

The tenth hostile referee failed v1.5 (P1-P5 NOT MET, P6 MET; 16 findings, 6 major). This script reruns what can be rerun, with
the referee's own figures as the independent answers to check against. It changes no design figure and supersedes nothing.
  1. the pair of layers scored against the document's OWN other figure (2.0 nm when table or machine differs, U9) and against
     the 1.9 nm the cited article gives for the next generation, beside the 2.5 nm of U10;
  2. the 'nothing corrected' pair with each layer placed from plain overlay marks (imaging/marks17.results.json), not from the
     device patterns;
  3. the like-on-like figure: its own Monte Carlo from the printed rows (a different seed and its own code), the allowances made
     larger by a common factor, the factor at which the fifth is lost, single rows, the image re-zeroed once a lot, pairs of
     refusals, and the least margin over ALL seven listed judgements;
  4. light: the watts 130 wafers an hour needs with every per-wafer cost the claim itself counts, in both conventions;
  5, 6. counts by search: things with a requirement and no design; stale strings in the current part and in BUILD_TESTS.md;
        three pass marks against the design's own figures;
  8, 9, 12, 13, 16 (moderate and minor, arithmetic only): the share of the per-lot bound inside a wafer; the tables' row scaled
     with the assumed noise; the room left in the wavefront budget; the four allowances tightened in chain 4 restored; the
     alignment row at the only figure on file; the time of one idle slot.
Writes tenth17.results.json. No stage, heat or image model is run here: every input is read from a results file."""
import sys, os, math, json, hashlib, re
import numpy as np
from scipy.special import ndtr
HERE = os.path.dirname(os.path.abspath(__file__))
def _r(p): return json.load(open(HERE + "/../" + p))
def spare(v, t): return 100.0 * (t - v) / t
B15 = _r("budget/budget15.results.json"); MK = _r("imaging/marks17.results.json"); C15 = _r("budget/claim15.results.json"); T17 = _r("budget/tables17.results.json")
ONE, OTHER, PRODUCT, NEXT = 1.4, 2.0, 2.5, 1.9            # U9's two figures, U10's, and the next generation's scanner budget in the cited article
FIFTH = 0.8 * ONE
ROWS = [(r["cause"], r["kind"], r["one"], r["source"], r["row"]) for r in B15["rows"]]
HEAT = ("light level", "cooling plates", "wafer pattern", "heater zones", "scale between measurements", "heater reference", "heater position", "mask's light known", "mask model")
FRAME, PLATES = "frame temperature", ("plate reading", "plate")

def mc(L, i=0, n=1000000, seed=10, dist="uniform"):
    """What 99.73% of the differences between two layers stay inside. Per cause one pair of standard normals shared by its rows."""
    rng = np.random.default_rng(seed); d = np.zeros(n); drv = {}
    def u(z):
        x = 2 * ndtr(z) - 1
        return x if dist == "uniform" else (np.sin(0.5 * math.pi * x) if dist == "cycling" else np.sign(z))
    for cause, kind, one, src, row in L:
        if cause not in drv: drv[cause] = (rng.standard_normal(n), rng.standard_normal(n))
        za, zb = drv[cause]; v = one[i]
        if kind == "noise": d += v * (za - zb) / 3
        elif kind == "bound": d += v * (u(za) - u(zb))
        elif kind == "one-sided": d += 0.5 * v * (u(za) - u(zb))
        elif kind == "two": d += v * za / 3
    return float(np.percentile(np.abs(d), 99.73))
def scale(L, f, pick): return [(c, k, [f * x for x in one] if pick(c, k, one, s, row) else one, s, row) for c, k, one, s, row in L]
def allow(L, f): return scale(L, f, lambda c, k, one, s, row: s == "ALLOWANCE")
def frame(L, f): return scale(L, f, lambda c, k, one, s, row: c == FRAME)
def no_g24(L): return [r for r in frame(L, 5.0) if r[0] not in PLATES]           # the frame rows at their per-lot bound, the plate rows gone
def heat_booked(L): return [r for r in L if r[0] not in HEAT] + [("heat, as booked", "noise", [0.51, 0.57], "", "the three heat rows whole and added")]

def main():
    RES = {}; ok = True; AG = {}
    def chk(name, mine, ref, tol=0.03):
        nonlocal ok
        a = abs(mine / ref - 1) <= tol if ref else abs(mine) <= tol; AG[name] = dict(mine=round(mine, 4), referee=ref, agrees=bool(a)); ok &= bool(a)
        print("   %-58s mine %8.3f   referee %8.3f   %s" % (name, mine, ref, "agrees" if a else "DIFFERS")); return mine
    # ------------------------------------------------------------------ finding 3 first: the base figure
    print("FINDING 3 - the like-on-like figure, from the %d printed rows, own Monte Carlo (seed 10)" % len(ROWS))
    base = [mc(ROWS, i) for i in (0, 1)]; rec = B15["record"]
    chk("base, along the scan (budget15: %.3f)" % rec["along"], base[0], 0.872); chk("base, across the scan (budget15: %.3f)" % rec["across"], base[1], 0.741)
    assert abs(base[0] / rec["along"] - 1) < 0.01 and abs(base[1] / rec["across"] - 1) < 0.01, "own Monte Carlo does not reproduce budget15"
    f3 = dict(base=[round(x, 3) for x in base], allowances={})
    for f, ref in ((1.25, 1.065), (1.5, 1.262), (2.0, 1.658)):
        v = chk("the %d allowance rows x %.2f" % (sum(1 for r in ROWS if r[3] == "ALLOWANCE"), f), mc(allow(ROWS, f)), ref); f3["allowances"]["%.2f" % f] = [round(v, 3), round(spare(v, ONE), 1)]
    lo, hi = 1.0, 2.0
    for _ in range(18):
        mid = 0.5 * (lo + hi); lo, hi = (mid, hi) if mc(allow(ROWS, mid), n=400000) < FIFTH else (lo, mid)
    f3["factor_losing_the_fifth"] = round(chk("common factor on the allowances at which the fifth is lost", 0.5 * (lo + hi), 1.32), 2)
    v = chk("mask height alone doubled", mc(scale(ROWS, 2.0, lambda c, k, one, s, row: row.startswith("mask height"))), 1.159); f3["mask_height_doubled"] = [round(v, 3), round(spare(v, ONE), 1)]
    v = chk("wafer alignment at 1 nm (the only figure on file, G14)", mc(scale(ROWS, 5.0, lambda c, k, one, s, row: c == "wafer alignment")), 1.640); f3["alignment_1nm"] = [round(v, 3), round(spare(v, ONE), 1)]
    v = chk("image re-zeroed once a lot, plate rows removed (G24 refused)", mc(no_g24(ROWS)), 1.127); f3["g24_refused"] = [round(v, 3), round(spare(v, ONE), 1)]
    PAIRS = (("heat rows as booked + slow states at their limits", lambda: mc(heat_booked(ROWS), dist="limits"), 1.259),
             ("G24 refused + heat rows as booked", lambda: mc(heat_booked(no_g24(ROWS))), 1.322),
             ("G24 refused + slow states cycling", lambda: mc(no_g24(ROWS), dist="cycling"), 1.276),
             ("frame share one half + heat rows as booked", lambda: mc(heat_booked(frame(ROWS, 2.5))), 1.161),
             ("frame share one half + slow states cycling", lambda: mc(frame(ROWS, 2.5), dist="cycling"), 1.040),
             ("frame share one half + slow states at their limits", lambda: mc(frame(ROWS, 2.5), dist="limits"), 1.253),
             ("heat rows as booked + slow states cycling", lambda: mc(heat_booked(ROWS), dist="cycling"), 1.155),
             ("allowances x 1.25 + slow states cycling", lambda: mc(allow(ROWS, 1.25), dist="cycling"), 1.155),
             ("allowances x 1.25 + heat rows as booked", lambda: mc(heat_booked(allow(ROWS, 1.25))), 1.247),
             ("frame share one half + allowances x 1.5", lambda: mc(allow(frame(ROWS, 2.5), 1.5)), 1.372),
             ("G24 refused + allowances x 1.25", lambda: mc(allow(no_g24(ROWS), 1.25)), 1.394))
    f3["pairs"] = []
    for name, fn, ref in PAIRS:
        v = chk("two refusals: " + name, fn(), ref); f3["pairs"].append(dict(name=name, nm=round(v, 3), spare=round(spare(v, ONE), 1), keeps_a_fifth=bool(v <= FIFTH)))
    f3["pairs_keeping_a_fifth"] = sum(1 for p in f3["pairs"] if p["keeps_a_fifth"]); f3["pairs_tried"] = len(f3["pairs"])
    v = chk("three refusals: G24, heat as booked, states cycling", mc(heat_booked(no_g24(ROWS)), dist="cycling"), 1.444); f3["three"] = [round(v, 3), round(spare(v, ONE), 1)]
    RS = B15["readings_spare"]; seven = ("heat_rows_whole_and_added", "wafer_pattern_not_cancelled", "mask_model_error_two_sided", "frame_once_a_lot")       # the listed judgements budget15 has a variant for
    f3["least_spare_one_judgement_refused"] = min(RS[k][0] for k in seven); f3["claimed_least"] = 21.1
    chk("least margin with ONE listed judgement refused, percent", f3["least_spare_one_judgement_refused"], 19.8, 0.005)
    al = [r for r in ROWS if r[3] == "ALLOWANCE"]; f3["allowance_rows"] = len(al); f3["rows"] = len(ROWS)
    var = {}
    for c, k, one, s, row in ROWS:
        var[c] = var.get(c, 0.0) + {"noise": math.sqrt(2), "bound": 2.0, "one-sided": 1.0, "repeats": 0.0, "two": 1.0}[k] * one[0]
    tot = sum(x * x for x in var.values()); f3["mask_seating_share_percent"] = round(100 * var["mask seating"] ** 2 / tot); f3["four_largest_share_percent"] = round(100 * sum(var[c] ** 2 for c in ("mask seating", "wafer alignment", "wafer clamp")) / tot)
    print("   by variance (bounds at twice their size): mask seating %d%%; mask seating, wafer alignment and wafer clamp together %d%%" % (f3["mask_seating_share_percent"], f3["four_largest_share_percent"]))
    RES["finding3"] = f3
    # ------------------------------------------------------------------ finding 8: the share inside a wafer
    print("FINDING 8 - the share of the per-lot frame-temperature bound counted inside one wafer (carried: a fifth)")
    f8 = {}
    for sh, ref in ((0.5, 32.7), (0.8, 25.1), (0.9, 22.2), (1.0, 19.2)):
        v = mc(frame(ROWS, sh / 0.2)); chk("share %.1f: to spare under 1.4 nm, percent" % sh, spare(v, ONE), ref, 0.06); f8["%.1f" % sh] = [round(v, 3), round(spare(v, ONE), 1)]
    v = chk("the image reading at 0.3 nm, not 0.045", mc(scale(ROWS, 0.3 / 0.0447, lambda c, k, one, s, row: c == "per-wafer reading")), 0.972); f8["reading_0.3nm"] = [round(v, 3), round(spare(v, ONE), 1)]
    RES["finding8"] = f8
    # ------------------------------------------------------------------ finding 9: the tables' row is the assumed noise
    print("FINDING 9 - the tables' row scaled with the stage model's assumed noise (the referee ran the model; here the row is scaled)")
    g = T17["group"]; drift = math.sqrt(g["along_drift"] ** 2 - g["along"] ** 2); f9 = dict(noise_part=g["along"], drift_part=round(drift, 3))
    for f, ref in ((2, 0.956), (4, 1.183)):
        row = math.hypot(f * g["along"], drift); v = chk("noise x %d: total along the scan" % f, mc(scale(ROWS, row / g["along_drift"], lambda c, k, one, s, r_: c == "the scan")), ref); f9["x%d" % f] = [round(row, 3), round(v, 3), round(spare(v, ONE), 1)]
    RES["finding9"] = f9
    # ------------------------------------------------------------------ finding 13: the four allowances tightened in chain 4 run 4, restored
    print("FINDING 13 - mask height 11 -> 16 nm, mirror drift and wafer alignment 0.20 -> 0.28, frame 0.10 -> 0.15 (as before chain 4 run 4)")
    def restored(L):
        L = scale(L, 16 / 11.0, lambda c, k, one, s, row: row.startswith("mask height")); L = scale(L, 1.4, lambda c, k, one, s, row: c in ("mirror sensors", "mirror servo", "wafer alignment") or row.startswith("mirror mounts"))
        return scale(L, 1.5, lambda c, k, one, s, row: row.startswith("frame drift"))
    a = chk("restored, with the image re-zeroed at every wafer", mc(restored(ROWS)), 1.073); b = chk("restored, re-zeroed once a lot", mc(restored(no_g24(ROWS))), 1.426, 0.04)
    RES["finding13"] = dict(restored=[round(a, 3), round(spare(a, ONE), 1)], restored_once_a_lot=[round(b, 3), round(spare(b, ONE), 1)])
    # ------------------------------------------------------------------ findings 1 and 2: the pair of layers
    print("FINDINGS 1 and 2 - the pair of layers a chip uses, against 2.5 nm (U10), 2.0 nm (U9: table or machine differs) and 1.9 nm (the article's next line)")
    pb = B15["pair_basis"]; pair = lambda ch, fx: math.sqrt(ch ** 2 + fx ** 2 + pb["two_masks_at_wafer"] ** 2)
    f1 = {}
    for ax, ch, fx, refs in (("along", pb["changing_along"], pb["fixed_lin"], (1.575, 1.733)), ("across", pb["changing_across"], pb["fixed_across"], (1.640, 1.782))):
        p = [pair(ch, x) for x in fx]; chk("pair %s the scan, low" % ax, p[0], refs[0], 0.005); chk("pair %s the scan, high" % ax, p[1], refs[1], 0.005)
        f1[ax] = dict(pair=[round(x, 3) for x in p], **{"spare_%.1f" % t: [round(spare(x, t), 1) for x in p] for t in (PRODUCT, OTHER, NEXT)})
    chk("along, high end, to spare under 2.0 nm, percent", f1["along"]["spare_2.0"][1], 13.3, 0.02); chk("across, high end, to spare under 1.9 nm, percent", f1["across"]["spare_1.9"][1], 6.2, 0.05)
    f1["keeps_a_fifth_under_2.0"] = bool(max(f1["along"]["pair"][1], f1["across"]["pair"][1]) <= 0.8 * OTHER); f1["keeps_a_fifth_under_2.5"] = bool(max(f1["along"]["pair"][1], f1["across"]["pair"][1]) <= 0.8 * PRODUCT)
    RES["finding1"] = f1
    f2 = {}
    for name, keys, refs in (("nine marks", ("from_marks_nine",), (1.999, 2.285)), ("two ends", ("from_marks_ends",), (2.162, 2.437))):
        fx = sorted(3 * MK[k][keys[0]] for k in ("f2", "f3")); p = [pair(pb["changing_along"], x) for x in fx]
        chk("pair placed from plain marks, %s, low" % name, p[0], refs[0], 0.005); chk("pair placed from plain marks, %s, high" % name, p[1], refs[1], 0.005)
        f2[name] = dict(fixed=[round(x, 2) for x in fx], pair=[round(x, 3) for x in p], **{"spare_%.1f" % t: [round(spare(x, t), 1) for x in p] for t in (PRODUCT, OTHER)})
    f2["marks_get_wrong"] = [round(math.sqrt(f2["nine marks"]["fixed"][0] ** 2 - pb["fixed_lin"][0] ** 2), 2), round(math.sqrt(f2["nine marks"]["fixed"][1] ** 2 - pb["fixed_lin"][1] ** 2), 2)]
    f2["keeps_a_fifth_under_2.5"] = bool(f2["two ends"]["pair"][1] <= 0.8 * PRODUCT)
    RES["finding2"] = f2
    # ------------------------------------------------------------------ finding 4: light
    print("FINDING 4 - the watts 130 wafers an hour needs, with every per-wafer cost the claim counts (ceiling 1.56 W)")
    SCAN, STRIP, DOSE, FIELDS, STEP, EXCH, CEIL = 0.03696, 0.026, 200.0, 96, 0.098, 4.0, 1.56
    def watts(cost): t = (3600 / 130.0 - EXCH - cost) / FIELDS - STEP; return SCAN / t * DOSE * STRIP
    def wph(P, cost): return 3600 / (FIELDS * (SCAN / (P / (DOSE * STRIP)) + STEP) + EXCH + cost)
    READ = (0.16, 0.84); CAL = T17["rule"]["calibration_s"] / T17["rule"]["lot"]; PLATE = B15["per_wafer"]["extra_read_s"]; SLOT = 3600 / 130.0 / T17["rule"]["lot"]
    f4 = dict(calibration_s_per_wafer=CAL, plate_s=PLATE, idle_slot_s=round(SLOT, 3), cases={})
    for name, extra, refs in (("readings only", 0.0, (1.306, 1.372)), ("with the calibration and the plate reading", CAL + PLATE, (1.335, 1.404)), ("and one slot idling a lot", CAL + PLATE + SLOT, (1.451, 1.533))):
        w = [watts(c + extra) for c in READ]; chk("watts for 130, %s, low" % name, w[0], refs[0], 0.005); chk("watts for 130, %s, high" % name, w[1], refs[1], 0.005)
        f4["cases"][name] = dict(watts=[round(x, 3) for x in w], ceiling_over_need_percent=[round(100 * (CEIL / x - 1), 1) for x in w][::-1], of_the_ceiling_percent=[round(spare(x, CEIL), 1) for x in w][::-1],
                                 wph_design=[round(wph(1.30, c + extra), 1) for c in READ][::-1], wph_ceiling=[round(wph(CEIL, c + extra), 1) for c in READ][::-1])
    c2 = f4["cases"]["with the calibration and the plate reading"]; chk("with every cost: of the ceiling, low, percent", c2["of_the_ceiling_percent"][0], 10.0, 0.03); chk("with every cost: of the ceiling, high, percent", c2["of_the_ceiling_percent"][1], 14.4, 0.03)
    f4["reserve_of_source_percent"] = round(100 * (360 - 300) / 360.0, 1); f4["reserve_over_used_percent"] = round(100 * (360 / 300.0 - 1), 1); chk("reserve as a share of the source, percent", f4["reserve_of_source_percent"], 16.7, 0.005)
    f4["claimed_margin"] = [13.6, 19.3]; f4["below_130_at_design_level"] = bool(max(c2["wph_design"]) < 130)
    RES["finding4"] = f4
    # ------------------------------------------------------------------ finding 12: the wavefront's room
    print("FINDING 12 - the room left in the wavefront budget (0.30 nm, a fifth to spare = 0.24 nm)")
    wf = C15["wavefront"]; room = math.sqrt(0.24 ** 2 - wf ** 2); sub = lambda s: math.sqrt(wf ** 2 - 24 * 0.035 ** 2 + 24 * s ** 2)       # six substrates, each seen twice by the wave: the row is 2 sqrt(6) times the figure
    lo, hi = 0.035, 0.05
    for _ in range(40):
        mid = 0.5 * (lo + hi); lo, hi = (mid, hi) if sub(mid) < 0.24 else (lo, mid)
    chk("room for one more row, nm", room, 0.043, 0.05); chk("substrate figure at which the fifth is lost, nm", lo, 0.0361, 0.01); chk("to spare with substrates at 0.040 nm, percent", spare(sub(0.040), 0.30), 15.2, 0.03)
    RES["finding12"] = dict(total=wf, room_one_row=round(room, 3), substrate_losing_the_fifth=round(lo, 4), spare_at_0040=round(spare(sub(0.040), 0.30), 1), margin_nm=round(0.24 - wf, 4))
    # ------------------------------------------------------------------ findings 5, 6: counts by search
    print("FINDINGS 5 and 6 - counts by search in the current part of BLUEPRINT.md and in BUILD_TESTS.md")
    Bt = open(HERE + "/../BLUEPRINT.md", encoding="utf-8").read()
    cur = Bt[Bt.index("## The requirement: what a useful 17 nm machine must do"):Bt.index("## History")]; BT = open(HERE + "/../BUILD_TESTS.md", encoding="utf-8").read()      # the sections kept AS REFEREED
    stale = ("mass condition", "strict", "proposed", "1.165-1.166", "1.166", "held to 0.01%", "926 Hz", "126.5-129.6", "0.23 of an allowed", "QUEUE 7", "v1.2 has not been reviewed", "138.0")
    f6 = dict(strings={s: [bool(cur.count(s)), bool(BT.count(s))] for s in stale}); f6["strings_present"] = sum(1 for s in stale if cur.count(s) + BT.count(s) > 0); f6["strings_searched"] = len(stale)      # present or not: the counts move when the proposal table gains a column
    for s in stale: print("   %-28s current part %2d   BUILD_TESTS.md %2d" % (s, cur.count(s), BT.count(s)))
    scale_row = [r for r in ROWS if r[0] == "scale between measurements"][0][2][1]; ceil_best = B15["per_wafer"]["wph"]["20/reserve"]["best"][0]; ceil_idle = B15["per_wafer"]["wph"]["20/reserve"]["idle_slot"][0]
    m26 = re.search(r"scale between[^|]*?(?:<=|at most|within)\s*(0\.\d+) nm", BT); f6["marks"] = dict(bt26_mark=0.09, budget_row=round(scale_row, 3), bt26_fails_design=bool(scale_row > 0.09 and "0.09 nm" in BT),
        bt20_mark=138.0, ceiling_best=ceil_best, ceiling_idle=ceil_idle, bt20_fails_design=bool(ceil_best < 138.0 and "138.0" in BT), bt21_mark=1.05, requirement=ONE, bt21_not_the_requirement=bool("1.05 nm" in BT))
    ok &= f6["marks"]["bt26_fails_design"] and f6["marks"]["bt20_fails_design"] and f6["marks"]["bt21_not_the_requirement"] and f6["strings_present"] == len(stale)
    print("   three pass marks against the design's own figures: BT-26 0.09 nm vs budget row %.3f; BT-20 138.0 vs ceiling %.1f (%.1f with a slot idling); BT-21 1.05 nm vs the requirement %.1f" % (scale_row, ceil_best, ceil_idle, ONE))
    f6["contradictions_listed_by_referee"] = 22; RES["finding6"] = f6
    more = (("the sensor that reads each mask's light zone by zone", "zone by zone"), ("contamination and the life of the optics", "ontamination"))
    pk = cur[cur.index("<!-- PACKAGES15 BEGIN"):cur.index("<!-- PACKAGES15 END")]; listed = len([l for l in pk.split("\n") if l.startswith("| ") and not l.startswith("| Work package") and not l.startswith("|---")])
    f5 = dict(listed=listed, also_needed=[dict(what=w, in_current_part=bool(k in cur), in_work_packages=bool(any(l.startswith("| ") and k in l.split("|")[1] for l in pk.split("\n")))) for w, k in more]); f5["named_by_referee_not_counted"] = ["the alignment sensor reading the plate's mark to 0.05 nm", "the mechanism and time for changing pole settings", "lot handling that returns a wafer to its table"]; f5["at_least"] = listed + sum(1 for x in f5["also_needed"] if x["in_current_part"] and not x["in_work_packages"])
    print("   work packages listed: %d; also needed by the claim and not among them: %s -> at least %d" % (listed, ", ".join(x["what"] for x in f5["also_needed"] if not x["in_work_packages"]), f5["at_least"]))
    RES["finding5"] = f5
    RES["finding16"] = dict(idle_slot_s=round(SLOT, 3))
    RES["checker"] = dict(referee_caught=30, referee_tried=60, build_test_marks_caught=3, build_test_marks_tried=10, requirement_caught=0, requirement_tried=7, rerun="the referee's own script, run by the drafter on a copy: see the ledger note of E49")
    RES["against_referee"] = AG; RES["validation_ok"] = bool(ok)
    RES["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest()
    json.dump(RES, open(HERE + "/tenth17.results.json", "w"), indent=1, sort_keys=True)
    print("\n%d figures compared with the referee's own: %d agree.  VALIDATION %s" % (len(AG), sum(1 for v in AG.values() if v["agrees"]), "ALL PASS" if ok else "FAILED"))
    return 0 if ok else 1
if __name__ == "__main__": sys.exit(main())
