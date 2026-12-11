#!/usr/bin/env python3
"""Chapter 2, chain 9 run 7 (ledger G31, E57): THE CLAIM OF VERSION 1.6, ITS DESIGN POINT, ITS BUDGETS, ITS WORK PACKAGES, ITS
ACCEPTANCE SCORES AND ITS ANSWERS TO THE TENTH REFEREE'S LIST, ASSEMBLED FROM RESULTS FILES.

No model is edited and no new physics is computed. The script reads what the models last wrote (rows17, light17, packages17,
sourced17, placed17, across17, tables17, budget15, two17, layer17, contact17) and the budget tables held as data (budgets17.py),
and writes blocks of text that BLUEPRINT.md carries between markers - the status, the requirement's prose, the claim, the judgements, the answers to the tenth referee's list, the
acceptance scores, the design point, the budgets, the 34 overlay rows and the twelve work packages. blueprint/consistency.py rebuilds each block and fails if
BLUEPRINT.md differs, so a figure of the claim cannot be changed by hand.

What it does compute, once, in main() (about a minute), and stores in claim16.results.json:
 1. THE 34 ROWS of the overlay budget as read at the ceiling. rows17.py scores them but does not write them out, so they are
    rebuilt here by the same calls (light17.wafer_at, light17.mirrors_at, light17.rows_at, sourced17.reading) and the same
    three changes (the mask's height mapped, 100 ppm of force on the fine stage, the three rows the budget lacked). CHECK: their
    total by sourced17.total is rows17.py's own (0.917 / 0.782 nm alike, 1.056 / 0.890 nm unlike) and the count is 34 with 17
    allowances.
 2. THE WAVEFRONT ROWS at the ceiling, as light17.wavefront adds them. CHECK: the total is light17.py's.
 3. THE OTHER WAFER TABLE at the ceiling: the like-on-like figure with the errors fixed to a table (0.316 nm, budget15.py)
    added in quadrature. CHECK: the same sum reproduces sourced17.py's own other-table figure from its like-on-like figure.
 4. A LAYER AT 30 OR 50 mJ/cm2 AT THE CEILING: light17.wph at the power that gives the same scan speed. CHECK: at 1.56 W with
    the readings only it reproduces layer17.py's figures.
The block functions read these from claim16.results.json and never run a model. Run: python3 claim16.py"""
import sys, os, json, math, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import budgets17 as BU
def _r(p): return json.load(open(HERE + "/../" + p))
def spare(v, t): return 100.0 * (t - v) / t
ONE, TWO, NEXT, FIFTH = 1.4, 2.0, 1.9, 20.0
FACTOR = {"noise": math.sqrt(2), "bound": 2.0, "one-sided": 1.0, "repeats": 0.0}
SAY = {"two": "modelled as the difference between two layers", "noise": "new at every exposure: x 1.41", "bound": "a state held inside a bound, unrelated in the two layers: x 2",
       "one-sided": "one sign for one mask: x 1", "repeats": "the same in both layers under the rule: 0 (counted whole for unlike layers)"}
STATUS = {"ALLOWANCE": "PICKED VALUE", "COMPUTED": "computed", "SIMULATED": "simulated", "SOURCED": "published figure", "MODEL": "model on a published figure", "NOISE": "assumed noise through a simulated loop"}
# row names of budget15.py that state a figure of version 1.5: each is renamed for the figure the row now carries
RENAME = (("the two tables, gain re-identified", "the two tables: gain re-identified before each lot, 100 ppm of drift inside it, 100 ppm of force on the fine stage varying with position"),
          ("mask height", "mask height: what each blank's flatness map, written out, leaves (%.1f nm at the mask; %.0f nm unmapped)"),
          ("alignment sensor and mark quality", "wafer alignment: 1 nm (3 sigma) a mark, 60 marks a wafer, three parameters an axis"),
          ("each mask's light known zone by zone", "each mask's light known zone by zone, computed for 0.69%% at the ceiling's load (the requirement is now %.2f%%)"),
          ("what the mask's temperature model leaves", "what the mask's temperature model leaves (it must take out %.0f%% of the heating at the ceiling)"))

def data():
    D = dict(RW=_r("budget/rows17.results.json"), LT=_r("budget/light17.results.json"), PK=_r("budget/packages17.results.json"), SO=_r("budget/sourced17.results.json"), PL=_r("budget/placed17.results.json"),
             AX=_r("imaging/across17.results.json"), T=_r("budget/tables17.results.json"), B=_r("budget/budget15.results.json"), TW=_r("heat/two17.results.json"), LY=_r("budget/layer17.results.json"), CN=_r("imaging/contact17.results.json"))
    p = HERE + "/claim16.results.json"; D["C"] = json.load(open(p)) if os.path.exists(p) else None
    return D

# ------------------------------------------------------------------------------------------ what main() computes once
def rebuild(D):
    import rows17 as RW                      # imports light17, sourced17, budget15; nothing is run on import
    LT, SO, B15 = RW.LT, RW.SO, RW.B15; R, S17, L17 = D["RW"], D["SO"], D["LT"]; v, level = R["ceiling"]["speed"], R["ceiling"]["level"]; ok = True
    Wh = LT.wafer_at(v, B15.MISMATCH); S7, M = LT.mirrors_at(level); tab = dict(along_drift=R["tables_row"]["at_ceiling"])
    k6 = math.tan(math.radians(RW.ANGLE_SRC)) / 4.0; nc = 0.5 * math.hypot(RW.FRONT_NC / k6, RW.BACK_NC / k6); f_mask = nc / S17["mask_height"]["used_nm"]; ratio = R["ripple"]["%g" % RW.RIPPLE_DESIGN]["ratio_drift"]
    e1 = L17["tables"]["new"]["wafer"]["one"]; yaw = RW.HALF_FIELD * math.sqrt(2) * e1 / RW.BASELINE; tilt = RW.ABBE_ARM * math.sqrt(2) * RW.VERTICAL / RW.BASELINE; fs = RW.FRAME_PPB * 1e-9 * RW.FRAME_MK * 1e-3 * RW.WAFER_R * 1e9
    def rows(unlike):
        out = []
        for r in SO.reading(LT.rows_at(Wh, M, S7, level, tab, B15.MISMATCH, unlike), "read"):
            q = dict(r)
            if r["row"].startswith("mask height"): q["one"] = [f_mask * x for x in r["one"]]; q["status"] = "SOURCED"; q["ledger"] = "U21"
            if r["kind"] == "two": q["one"] = [ratio * r["one"][0], r["one"][1]]; q["status"] = "NOISE"; q["ledger"] = "E46, E54"
            out.append(q)
        return out + [dict(cause="table attitude", row="table yaw: the field's half-width times the angle two sensors %.1f m apart resolve" % RW.BASELINE, kind="noise", one=[yaw, 0.0], status="COMPUTED", ledger="E54"),
                      dict(cause="table attitude", row="table tilt through an Abbe arm of %.1f mm" % (1e3 * RW.ABBE_ARM), kind="noise", one=[tilt, tilt], status="ALLOWANCE", ledger="E54"),
                      dict(cause="frame temperature", row="the frame's scale across the wafer between alignments", kind="bound", one=[fs, fs], status="COMPUTED", ledger="E54")]
    like, un = rows(False), rows(True); tl = [round(SO.total(like, i), 3) for i in (0, 1)]; tu = [round(SO.total(un, i), 3) for i in (0, 1)]; fin = R["final"]
    t = tl == fin["like"] and tu == fin["unlike"]; ok &= t
    print("1. the 34 rows rebuilt: alike %.3f / %.3f nm, unlike %.3f / %.3f nm (rows17.py: %.3f / %.3f and %.3f / %.3f) -> %s" % (*tl, *tu, *fin["like"], *fin["unlike"], "PASS" if t else "FAIL"))
    names = {a: b for a, b in RENAME}; fmt = {"mask height": (R["mask"]["mapped_nm"], R["mask"]["unmapped_nm"]), "each mask's light known zone by zone": (L17["mirrors"]["new"]["know_linear_percent"],), "what the mask's temperature model leaves": (L17["mask"]["correction_new_percent"],)}
    out = []; used = set()
    for q in like:
        name = q["row"]
        for a in names:
            if name.startswith(a): name = names[a] % fmt[a] if a in fmt else names[a]; used.add(a)
        u = [x for x in un if x["row"] == q["row"]]; one_u = u[0]["one"] if u else q["one"]
        two = [q["one"][i] if q["kind"] == "two" else FACTOR[q["kind"]] * q["one"][i] for i in (0, 1)]
        out.append(dict(cause=q["cause"], row=name, kind=q["kind"], status=q["status"], ledger=q["ledger"], one=[round(x, 4) for x in q["one"]], two=[round(x, 4) for x in two]))
    t = len(used) == len(RENAME) and len(out) == R["counts"]["rows"] and sum(1 for q in out if q["status"] == "ALLOWANCE") == R["counts"]["allowances"]; ok &= t
    print("2. %d rows, %d of them picked values (rows17.py: %d and %d); every renamed row was found -> %s" % (len(out), sum(1 for q in out if q["status"] == "ALLOWANCE"), R["counts"]["rows"], R["counts"]["allowances"], "PASS" if t else "FAIL"))
    wf_rows = [list(r) for r in BU.WAVEFRONT] + [["Error left in each mirror's zero-expansion temperature after its trim (H13)", 0.035], ["All heater powers wrong together by 0.5% (H18, at the ceiling H19)", M["reference"]["wf"]],
                                               ["The heater pattern displaced on the mirrors, along and across the scan (H18)", math.hypot(M["position"]["along"]["wavefront_nm"], M["position"]["across"]["wavefront_nm"])]]
    wf = BU.rss([tuple(r) for r in wf_rows]); t = abs(wf - L17["mirrors"]["new"]["wavefront"]) < 6e-5; ok &= t
    print("3. the wavefront rows at the ceiling add to %.4f nm (light17.py: %.4f) -> %s" % (wf, L17["mirrors"]["new"]["wavefront"], "PASS" if t else "FAIL"))
    fx = D["B"]["fixed_to_table"]["two_tables"]; s2 = S17["like"]["read"]["per_wafer"]["along"]; t = abs(math.hypot(s2, fx) - S17["other_table"]["along"]) < 0.0015; ok &= t; other = [math.hypot(x, fx) for x in tl]
    print("4. the other wafer table: quadrature reproduces sourced17.py's own (%.3f against %.3f); at the ceiling %.3f / %.3f nm -> %s" % (math.hypot(s2, fx), S17["other_table"]["along"], *other, "PASS" if t else "FAIL"))
    c = L17["cost_s"]; rd = sorted(c["readings"], reverse=True); ev = c["calibration"] + c["plate"]; W = R["ceiling"]["W"]; ly = D["LY"]["measure"]["wph"]; me = D["LY"]["measure"]
    old = {d: [round(LT.wph(1.56 * 20.0 / d, x), 1) for x in (me["worst_s"], me["best_s"])] for d in (30, 50)}; t = all(old[d] == ly["%d/reserve" % d]["wph"] for d in (30, 50)); ok &= t
    dose = {str(d): dict(well=[round(LT.wph(W * 20.0 / d, x + ev), 1) for x in rd], idle=[round(LT.wph(W * 20.0 / d, x + ev + c["idle_slot"]), 1) for x in rd]) for d in (20, 30, 50)}
    t2 = dose["20"]["well"] == L17["new"]["cases"]["every reading, the calibration and the plate reading; lots falling well"]["wph_at_ceiling"]; ok &= t2
    print("5. a layer at 30 / 50 mJ/cm2: the equivalent-power route gives layer17.py's figures at 1.56 W (%s, %s) -> %s; at 20 mJ/cm2 it gives light17.py's ceiling figure -> %s" % (old[30], old[50], "PASS" if t else "FAIL", "PASS" if t2 else "FAIL"))
    kinds = {}
    for q in out: kinds[q["status"]] = kinds.get(q["status"], 0) + 1
    return dict(validation_ok=bool(ok), rows=out, totals=dict(like=tl, unlike=tu), counts=dict(rows=len(out), by_status=kinds), wavefront_rows=[[r[0], round(r[1], 4)] for r in wf_rows], wavefront=round(wf, 4), wavefront_spare=round(spare(wf, BU.WAVEFRONT_TARGET), 1),
                wavefront_room=round((1 - FIFTH / 100) * BU.WAVEFRONT_TARGET - wf, 4), other_table=dict(along=round(other[0], 3), across=round(other[1], 3), fixed=fx, spare=[round(spare(x, TWO), 1) for x in other]), dose_layers=dose,
                focus=round(BU.rss(BU.FOCUS), 1), linewidth=D["LT"]["linewidth"]["new"], mask_row=dict(carried=[q["one"][0] for q in out if q["row"].startswith("mask height")][0], geometric=R["mask"]["mapped_row"]))

# ------------------------------------------------------------------------------------------ shared pieces
def _k(D):
    R, L, P, C = D["RW"], D["LT"], D["PK"], D["C"]; f = R["final"]; n = L["new"]; cs = n["cases"]; well = cs["every reading, the calibration and the plate reading; lots falling well"]; worst = cs["the same, and one table slot idling a lot (the worst listed case)"]
    rc = P["reading"]["cases"]; wc = P["writer"]["cases"]; dbl = R["steps"][4]
    return dict(R=R, L=L, P=P, C=C, f=f, n=n, well=well, worst=worst, D_al=f["pair_along"]["D"], E_al=f["pair_along"]["E"], A_al=f["pair_along"]["A"], D_ax=f["pair_across"]["D"], E_ax=f["pair_across"]["E"],
                rd=P["reading"], r43=rc["the reported figure as it stands"], r10=rc["the reported figure if it is what averaging ten wafers leaves (x 3.16 for one)"], w25=wc["a writer of 2025"], w2g=wc["the second-generation multi-beam writer"], wr=P["writer"],
                dbl=dbl, nomap=R["without_mask_map"], lg=P["light"], ds=P["dose"], m=L["mirrors"]["new"], cnt=P["counts"])
def _tests():
    sys.path.insert(0, HERE + "/.."); import build_tests as BT
    return len(BT.BT), sum(1 for v in BT.INSTR.values() if v[0] == "WALL"), len(BT.WALLS)

# ------------------------------------------------------------------------------------------ CLAIM16
def claims(D=None):
    D = data() if D is None else D; k = _k(D); R, L, P, C, f, n = k["R"], k["L"], k["P"], k["C"], k["f"], k["n"]; im = BU.IMAGE; q = D["CN"]["settings"]["four poles on the diagonals, radius 0.18"]; il = P["illuminator"]; nt, nw, nwalls = _tests()
    m = k["m"]; lg, ds = k["lg"], k["ds"]; ot = C["other_table"]; dl = C["dose_layers"]; cnt = k["cnt"]; S = D["SO"]["as_tested"]["read"]["per_wafer"]; rated = L["dose"]["rated"]["speed"]
    return [
     ("machine", "**The machine.** Six mirrors at a numerical aperture of 0.25, the mask lit at 3.86 degrees, a lit strip of 26 x 1 mm. A layer at 20 mJ/cm2 is scanned at %.3f-%.3f m/s for the rated 130 wafers an hour, and at up to %.3f m/s when the wafer receives the ceiling of %.3f W. Two illumination settings: two poles for 17 nm lines and spaces (%.1f%% of the pupil), four poles on the diagonals for contacts at a pitch of 54 nm (%.1f%%)."
      % (*rated, n["speed"], n["ceiling_W"], 100 * il["fill_two"], 100 * il["fill_four"])),
     ("image", "**The image.** 17 nm lines are expected at a steepness of %.2f in focus and at least %.1f over %d nm of focus with every allowance on, at %d%% flare and a resist blur of %d nm or less (E21, E22). Contacts under their four poles: %.2f in focus and %.2f with the same flare and blur at 70 nm of defocus, from a thin-mask model (E37). Nothing in the image models has changed since version 1.4."
      % (im["in_focus"], im["bar"], im["range_p5"], round(100 * im["flare"]), im["blur"], q["in_focus"][0], q["allowances_70nm"][0])),
     ("alike", "**Two layers printed alike, on one machine and one wafer table (requirement U9: 1.4 nm).** Expected within %.3f nm of each other along the scan and %.3f nm across it (%+.1f%% and %+.1f%% to spare; the size 99.73%% of drawn pairs stay inside), as an ALLOCATION and not a closed budget: %d of the budget's %d rows are values the drafter picked, each now a requirement on a subsystem with a build test (E54, G27, G29)."
      % (*f["like"], *f["spare_like"], R["counts"]["allowances"], R["counts"]["rows"])),
     ("alike_conditions", "That figure holds only if: both layers are exposed on the same wafer table with the same field layout and starting corner; with the same mask, or masks of equal light, at the same dose; each table's gain is re-identified before each lot and drifts no more than 100 ppm inside it; the fine stages see no more than %.0f ppm of force that varies with position; each mask blank's flatness map is written out, leaving %.1f nm of height; the wafer is aligned on %d marks; and the image is read through the optics at every wafer and used as the position reference - by a sensor nothing read for this dossier shows to exist at the size carried (%.3f nm a reading), on one plate."
      % (R["tables_row"]["design_ppm"], R["mask"]["mapped_nm"], L["marks"]["marks"], k["rd"]["design"][0])),
     ("alike_beside", "Beside it, the figures it must not be quoted without. With the image re-zeroed once a lot instead of at every wafer: %.3f nm (%+.1f%%: not a fifth). With the tables' row doubled, since nothing read anchors the sensor noise it is computed from: %.3f nm (%+.1f%%: not a fifth). With the reading at every wafer no better than the one figure published for a sensor of its kind, %.2f nm: %.3f nm (%+.1f%%); and if that figure is what averaging ten wafers leaves, %.3f nm: OUTSIDE 1.4 nm. Scored as the maker's own test is run, lot by lot (computed at the state of run 2, before the mask map): %.3f nm in the median lot, %.3f nm in nine lots of ten, %.3f nm for three lots in a row."
      % (f["once_a_lot"], f["spare_once_a_lot"], k["dbl"]["like"][0], k["dbl"]["spare_like"][0], k["rd"]["reported"], k["r43"]["like"][0], k["r43"]["spare_like"][0], k["r10"]["like"][0], S["median_lot"], S["nine_lots_in_ten"], S["three_lots_at_nine_in_ten"])),
     ("other_table", "**The other wafer table (requirement U9: 2.0 nm).** With the errors fixed to a table allowed for (%.3f nm, two picked values): %.3f nm along the scan and %.3f nm across it (%+.1f%% and %+.1f%%), the like-on-like figure and that allowance added in quadrature (E57). Between two machines nothing is claimed in this version."
      % (ot["fixed"], ot["along"], ot["across"], *ot["spare"])),
     ("pair", "**The pair of layers a chip uses (requirement U13: 2.0 nm as a machine figure on the device patterns, with 1.9 nm printed beside it).** Fine lines over contacts at a pitch of 54 nm, each layer under its own illumination setting: %.3f-%.3f nm along the scan and %.3f-%.3f nm across it (%+.1f%% to %+.1f%% and %+.1f%% to %+.1f%% under 2.0 nm; %+.1f%% to %+.1f%% along the scan under 1.9 nm, so not a fifth throughout) is EXPECTED, as an ALLOCATION and not a closed budget, and only if every one of the following holds."
      % (*k["D_al"]["pair"], *k["D_ax"]["pair"], *k["D_al"]["spare"], *k["D_ax"]["spare"], *k["D_al"]["spare_next"])),
     ("pair_conditions", "(1) Each layer is placed from its alignment marks, and what marks get wrong (%.2f-%.2f nm) is measured once for each machine and pair of settings on device patterns after etch, at 17 or more places of the arc and in both directions, to %.1f-%.1f nm, which is counted as an offset. (2) The profile so measured is written into one mask of the pair, so the masks of a critical pair are made for one machine; the writer places patterns to %.2f nm or better at the mask (%.2f nm is reported for a writer of 2025; at %.1f nm the pair is %.3f-%.3f nm and the fifth is lost). (3) Each mask blank's flatness map is written out (without it, %.3f-%.3f nm even with the profile taken at 17 places: no fifth). (4) The fine stages see no more than %.0f ppm of force that varies with position. (5) The image is read through the optics at every wafer by a sensor that repeats to %.3f nm or better: the one figure found is %.2f nm, on another kind of machine, and at that figure the pair is %.3f-%.3f nm, with no fifth - a WALL. (6) The %d picked rows of the budget are met. (7) The tables' noise is what the model assumes: with that row doubled the pair is %.3f-%.3f nm and the fifth is lost."
      % (*D["PL"]["marks_get_wrong"], *D["PL"]["sem_as_offset"], k["wr"]["largest_for_the_pair_nm_at_mask"], k["wr"]["now_nm"], k["wr"]["then_nm"], *k["w2g"]["along_D"], *k["nomap"]["along_E"], R["tables_row"]["design_ppm"], k["rd"]["largest_for_the_pair_nm"], k["rd"]["reported"], *k["r43"]["along_D"], R["counts"]["allowances"], *k["dbl"]["pair_along"]["D"]["pair"])),
     ("pair_beside", "Beside it: placed from plain marks with nothing measured on the device, as the design stood at the tenth review, the pair is expected at %.3f-%.3f nm along the scan: OUTSIDE 2.0 nm. With the profile taken as measured at 17 places instead of fitted to a curve of order 8: %.3f-%.3f nm along the scan and %.3f-%.3f nm across it, for which a fifth is also expected under 1.9 nm (%+.1f%% at the least), on the same conditions."
      % (*k["A_al"]["pair"], *k["E_al"]["pair"], *k["E_ax"]["pair"], k["E_al"]["spare_next"][0])),
     ("throughput", "**Wafers per hour.** The author's 130 is a rating for a layer at 20 mJ/cm2 (U13). With the exchange, every reading, the plate reading and the calibration counted, that rating needs %.3f-%.3f W at the wafer if lots fall well and %.3f-%.3f W if one table slot idles in a lot, the worst case listed. At the old design level of 1.30 W the machine makes %.1f-%.1f wafers an hour: BELOW the rating. At the ceiling of %.3f W it makes %.1f-%.1f, or %.1f-%.1f with a slot idling. A layer that needs 30 or 50 mJ/cm2 is reported with its own figure and is not held to 130: %.1f-%.1f or %.1f-%.1f wafers an hour at the ceiling (E57)."
      % (*k["well"]["watts"], *k["worst"]["watts"], *k["well"]["wph_at_design"], n["ceiling_W"], *k["well"]["wph_at_ceiling"], *k["worst"]["wph_at_ceiling"], *dl["30"]["well"], *dl["50"]["well"])),
     ("light", "**Light, counted one way: (allowed - needed) / allowed.** The source is asked for %d W in band at the doorway (G30); a fresh machine uses %d W of it for the ceiling of %.3f W at the wafer, and the rest is there so that the ceiling still holds when each of the %d reflecting surfaces has lost the 1%% of reflectivity its life allows. To that end of life the ceiling leaves %+.1f%% to %+.1f%% to spare in the worst listed case and %+.1f%% to %+.1f%% if lots fall well. It is a requirement on a bought-in source, on reported precedent, not a design; there is no separate reserve, so the illuminator may pass no less than %.1f%% where 66%% is allotted; with a %d W source the worst case would keep %+.1f%% to %+.1f%% at the end of life; and the claim is for a machine without a pellicle (a film passing 83%% twice would leave %.3f W)."
      % (lg["source_new"], lg["source_was"], lg["ceiling_fresh"], lg["reflections"], *k["worst"]["spare_percent"], *k["well"]["spare_percent"], k["worst"]["illuminator_floor_percent"], lg["source_was"], *lg["worst_at_end"], lg["pellicle"]["83%"]["ceiling"])),
     ("dose", "**Dose: OPEN.** At the ceiling a point of the wafer receives %d pulses. Averaging raw pulses is withdrawn: at the 3%% from pulse to pulse reported for sources of this kind it gives %.2f%% where %.1f%% is allowed. The budget is now a requirement on the source's own closed loop: %.2f%% (3 sigma) over the %.1f ms a point spends in the strip. The source's maker reports %.1f%% (validated at 40 W in 2013, over exposures of 2 seconds) to %.1f%% ('capable of', 2017): at the first the budget keeps %+.1f%%, at the second it is over (%.3f%%). Nothing read settles it."
      % (ds["pulses"], ds["open_loop_3sigma"], ds["allowed"], round(ds["source_may_be"], 2), ds["slit_ms"], *ds["reported"], ds["spares"][0], ds["totals"][1])),
     ("heat", "**Mirror heat.** Seven driven heater zones on each mirror hold it in one heat state for both settings: at the ceiling %.1f W carried over six mirrors, each zone steady to %.1f mW (%.2f%% at the tightest), each mask's light known zone by zone to %.2f%%, each mirror's zero-expansion temperature trimmed to %d mK, the heater pattern held to %d micrometres across the scan and %d along it on the first mirror, heat removed 15 mm under the surface (H19). These are requirements. There is no heater design, and nothing read gives a figure for a heater of this kind."
      % (m["carried_W"], m["zone_mW"], m["zone_percent"], m["know_linear_percent"], round(m["trim_mK"]), *m["heater_may_move_um"])),
     ("other_budgets", "**The other budgets, at the ceiling.** Wavefront %.4f of %.2f nm (%+.1f%%: inside its fifth by %.4f nm, so one more row of any size would lose it); focus %.0f of %d nm (%+.1f%%, only at 5%% flare and 3 nm of blur); line width %.3f of %.2f nm (%+.1f%%). Every row of the focus and line-width budgets is a picked value."
      % (C["wavefront"], BU.WAVEFRONT_TARGET, C["wavefront_spare"], C["wavefront_room"], C["focus"], im["range_p5"] // 2, spare(C["focus"], im["range_p5"] / 2), C["linewidth"], BU.LINEWIDTH_ALLOWED, spare(C["linewidth"], BU.LINEWIDTH_ALLOWED))),
     ("packages", "**What the claim rests on that has no design.** Of the %d things read one by one (E55, G30), %d have a first design by hand (the cooling under the first mirror; the fine stage's force), %d a published figure and no design, %d reported practice with no figure (the mirror heaters; knowing each mask's light), %d is an open range (dose) and %d is a wall (the reading at every wafer). So %d of the %d have no design."
      % (cnt["packages"], cnt["first_design"], cnt["sourced"], cnt["practice"], cnt["open_requirement"], cnt["wall"], cnt["packages"] - cnt["first_design"], cnt["packages"])),
     ("tests", "**Build tests.** %d, written from the same results as this claim; %d of them stop at one of %d measurements that nothing read for this dossier shows can be made (G15)." % (nt, nw, nwalls))]
NOT_CLAIMED = ["that anything here has been reviewed: no referee has read version 1.6, and the eleventh pass is the next step",
               "that any budget is closed: every figure above is an expectation from this dossier's own models, and the overlay budget is an allocation in which half the rows are picked values",
               "a design for the mirror heaters, for knowing each mask's light, for the sensor that reads the image at every wafer, for the vibration isolation, the illuminator, the vacuum that keeps the mirrors and the mask clean, the instrument that measures device patterns, or the changer of pole settings: each is a requirement, and the two first designs by hand (cooling, fine stage) are sketches with thin sourcing",
               "that the reading at every wafer can be made: the one published figure is some two and a half times too coarse for the pair of layers, and may be ten wafers' average",
               "a dose budget: it is a requirement on the source's loop that the published figures neither meet nor miss",
               "130 wafers an hour at the old design level of 1.30 W, or for a layer that needs more than 20 mJ/cm2",
               "overlay between two machines: not recomputed for this version (the last figure, version 1.5's, was 1.490-1.498 nm along the scan against 2.0 nm) and with no budget across the scan",
               "the pair of layers placed from marks alone, or without masks written for the machine: outside the requirement; nor the pair inside 1.4 nm, which no case computed reaches",
               "more than the two illumination settings, contacts on other pitches, other line widths printed in the same layer, or a machine with a pellicle",
               "that the build tests can be run: two thirds stop at a metrology wall",
               "that the maker's 1.4 nm is measured between layers printed alike: that is the drafter's reading; what was read says the maker's test prints a test mask's marks twice and reads them with the machine's own alignment sensor (U17), which supports the reading and does not prove it",
               "that this is ASML's design or budget, or that a machine built to it would compete: the first it is not, the second is the author's forecast to make"]
def claim_block(D=None):
    return "\n\n".join(t for _, t in claims(D)) + "\n\n**What version 1.6 does NOT claim:**\n\n" + "\n".join("- %s;" % t for t in NOT_CLAIMED[:-1]) + "\n- %s." % NOT_CLAIMED[-1]

# ------------------------------------------------------------------------------------------ DESIGN16
def design_table(D=None):
    D = data() if D is None else D; k = _k(D); R, L, P, C, f, n = k["R"], k["L"], k["P"], k["C"], k["f"], k["n"]; B, T = D["B"], D["T"]; rec = B["record"]; m, mo = L["mirrors"]["new"], L["mirrors"]["old"]; lg, ds, il, iso, co, fsd = k["lg"], k["ds"], P["illuminator"], P["isolation"], P["cooling"], P["fine_stage"]
    rp = R["ripple"]["%g" % (R["tables_row"]["design_ppm"] * 1e-6)]; t = T["tables"]; c = L["cost_s"]; mk = L["marks"]; old = L["old"]["cases"]; ow = old["every reading, the calibration and the plate reading; lots falling well"]; oi = old["the same, and one table slot idling a lot (the worst listed case)"]
    unc = [x for x in B["pair_cases"] if x["kind"] == "product" and "nothing corrected" in x["label"]][0]
    rows = [("Light and speed", "source %d W, of which a fresh machine uses %d W; ceiling %.3f W at the wafer at %.3f m/s; drive laser %.1f kW at the 2019 efficiency" % (lg["source_new"], lg["source_was"], n["ceiling_W"], n["speed"], lg["laser_kW"]), "source 360 W, 300 W used at a ceiling of 1.56 W; 0.30 m/s", "G28, G30"),
            ("Overlay requirement", "%.1f nm for layers printed alike on one machine and one wafer table; %.1f nm when the table or the machine differs, and for the pair of layers a chip uses as a machine figure, with %.1f nm beside it" % (ONE, TWO, NEXT), "the same first two; unlike layers against 2.5 of 3.5 nm on the finished wafer (U10, struck)", "U9, U13"),
            ("How a layer is placed", "from %d alignment marks read on the idle table (%.1f s of a %.1f s slot); what marks get wrong measured once per machine and pair of settings on device patterns after etch at 17 or more places, both directions; the profile written into one mask of the pair" % (mk["marks"], mk["all_s"], mk["slot_s"]), "fitted to the device patterns without an instrument or a rule for it", "G26, G27, E50"),
            ("Masks", "best flatness class; each blank's flatness map written out, %.1f nm of height left; written for the machine by a writer placing to %.2f nm or better at the mask" % (R["mask"]["mapped_nm"], k["wr"]["largest_for_the_pair_nm_at_mask"]), "height 11 nm, a picked value; any writer", "G27, G29, U21, U27"),
            ("The tables' gain and force", "gain re-identified before each lot, 100 ppm of drift allowed inside it; fine stage: no more than %.0f ppm of force varying with position (first design by hand: %.0f ppm); Abbe arm %.1f mm" % (R["tables_row"]["design_ppm"], fsd["total_ppm"], R["missing"]["abbe_arm_mm"]), "gain re-identified before each lot; force taken as exact", "G22, G29, G30"),
            ("One exposure, wafer table / mask table along the scan", "%.3f / %.3f nm at the mean plus three standard deviations, from assumed sensor noise" % (rp["wafer"]["one"], rp["mask"]["one"]), "%.3f / %.3f nm at 0.30 m/s" % (t["wafer"]["one"]["mean3"], t["mask"]["one"]["mean3"]), "E54"),
            ("The two tables between two layers, along / across", "%.3f / %.3f nm" % (R["tables_row"]["with_ripple"]["%g" % (R["tables_row"]["design_ppm"] * 1e-6)], R["tables_row"]["across"]), "%.3f / %.3f nm" % (T["group"]["along_drift"], T["group"]["across"]), "E54"),
            ("The rule for a critical pair of layers", "same wafer table, same field layout and starting corner; masks of the pair made for the machine; for the like-on-like figure the same mask or masks of equal light, at the same dose", "the same without the masks", "G22, G24, G26"),
            ("Position reference", "the image read through the optics at every wafer and the alignment sensor reading a mark on the same plate; the reading must repeat to %.3f nm for the pair (%.3f nm carried; %.2f nm is the one figure published)" % (k["rd"]["largest_for_the_pair_nm"], k["rd"]["design"][0], k["rd"]["reported"]), "the same, with no figure for what the reading must do", "G24, G30, U26"),
            ("Overlay, layers printed alike, along / across", "%.3f / %.3f nm; %d rows, %d of them picked values" % (*f["like"], R["counts"]["rows"], R["counts"]["allowances"]), "%.3f / %.3f nm; 31 rows, 18 of them picked values, four of them tightened earlier to pass" % (rec["along"], rec["across"]), "E54"),
            ("The pair of layers a chip uses, along the scan", "%.3f-%.3f nm against 2.0 nm, on the conditions of the claim; %.3f-%.3f nm placed from marks alone" % (*k["D_al"]["pair"], *k["A_al"]["pair"]), "%.3f-%.3f nm 'uncorrected', against 2.5 nm" % tuple(unc["along"]), "E54, U13"),
            ("Heater zones on each mirror", "seven, heat removed 15 mm down; %.1f W carried; each steady to %.1f mW; zone light known to %.2f%%; trim %d mK; pattern held to %d / %d micrometres on the first mirror" % (m["carried_W"], m["zone_mW"], m["know_linear_percent"], round(m["trim_mK"]), *m["heater_may_move_um"]),
             "%.1f W; %.1f mW; %.2f%%; %d mK; %d / %d micrometres" % (mo["carried_W"], mo["zone_mW"], mo["know_linear_percent"], round(mo["trim_mK"]), *mo["heater_may_move_um"]), "H17, H19"),
            ("Isolation from the floor", "mirror carriers resonant at %d Hz or above (%d Hz at the heaviest damping tried) with the air mounts' corner at %.1f Hz" % (iso["need_now"], iso["carriers_now"]["Q 3"], iso["corner_read"]), "%d Hz with a corner at %.1f Hz" % (iso["need_was"], iso["corner_was"]), "G30, U23"),
            ("Coolant in the first mirror", "%d channels of %.0f mm at %.1f l/min for %.1f W: rise %d mK, Reynolds number %d (a first design by hand)" % (co["channels"], co["channel_mm"], co["flow_l_min"], co["first_mirror_W"], co["rise_mK"], co["reynolds"]["16 channels"]), "8 or more channels at %.1f l/min (Reynolds number %d)" % (co["flow_on_file"], co["reynolds_on_file"]), "G30"),
            ("Illuminator", "the kind that changes setting by switching channels: %.0f%% allotted, an inference from the maker's slides; floor %.1f%%" % (100 * il["allocation"], k["worst"]["illuminator_floor_percent"]), "66% allotted with no source; floor 55.0%", "G30, U24"),
            ("Contamination and life", "each mirror may lose 1% of reflectivity over 30,000 hours; no more than 1 particle of 52 nm or larger added to the mask per 10,000 wafers; no pellicle", "no number", "G30, U28, U29"),
            ("Dose", "from the source's own closed loop: %.2f%% (3 sigma) over %.1f ms; %d pulses on a point at the ceiling" % (round(ds["source_may_be"], 2), ds["slit_ms"], ds["pulses"]), "167 raw pulses averaged at an assumed 1.5% from pulse to pulse", "G30, U30"),
            ("Costs at every wafer", "readings through the optics %.2f-%.2f s, the plate %.2f s, the calibration's share %.1f s; a table slot idling costs %.3f s" % (*sorted(c["readings"]), c["plate"], c["calibration"], c["idle_slot"]), "the same", "E53"),
            ("Wafers per hour at 20 mJ/cm2, at 1.30 W / at the ceiling", "%.1f-%.1f / %.1f-%.1f (lots falling well); %.1f-%.1f / %.1f-%.1f (a slot idling)" % (*k["well"]["wph_at_design"], *k["well"]["wph_at_ceiling"], *k["worst"]["wph_at_design"], *k["worst"]["wph_at_ceiling"]),
             "%.1f-%.1f / %.1f-%.1f; %.1f-%.1f / %.1f-%.1f" % (*ow["wph_at_design"], *ow["wph_at_ceiling"], *oi["wph_at_design"], *oi["wph_at_ceiling"]), "E53"),
            ("Light, (ceiling - needed) / ceiling", "%+.1f%% to %+.1f%% in the worst listed case, to the end of the mirrors' life" % tuple(k["worst"]["spare_percent"]), "%+.1f%% to %+.1f%% (%+.1f%% to %+.1f%% lots falling well); '13.6-19.3%%' was another convention and is withdrawn" % (*oi["spare_percent"], *ow["spare_percent"]), "E53, G30")]
    return "\n".join(["| What | Version 1.6 | Version 1.5 as the tenth referee read it | Ledger |", "|---|---|---|---|"] + ["| %s | %s | %s | %s |" % r for r in rows])

# ------------------------------------------------------------------------------------------ BUDGETS16 and OVERLAY16
EXP = "expected to keep a fifth, as an allocation, on the conditions of the claim"
def budgets_table(D=None):
    D = data() if D is None else D; k = _k(D); R, L, C, f, n = k["R"], k["L"], k["C"], k["f"], k["n"]; im = BU.IMAGE; ds = k["ds"]
    rows = [("Overlay, layers printed alike, along / across the scan", "%.3f / %.3f nm" % tuple(f["like"]), "%.1f nm" % ONE, "%+.1f%% / %+.1f%%" % tuple(f["spare_like"]), EXP + "; %d of %d rows are picked values" % (R["counts"]["allowances"], R["counts"]["rows"]), "E54"),
            ("Overlay, the pair of layers a chip uses, along / across the scan", "%.3f-%.3f / %.3f-%.3f nm" % (*k["D_al"]["pair"], *k["D_ax"]["pair"]), "%.1f nm" % TWO, "%+.1f%% to %+.1f%% / %+.1f%% to %+.1f%%" % (*k["D_al"]["spare"], *k["D_ax"]["spare"]), EXP + ", one of which is a metrology wall; not a fifth throughout under %.1f nm" % NEXT, "E54, U13"),
            ("Wavefront, %d rows" % len(C["wavefront_rows"]), "%.4f nm" % C["wavefront"], "%.2f nm" % BU.WAVEFRONT_TARGET, "%+.1f%%" % C["wavefront_spare"], "inside its fifth by %.4f nm; the substrate figure it rests on cannot yet be tested" % C["wavefront_room"], "E14, J8, H13, H19"),
            ("Focus, %d rows" % len(BU.FOCUS), "%.0f nm" % C["focus"], "%d nm, half the %d nm over which the image holds" % (im["range_p5"] // 2, im["range_p5"]), "%+.1f%%" % spare(C["focus"], im["range_p5"] / 2), "expected to keep a fifth, only at 5% flare and 3 nm of blur; every row a picked value", "E14, E22"),
            ("Line width, %d rows" % len(BU.LINEWIDTH), "%.3f nm" % C["linewidth"], "%.2f nm" % BU.LINEWIDTH_ALLOWED, "%+.1f%%" % spare(C["linewidth"], BU.LINEWIDTH_ALLOWED), "expected to keep a fifth; every row a picked value", "E15, E53"),
            ("Dose at a point", "%.3f%% to %.3f%% over the published range of the source's loop" % tuple(ds["totals"]), "%.1f%%" % ds["allowed"], "%+.1f%% to %+.1f%%" % tuple(ds["spares"]), "OPEN: a requirement on the source of %.2f%% over %.1f ms" % (round(ds["source_may_be"], 2), ds["slit_ms"]), "G30, U30"),
            ("Light for the rating, worst listed case, to the end of the mirrors' life", "%.3f-%.3f W needed at the wafer" % tuple(k["worst"]["watts"]), "%.3f W, the ceiling" % n["ceiling_W"], "%+.1f%% to %+.1f%%" % tuple(k["worst"]["spare_percent"]), "a fifth is expected IF the source delivers %d W: a requirement on a bought-in subsystem" % k["lg"]["source_new"], "E53, G30")]
    out = ["| Budget | Expected | Allowed | To spare | Reading | Ledger |", "|---|---|---|---|---|---|"] + ["| %s | %s | %s | %s | %s | %s |" % r for r in rows]
    out += ["", "The wavefront rows, at the ceiling:", "", "| Row | nm |", "|---|---|"] + ["| %s | %.4f |" % tuple(r) for r in C["wavefront_rows"]] + ["| **in quadrature** | **%.4f** |" % C["wavefront"]]
    return "\n".join(out)
def overlay_block(D=None):
    D = data() if D is None else D; k = _k(D); R, C, f = k["R"], k["C"], k["f"]
    out = ["| Cause | Row | What the figure is | One exposure, nm (along / across) | How it counts between two layers printed alike | nm (along / across) | Ledger |", "|---|---|---|---|---|---|---|"]
    for q in C["rows"]: out.append("| %s | %s | %s | %.3f / %.3f | %s | %.3f / %.3f | %s |" % (q["cause"], q["row"], STATUS[q["status"]], *q["one"], SAY[q["kind"]], *q["two"], q["ledger"]))
    out.append("| | **what 99.73%% of drawn differences between two layers printed alike stay inside** | | | | **%.3f / %.3f** | E54 |" % tuple(f["like"]))
    out.append("| | the same between two unlike layers (the patterns that repeat counted whole) | | | | %.3f / %.3f | E54 |" % tuple(f["unlike"]))
    out += ["", "The mask-height row is carried at %.3f nm along the scan, %.1f%% above the geometric conversion of its %.1f nm (%.3f nm): the budget is on the safe side by that much, and the two figures are both on file." % (C["mask_row"]["carried"], 100 * (C["mask_row"]["carried"] / C["mask_row"]["geometric"] - 1), R["mask"]["mapped_nm"], C["mask_row"]["geometric"])]
    bs = C["counts"]["by_status"]; out += ["", "Of the %d rows: %d picked values, %d computed, %d simulated, %d a published figure, %d a model on a published figure, %d assumed noise through a simulated loop." % (C["counts"]["rows"], bs.get("ALLOWANCE", 0), bs.get("COMPUTED", 0), bs.get("SIMULATED", 0), bs.get("SOURCED", 0), bs.get("MODEL", 0), bs.get("NOISE", 0)), ""]
    out += ["| Layers printed alike (1.4 nm) | Along / across, nm | To spare | Image re-zeroed once a lot, nm |", "|---|---|---|---|"]
    for s, name in ((f, "the budget as it stands"), (k["dbl"], "the tables' row doubled (its noise has no anchor)")): out.append("| %s | %.3f / %.3f | %+.1f%% / %+.1f%% | %.3f (%+.1f%%) |" % (name, *s["like"], *s["spare_like"], s["once_a_lot"], s["spare_once_a_lot"]))
    for name, c in (("the reading at every wafer at the one published figure, %.2f nm" % k["rd"]["reported"], k["r43"]), ("the same if that figure is ten wafers' average (%.2f nm a reading)" % k["r10"]["reading"][0], k["r10"])): out.append("| %s | %.3f / %.3f | %+.1f%% / %+.1f%% | - |" % (name, *c["like"], *c["spare_like"]))
    nm = {c["key"]: (c["name"], c["fixed"]) for c in D["PL"]["cases"]}
    yes = lambda c: "expected, as an allocation, on the conditions of the claim" if c["keeps"] else ("NO: outside 2.0 nm at the upper end" if c["outside"] else "NO")
    out += ["", "| The pair of layers a chip uses (2.0 nm) | Fixed term, nm | The pair, nm | To spare under 2.0 nm | Under 1.9 nm | A fifth under 2.0 nm? |", "|---|---|---|---|---|---|"]
    for key in "ABCDE":
        c = f["pair_along"][key]; out.append("| ALONG the scan, %s. %s | %.2f-%.2f | %.3f-%.3f | %+.1f%% to %+.1f%% | %+.1f%% to %+.1f%% | %s |" % (key, nm[key][0], *nm[key][1], *c["pair"], *c["spare"], *c["spare_next"], yes(c)))
    for key in "BDE":
        c = f["pair_across"][key]; out.append("| ACROSS the scan, %s. %s | %.2f-%.2f | %.3f-%.3f | %+.1f%% to %+.1f%% | %+.1f%% to %+.1f%% | %s |" % (key, c["name"], *c["fixed"], *c["pair"], *c["spare"], *c["spare_next"], yes(c)))
    return "\n".join(out)
def packages_table(D=None):
    D = data() if D is None else D; import packages17 as PK; return PK.table(D["PK"])

# ------------------------------------------------------------------------------------------ ACCEPT16
def accept_table(D=None):
    D = data() if D is None else D; k = _k(D); R, L, P, C, f, n = k["R"], k["L"], k["P"], k["C"], k["f"], k["n"]; im = BU.IMAGE; q = D["CN"]["settings"]["four poles on the diagonals, radius 0.18"]; nt, nw, nwalls = _tests(); cnt = k["cnt"]; m = k["m"]; ds = k["ds"]; lg = k["lg"]; iso = P["isolation"]
    rows = [("A1", "Every subsystem has a stated design with numbers", "PARTLY - ten sheets written from the results, each with numbers and a test; of the %d things the claim rests on, %d have a first design by hand and %d have none; the mirror heaters and the knowledge of each mask's light have neither a design nor a published figure" % (cnt["packages"], cnt["first_design"], cnt["packages"] - cnt["first_design"])),
            ("A2", "Imaging: a traced prescription meets its wavefront target, and a computed image of the target lines has usable contrast with the specified flare, aberration and vibration", "PARTLY - the prescription reaches 0.04-0.10 nm over a 1 mm strip (D7, two tracers). With every allowance on, 17 nm lines are expected at %.2f in focus and at least %.1f over %d nm (E21, E22); contacts %.2f, from a thin-mask model (E37). Two patterns, one orientation each; the resist is an assumed blur" % (im["in_focus"], im["bar"], im["range_p5"], q["allowances_70nm"][0])),
            ("A3", "Light: source-to-wafer budget closes with no unexplained factor above 1.2", "FAIL - a count of reflections gives 1.2-1.8%% and the maker's throughputs imply 0.49-0.64%%: a factor of 1.4-3 is unexplained (G4, H4). The illuminator's %.0f%% is an inference from the maker's slides, not a ray trace" % (100 * P["illuminator"]["allocation"])),
            ("A4", "Throughput: one model reproduces a real machine and gives the design its rating (the criterion's 135 was the dossier's earlier figure; the author set 130 at 20 mJ/cm2)", "PARTLY - the rating needs %.3f-%.3f W at the wafer (%.3f-%.3f W in the worst listed case) and the ceiling is %.3f W; the model was fitted to one machine and reads 11%% low on the one machine it was tried on unfitted (G9); every input is an allocation" % (*k["well"]["watts"], *k["worst"]["watts"], n["ceiling_W"])),
            ("A5", "Overlay: every term modelled or sourced; total within target with 20% margin", "FAIL - %d of %d rows are picked values. The totals (%.3f / %.3f nm alike; the pair %.3f-%.3f nm along the scan) are expected inside with a fifth only as an allocation, on conditions that include a metrology wall" % (R["counts"]["allowances"], R["counts"]["rows"], *f["like"], *k["D_al"]["pair"])),
            ("A6", "Every critical part has public evidence that it has been made, or nearly; every unknown is a named experiment", "PARTLY - reported: mirrors of 0.04 nm by one maker (J3), a mask writer at %.2f nm, sources of 250 W delivered and more than 500 W reported against %d W asked, electron-microscope overlay under 0.4 nm. Not shown: the reading at every wafer (%.2f nm published, %.3f nm needed), 4 pm sensors, heaters steady to %.2f%% of a zone's power" % (k["wr"]["now_nm"], lg["source_new"], k["rd"]["reported"], k["rd"]["largest_for_the_pair_nm"], m["zone_percent"])),
            ("A7", "A fresh hostile-referee pass leaves no major finding open", "FAIL - the tenth pass failed version 1.5 (16 findings, 6 major); version 1.6 has not been reviewed"),
            ("A8", "Each part has a specification and an acceptance test a supplier could be held to", "PARTLY - every subsystem has a sheet with a test and a numeric pass mark, and the tables' marks carry a stated false-fail rate; %d of the %d tests need a measurement nothing read shows can be made (G15)" % (nw, nt)),
            ("A9", "Focus: a budget for levelling, mask flatness and image tilt against the depth of focus", "PARTLY - seven rows (%.0f nm) against %d nm either side of focus, computed with every allowance on (E21, E14); every row is a picked value" % (C["focus"], im["range_p5"] // 2)),
            ("A10", "Line-width uniformity and dose control: a budget from source noise, slit uniformity, flare and resist", "PARTLY - line width %.3f of %.2f nm from picked values, no resist model. Dose is OPEN: a requirement of %.2f%% on the source's loop over %.1f ms, which the published %.1f-%.1f%% neither meets nor misses" % (C["linewidth"], BU.LINEWIDTH_ALLOWED, round(ds["source_may_be"], 2), ds["slit_ms"], *ds["reported"])),
            ("A11", "Heat in the mirrors, contamination and optics lifetime", "FAIL - mirror heat is modelled (H10, H16, H19) and what would hold it is a requirement with no design: %.1f W over 42 zones, each steady to %.1f mW. Contamination and lifetime have their first numbers, taken from reported figures and paid for with a %d W source; how the vacuum keeps to them has no design" % (m["carried_W"], m["zone_mW"], lg["source_new"])),
            ("A12", "Measurement architecture: what is measured against what, how it is calibrated, with sourced disturbance spectra", "PARTLY - an architecture with sensor and frame figures (G6, G8, G27), the image as position reference at every wafer (G24), carriers at %d Hz or above with a %.1f Hz corner (G30); the floor's spectrum is assumed, there are no six-axis dynamics, and the reading the architecture rests on is a wall" % (iso["need_now"], iso["corner_read"]))]
    return "\n".join(["| # | Criterion | State 2026-12-11 (v1.6, the drafter's scoring; no referee has read it) |", "|---|---|---|"] + ["| %s | %s | %s |" % r for r in rows])

# ------------------------------------------------------------------------------------------ STATUS16, REQA16, REQB16, JUDGE16
def status_block(D=None):
    D = data() if D is None else D; k = _k(D); R, n, lg, cnt = k["R"], k["n"], k["lg"], k["cnt"]; nt, nw, nwalls = _tests()
    return "\n".join([
     "**Status, 2026-12-11: a CANDIDATE awaiting its eleventh referee pass. Not a proposed blueprint.** Versions 1.0 to 1.5 each failed a hostile referee (the fifth to tenth passes; version 1.5: 16 findings, 6 major). Version 1.6, this file, is the rework after the tenth review, written as one current document from the results of chain 9. No referee has read it. The drafter's own reading, in the proposal table below, is that no condition of the proposal test is met.",
     "", "**What changed since version 1.5.** Each run's section, as it was written, is in History.", "",
     "- **The test for the pair of layers a chip uses is tighter than the one the tenth referee refused.** That referee showed that the ruling U10 (2.5 nm of an on-product need) widened a tolerance after a failure. It is struck. The pair is scored as a machine figure against %.1f nm, with %.1f nm beside it (U13). That is still looser than the %.1f nm the pair was first scored against, which it meets in no case computed." % (TWO, NEXT, ONE),
     "- **A layer is placed as a machine places it.** No mark was found that follows the circuit pattern (E50), so placed from marks alone the pair is expected at %.3f-%.3f nm: outside the requirement. What marks get wrong is to be measured once on device patterns and written into a mask (G26)." % tuple(k["A_al"]["pair"]),
     "- **The picked values were read.** %d of the overlay budget's %d rows are still values the drafter picked; one became a published figure and one a model on a published figure; four that had been tightened to pass an older target went back (E52, G27)." % (R["counts"]["allowances"], R["counts"]["rows"]),
     "- **Light is counted one way, to the end of the mirrors' life.** The source requirement is %d W, of which a fresh machine uses %d W; the ceiling at the wafer is %.3f W at %.3f m/s (E53, G28, G30)." % (lg["source_new"], lg["source_was"], n["ceiling_W"], n["speed"]),
     "- **The tables' row is named for what it is,** assumed sensor noise through a simulated loop; force on the fine stage that varies with position, table yaw and tilt and the frame's scale have rows; each mask blank's flatness map is written out (E54, G29).",
     "- **The things the claim rests on were read one by one:** %d packages, of which %d have a first design by hand and %d is a wall with a measured gap (E55, G30)." % (cnt["packages"], cnt["first_design"], cnt["wall"]),
     "- **The sheets and build tests are written from the same results as the claim** (%d tests, %d of them at a metrology wall), and the checker compares them whole (E56)." % (nt, nw),
     "", "**What version 1.6 does not do.** It closes no budget: the overlay figures are an allocation. It supplies no design for %d of the %d packages, and the mirror heaters and the knowledge of each mask's light have not even a published figure to design to. It does not get past the reading at every wafer, where the one published figure is %.2f nm and the pair of layers needs %.3f nm. It leaves dose open. It does not recompute overlay between two machines, the mirror-heat transient at the ceiling, or the heat upstream of the wafer at the end of the mirrors' life. Its acceptance scores are the drafter's. The sections on walls and on the second rung are carried over, and the ledger's labels were not re-read for this version."
     % (cnt["packages"] - cnt["first_design"], cnt["packages"], k["rd"]["reported"], k["rd"]["largest_for_the_pair_nm"])])
def reqa_block(D=None):
    return "\n".join([
     "Ledger: U9 (OPEN-UNVERIFIED: the overlay requirement), U13 (OPEN-UNVERIFIED: the requirement for a real pair of layers, and what counts toward it), G28 (OPEN-UNVERIFIED: light in one convention), G30 (OPEN-UNVERIFIED: the source and the first numbers for contamination); their sources U6, U7, U8, U17, G21, U28, U29 and U30 (REPORTED). How each was decided, and the requirement as versions 1.4 and 1.5 stated it, is in History.",
     "", "**Overlay in plain words.** A chip is built in layers, and each layer must land on the one beneath it. Overlay is the distance by which it misses. The requirement is the largest miss allowed.",
     "", "**Who decided.** The author set the 130 wafers an hour (2026-12-09). On 2026-12-10 he wrote \"do research and make an informed decision on what 'useful' is for overlay, i am not a fabrication expert\", and on 2026-12-11 \"use your best judgement on deeper research and best guesses at every stopping point\". Every other line of the table is the drafter's ruling under that delegation, made from published figures that are all a maker's or a trade report's (REPORTED). The author may overrule any of them, and the eleventh referee is asked to attack each."])
def reqb_block(D=None):
    D = data() if D is None else D; import overlay17 as OV; lg = D["PK"]["light"]
    return "\n".join([
     "**The guard.** This dossier's rule is that when a check fails the paper is fixed and the tolerance is never widened. Three things in the table were decided after a failure, and a reader should treat each as a ruling by an interested drafter. (1) The %.1f nm replaced a pair of targets this dossier had scaled from the maker's newest machine (%.3f and %.3f nm, kept as a comparison only; nothing is scored against them, or against the 1.5 nm proposed in between). The tenth referee judged those numbers not a widened tolerance: a sourced requirement replaced an unsourced one, the tighter sourced pair was taken, and the design missed it when it was adopted. (2) The ruling that scored unlike layers against 2.5 nm of an on-product need was, by the same referee's verdict, a tolerance widened in substance. It is struck, and what replaces it is tighter - but the pair was first scored against the %.1f nm itself, which it meets in no case computed (the best is %.3f-%.3f nm along the scan), and holding it to %.1f nm instead is the drafter's ruling, taken from the tenth referee's own scoring. (3) The source requirement has been raised three times in two days, from 300 W to 360, 370 and %d W. That widens nothing at the wafer, but each raise moves difficulty onto a bought-in subsystem, on reported precedent and with no design."
     % (ONE, OV.TARGET_ONE, OV.TARGET_TWO, ONE, *D["RW"]["final"]["pair_along"]["E"]["pair"], TWO, lg["source_new"]),
     "", "**What is not settled.** That the maker's %.1f nm is a figure for layers printed alike is the drafter's reading. What was read says the maker's test prints the marks of a test mask twice and reads them with the machine's own alignment sensor (U17); that supports the reading and does not prove it, and nothing read states the mask, the dose or the statistic of the test. The %.1f nm for the pair of layers is the maker's figure for a second table or a second machine, applied by the drafter to unlike layers; the %.1f nm beside it comes from one trade report (U8). Reading the author's 130 as a rating at 20 mJ/cm2 is the drafter's (U13). Nothing here models the processing between two layers. The author has ruled on none of this."
     % (ONE, TWO, NEXT)])
def judge_block(D=None):
    D = data() if D is None else D; k = _k(D); f = k["f"]
    return ("**The judgements the overlay figures rest on, any of which a referee may refuse.** (1) The like-on-like requirement is read as the same pattern printed twice at the same dose; for two different masks the changing errors are %.3f / %.3f nm (E54). "
            "(2) What wafer heating leaves with the cooling plates matched is a fixed pattern and cancels between like layers: shown only by a model with no slip at the clamp. (3) The three heat rows share only the light level and the coolant: tested for the light, argued for the rest. "
            "(4) What the mask's temperature model leaves has one sign for one mask: no model. (5) A slow state covers a fifth of its per-lot bound inside one wafer: a picked value; counted whole, as with the image re-zeroed once a lot, the figure is %.3f nm. (6) Slow states are spread evenly inside their bounds. "
            "(7) The pair of layers is the changing errors, the fixed difference between the two settings and both masks' placement added in quadrature, with the device measurement added as an offset (E51). (8) The fixed difference comes from a thin-mask image model on mirror maps drawn from assumed polishing spectra (E39, E50). "
            "(9) Etching moves both patterns alike, and the electron microscope reads these patterns to %.1f-%.1f nm: neither is shown. (10) A mask writer can place the measured profile within its own placement error: not shown."
            % (*f["unlike"], f["once_a_lot"], *D["PL"]["sem_as_offset"]))

# ------------------------------------------------------------------------------------------ MAYNOT16 and the drafter's column
def maynot_table(D=None, T=None):
    """The tenth referee's list of what may not be said, item by item. T: the checker's measured catch counts (tamper17.results.json), if on file."""
    D = data() if D is None else D; k = _k(D); R, C, f, n = k["R"], k["C"], k["f"], k["n"]; cnt = k["cnt"]
    if T is None:
        p = HERE + "/../referee/tamper17.run7.results.json"      # the counts as the eleventh referee read them (the live file is re-measured after every change to the document)
        if not os.path.exists(p): p = HERE + "/../tamper17.results.json"
        T = json.load(open(p)) if os.path.exists(p) else None
    ck = "; ".join("%s %d of %d" % (name.split(". ", 1)[1], v["caught"], v["tried"]) for name, v in sorted(T.items()) if isinstance(v, dict)) if T else "not yet measured for this version"
    rows = [("that it is a proposed blueprint, or that P2, P3, P4 or P5 is met in any part", "it says candidate, not reviewed; the drafter's column of the proposal table claims no condition met"),
            ("that overlay keeps a fifth, in a sentence or a table cell, for any case", "every sentence and every cell says 'expected', names the conditions and says 'allocation'; nothing is called closed"),
            ("that the pair of layers keeps a fifth with nothing corrected", "placed from marks alone the pair is stated at %.3f-%.3f nm: outside 2.0 nm" % tuple(k["A_al"]["pair"])),
            ("that 2.5 nm is the machine's share for one machine and one wafer table, or that U10 is not a change of test after a failure", "U10 is struck (U13). The pair is a machine figure against 2.0 nm with 1.9 nm beside it"),
            ("that the maker's 1.4 nm is measured between layers printed alike, as a fact", "stated as the drafter's reading, with what was read of the maker's test (U17) and that it does not prove the reading"),
            ("that the like-on-like figure answers the author's 'useful'", "not said: it is necessary and not sufficient (U13); the pair of layers is the test, and it is an allocation resting on a wall"),
            ("that a fifth remains with any one judgement refused", "not said. Beside the figure: %+.1f%% with the image re-zeroed once a lot, %+.1f%% with the tables' row doubled" % (f["spare_once_a_lot"], k["dbl"]["spare_like"][0])),
            ("a light margin of 13.6-19.3% without the calibration, the plate reading and the table rule", "withdrawn. One convention, every cost counted: %+.1f%% to %+.1f%% in the worst listed case, with a %d W source" % (*k["worst"]["spare_percent"], k["lg"]["source_new"])),
            ("130 wafers per hour without the watts, the lots and the dose it holds for", "stated as a rating at 20 mJ/cm2 that needs %.3f-%.3f W at the wafer, or %.3f-%.3f W with a slot idling; 1.30 W is stated as below it" % (*k["well"]["watts"], *k["worst"]["watts"])),
            ("that seven things have no design", "%d things are listed; %d have no design, and the two first designs are sketches by hand" % (cnt["packages"], cnt["packages"] - cnt["first_design"])),
            ("that the tables' figures are a simulated property of a table", "the row is named assumed sensor noise and force noise through a simulated loop, and the budget is shown with it doubled"),
            ("that the image is re-zeroed at every wafer, without 'by a sensor nothing read shows to exist, on one plate'", "said with those words, and with the gap measured: %.3f nm needed for the pair, %.2f nm published" % (k["rd"]["largest_for_the_pair_nm"], k["rd"]["reported"])),
            ("that the checker guards the requirement, the sheets, the build-test marks or the current document", "stated only as measured, one number changed at a time on a copy: %s. What it still misses is listed with the build tests" % ck),
            ("that the wavefront budget closes with room", "stated as inside its fifth by %.4f nm" % C["wavefront_room"]),
            ("that the labels lowered before the review finished the label work", "eleven more were lowered at the tenth pass; the work is not called finished")]
    return "\n".join(["| The tenth referee's item | What version 1.6 says |", "|---|---|"] + ["| %s | %s |" % r for r in rows])
def reading16(D=None):
    """The drafter's column of the proposal table for version 1.6: no condition is claimed met."""
    D = data() if D is None else D; k = _k(D); R, C, f = k["R"], k["C"], k["f"]; cnt = k["cnt"]; nt, nw, nwalls = _tests(); ds = k["ds"]
    return {"P1": "**NOT MET, in the drafter's reading.** Of the %d things the claim rests on, %d have no design: the mirror heaters and the knowledge of each mask's light have not even a published figure, the reading at every wafer is a wall, and the two first designs (cooling, fine stage) are sketches by hand. %d of the %d build tests cannot yet be run" % (cnt["packages"], cnt["packages"] - cnt["first_design"], nw, nt),
            "P2": "**NOT MET as a whole, in the drafter's reading.** No budget is closed. Overlay is an allocation: layers printed alike %+.1f%% / %+.1f%% and the pair of layers a chip uses %+.1f%% to %+.1f%% along the scan, with %d of %d rows picked values and on conditions that include a metrology wall; under 1.9 nm the pair does not keep a fifth throughout. Wavefront is inside its fifth by %.4f nm. Light keeps %+.1f%% to %+.1f%% in the worst listed case only if a %d W source is delivered. Dose is open" % (*f["spare_like"], *k["D_al"]["spare"], R["counts"]["allowances"], R["counts"]["rows"], C["wavefront_room"], *k["worst"]["spare_percent"], k["lg"]["source_new"]),
            "P3": "**Not claimed.** The claim, the design point, the budgets, the work packages, the acceptance scores, the sheets and the build tests are written by scripts from the same results, and the checker compares them whole; what it still misses is stated. The older sections (walls, rung 2) and the ledger's labels were not re-read for this version",
            "P4": "**Not claimed.** Every unverified row and every allowance this file cites names a build test with a numeric pass mark; %d of the %d stop at one of %d metrology walls, so most hooks cannot yet be pulled" % (nw, nt, nwalls),
            "P5": "**NOT YET RUN on v1.6.** The eleventh pass is the next step",
            "P6": "**Stated.** The limits are in the claim section: every figure with its conditions, and twelve things not claimed"}

BLOCKS = (("STATUS16", status_block), ("REQA16", reqa_block), ("REQB16", reqb_block), ("CLAIM16", claim_block), ("JUDGE16", judge_block), ("MAYNOT16", maynot_table), ("ACCEPT16", accept_table), ("DESIGN16", design_table), ("BUDGETS16", budgets_table), ("OVERLAY16", overlay_block), ("PACKAGES16", packages_table))
GENERATED = ("SPEC SHEETS", "METROLOGY WALLS", "REQ17")
def handwritten(cur):
    """The current part of BLUEPRINT.md with every generated block replaced by its tag and the version 1.6 column taken out of the proposal table: what is
    written by hand. A copy is kept in referee/v16.handwritten.md; consistency.py compares the two, so a single change to a hand-written line is noticed."""
    import re; t = cur
    for tag in [x for x, _ in BLOCKS] + list(GENERATED):
        i, j = t.find("<!-- %s BEGIN" % tag), t.find("<!-- %s END -->" % tag)
        if i < 0 or j < 0: return None
        t = t[:i] + "<%s>" % tag + t[j + len("<!-- %s END -->" % tag):]
    out = []; k16 = 3
    for l in t.split("\n"):
        if l.startswith("| # | Proposal condition |"):
            c = l.split("|"); k16 = [i for i, x in enumerate(c) if x.strip().startswith("Drafter's reading of v1.6")][0]; c.pop(k16); l = "|".join(c)      # since the eleventh review the referee's column stands before it
        elif l.startswith("|---|---| --- |") or re.match(r"\| P[1-6] \|", l): c = l.split("|"); c.pop(k16); l = "|".join(c)
        out.append(l)
    return "\n".join(out)
def main():
    D = data(); ok = True; print("VALIDATION (arithmetic by a second route; no new physics)")
    for key in ("RW", "LT", "PK", "SO", "PL", "AX", "T", "B", "TW", "LY", "CN"): ok &= D[key].get("validation_ok", True) is True
    print("0. every results file read reports its own checks as passed -> %s" % ("PASS" if ok else "FAIL"))
    RES = rebuild(D); ok &= RES["validation_ok"]; D["C"] = RES; k = _k(D)
    t = abs(spare(k["f"]["like"][0], ONE) - k["f"]["spare_like"][0]) < 0.06 and abs(spare(k["D_al"]["pair"][1], TWO) - k["D_al"]["spare"][0]) < 0.06 and abs(spare(k["worst"]["watts"][1], k["n"]["ceiling_W"]) - k["worst"]["spare_percent"][0]) < 0.06; ok &= t
    print("6. the spares of the claim recomputed from their figures (alike, the pair, light in the worst case) -> %s" % ("PASS" if t else "FAIL"))
    c = k["cnt"]; t = c["first_design"] + c["sourced"] + c["practice"] + c["open_requirement"] + c["wall"] == c["packages"] == 12 and RES["wavefront_room"] > 0; ok &= t
    print("7. the twelve packages' outcomes add to twelve; the wavefront is inside its fifth by %.4f nm -> %s" % (RES["wavefront_room"], "PASS" if t else "FAIL"))
    RES["validation_ok"] = bool(ok); RES["statements"] = len(claims(D)); RES["not_claimed"] = len(NOT_CLAIMED)
    for tag, fn in BLOCKS:
        if tag != "MAYNOT16": RES[tag.lower() + "_sha256"] = hashlib.sha256(fn(D).encode()).hexdigest()
    RES["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest(); json.dump(RES, open(HERE + "/claim16.results.json", "w"), indent=1, sort_keys=True)
    for tag, fn in BLOCKS: print("\n<!-- %s -->\n%s" % (tag, fn(D)))
    print("\nvalidation: %s" % ("ALL PASS" if ok else "FAIL")); return ok
if __name__ == "__main__": sys.exit(0 if main() else 1)
