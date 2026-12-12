#!/usr/bin/env python3
"""Chapter 2, chain 10 run 7 (ledger G38, E67): VERSION 1.7 OF BLUEPRINT.md, ASSEMBLED FROM RESULTS FILES.

Version 1.7 is named for what it is: a requirement, an allocation of budgets against it, and twelve open work packages. It is not a
blueprint. No model is edited and no new physics is computed here. The script reads what the models of chain 10 last wrote (light20,
poles20, noread17, seeds17, fixed20, pair20, leaf20, hand20, docs20) and four older results (rows17, light17, packages17, claim16), and
writes the blocks BLUEPRINT.md carries between markers '<!-- V17 ... BEGIN / END -->': the status, the requirement's prose, the claim, the
judgements, the eleventh referee's list answered, the acceptance scores, the design point, the budgets, the overlay rows, the work
packages and the list of what nobody publishes. blueprint/consistency.py rebuilds each block and fails if BLUEPRINT.md differs.

What it computes itself, once, in main() (about a minute), and stores in claim17.results.json:
 1. THE 34 OVERLAY ROWS of the present position (the image position from a running average of ten wafers' readings; the tables' row of
    the thousand-seed run), by pair20.rows_of_the_position(), which repeats noread17.py's and seeds17.py's steps. CHECK: their totals by
    eleventh17.total are the figures on file in seeds17.results.json and pair20.results.json (alike and unlike, both directions).
 2. The count of rows by kind. CHECK: the picked values number what noread17.results.json says.
The block functions read these from claim17.results.json and never run a model. Run: python3 claim17.py"""
import sys, os, json, math, hashlib, io, contextlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
def _r(p): return json.load(open(HERE + "/../" + p))
def spare(v, t): return 100.0 * (t - v) / t
ONE, TWO, NEXT = 1.4, 2.0, 1.9
FACTOR = {"noise": math.sqrt(2), "bound": 2.0, "one-sided": 1.0, "repeats": 0.0}
SAY = {"two": "modelled as the difference between two layers", "noise": "new at every exposure: x 1.41", "bound": "a state held inside a bound, unrelated in the two layers: x 2",
       "one-sided": "one sign for one mask: x 1", "repeats": "the same in both layers under the rule: 0 (counted whole for unlike layers)"}
STATUS = {"ALLOWANCE": "PICKED VALUE", "COMPUTED": "computed", "SIMULATED": "simulated", "SOURCED": "published figure", "MODEL": "model on a published figure", "NOISE": "assumed noise through a simulated loop"}
def data():
    D = dict(L20=_r("budget/light20.results.json"), P20=_r("imaging/poles20.results.json"), NR=_r("budget/noread17.results.json"), SD=_r("budget/seeds17.results.json"), FX=_r("imaging/fixed20.results.json"),
             PR=_r("budget/pair20.results.json"), LF=_r("heat/leaf20.results.json"), HD=_r("budget/hand20.results.json"), DC=_r("budget/docs20.results.json"), RW=_r("budget/rows17.results.json"),
             PK=_r("budget/packages17.results.json"), C16=_r("budget/claim16.results.json"))
    p = HERE + "/claim17.results.json"; D["C"] = json.load(open(p)) if os.path.exists(p) else None
    return D
def _tests():
    sys.path.insert(0, HERE + "/.."); import build_tests as BT
    return len(BT.BT), sum(1 for v in BT.INSTR_NOW.values() if v[0] == "WALL"), len(BT.WALLS_NOW)
def rebuild(D):
    """The 34 rows of the present position, named for the figures they now carry."""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        import pair20 as P, eleventh17 as E
        like, un, SDb = P.rows_of_the_position()
    NR, SD, PR, RW, LF = D["NR"], D["SD"], D["PR"], D["RW"], D["LF"]; I = NR["inputs"]; e = LF["end_of_life"]; ok = True
    tl = [round(E.total(like, i), 3) for i in (0, 1)]; tu = [round(E.total(un, i), 3) for i in (0, 1)]
    t = tl == SD["budget"]["position_new"] == PR["changing"]["alike"] and tu == SD["budget"]["position_unlike_new"] == PR["changing"]["unlike"]; ok &= t
    print("1. the 34 rows of the present position rebuilt: alike %.3f / %.3f nm, unlike %.3f / %.3f nm (seeds17.py and pair20.py on file: %.3f / %.3f and %.3f / %.3f) -> %s" % (*tl, *tu, *SD["budget"]["position_new"], *PR["changing"]["unlike"], "PASS" if t else "FAIL"))
    lag = NR["chosen"]["lag"]; N = NR["chosen"]["N"]
    ren = (("the two tables, gain re-identified", "the two tables between two layers: gain re-identified before each lot, 100 ppm of drift inside it, 100 ppm of force on the fine stage varying with position (a thousand simulated exposures)", "E62, G34"),
           ("scale across the scan between the per-wafer measurements", "scale across the scan: the settled response to zone steadiness, and the running average of the reading (%.2f nm)" % NR["chosen"]["noise_nm"], "H18, E61"),
           ("the per-wafer reading of the image", "the image's position from a running average of the last %d wafers' readings: the one published figure, %.2f nm after %d wafers are averaged (one reading about %.2f nm)" % (N, I["published_nm"], I["wafers_averaged"], I["one_reading_nm"]), "E61, G33, U26"),
           ("mask height", "mask height: what each blank's flatness map, written out, leaves (%.1f nm at the mask; %.0f nm unmapped)" % (RW["mask"]["mapped_nm"], RW["mask"]["unmapped_nm"]), "U21, E54"),
           ("alignment sensor and mark quality", "wafer alignment at the wafer's edge: 1 nm (3 sigma) a mark, 60 marks a wafer", "U15, E61"),
           ("each mask's light known zone by zone", "each mask's light known zone by zone, computed for 0.69%% at an earlier load (the requirement is now %.2f%%)" % e["state"]["know_linear_percent"], "H17, H21"),
           ("what the mask's temperature model leaves", "what the mask's temperature model leaves (it must take out %.0f%% of the heating at the end of the mirrors' life)" % e["mask"]["correction_percent"], "H6, H15, H21"),
           ("the alignment sensor reading the plate's own mark at every wafer", "the alignment sensor reading the plate's own mark: %d marks of %.1f nm a wafer, averaged over %d wafers" % (I["plate_marks"], I["plate_mark_nm"], N), "G24, E61"),
           ("table yaw", "table yaw", "E54"), ("table tilt", "table tilt (an Abbe arm of 0.5 mm, a requirement)", "E54"), ("the frame's scale across the wafer between alignments", "the frame's scale across the wafer between alignments", "E54, E61"))
    out = []; used = set(); tail = "inside one wafer: a fifth of the bound it has over a lot"
    for q in like:
        name = q["row"]; led = q.get("ledger", ""); st = q["status"]
        for a, b, c in ren:
            if name.startswith(a): name, led = b, c; used.add(a)
        if tail in name: name = name.replace(tail, "what a running average of %d wafers cannot follow: %.2f of the bound it has over a lot" % (N, lag)); led = led + ", G33"; used.add(tail)
        if q["kind"] == "two": st = "NOISE"
        two = [q["one"][i] if q["kind"] == "two" else FACTOR[q["kind"]] * q["one"][i] for i in (0, 1)]
        out.append(dict(cause=q["cause"], row=name, kind=q["kind"], status=st, ledger=led, one=[round(x, 4) for x in q["one"]], two=[round(x, 4) for x in two]))
    by = {}
    for q in out: by[q["status"]] = by.get(q["status"], 0) + 1
    t = len(used) == len(ren) + 1 and len(out) == I["rows"] == 34 and by.get("ALLOWANCE", 0) == I["allowances"]; ok &= t
    print("2. %d rows, %d of them picked values (noread17.py: %d and %d); every renamed row was found -> %s" % (len(out), by.get("ALLOWANCE", 0), I["rows"], I["allowances"], "PASS" if t else "FAIL"))
    return dict(rows=out, totals=dict(like=tl, unlike=tu), counts=dict(rows=len(out), by_status=by), validation_ok=bool(ok))
def _k(D):
    L, P, NR, SD, FX, PR, LF, HD, DC, C = (D[x] for x in ("L20", "P20", "NR", "SD", "FX", "PR", "LF", "HD", "DC", "C")); nt, nw, nwalls = _tests()
    return dict(L=L, P=P, NR=NR, SD=SD, FX=FX, PR=PR, LF=LF, HD=HD, DC=DC, C=C, A1=L["cases"]["A1"], A2=L["cases"]["A2"], A3=L["cases"]["A3"], A4=L["cases"]["A4"], need=L["needed"], fl=L["floor"],
                leaf=P["lines"]["leaf20"], con=P["contacts"]["r0224"], ch=NR["chosen"], ff=NR["for_a_fifth"], inp=NR["inputs"], bd=SD["budget"], mk=SD["marks"], fig=SD["figures"],
                al=PR["cases"]["along"], ax=PR["cases"]["across"], nf=PR["no_fixed_term"], pf=PR["for_a_fifth"], e=LF["end_of_life"]["state"], lf=LF["leaf"], eol=LF["end_of_life"], it=LF["in_time"],
                cool=HD["cooling"], fs=HD["fine_stage"], dose=HD["dose"], cnt=HD["counts"], nt=nt, nw=nw, nwalls=nwalls, alw=C["counts"]["by_status"].get("ALLOWANCE", 0), nrows=C["counts"]["rows"], C16=D["C16"], PK=D["PK"], RW=D["RW"], iso=D["PK"]["isolation"], rect=P["lines"]["rect13"], con18=P["contacts"]["r018"])
# ------------------------------------------------------------------------------------------ STATUS
def status_block(D=None):
    D = data() if D is None else D; k = _k(D); bd, a17, x17 = k["bd"], k["al"]["at17"]["p90"], k["ax"]["at17"]["p90"]
    o = ["**Status, 2026-12-12: version 1.7. It is not a blueprint, it has not been reviewed, and the words \"I think I have a blueprint\" may not be said.** This version is named for what it is: a requirement, an allocation of budgets against it, and twelve open work packages, for a machine meant to print 17 nm lines. It gathers into one document the work done since version 1.6 failed its eleventh review (P1-P5 NOT MET, P6 MET). That review, the six steps taken since, and version 1.6 as it was read are in History. No referee has read version 1.7; the twelfth pass is the next step. The drafter's own reading, in the proposal table below, is that no proposal condition but the statement of limits is met.", "",
         "**What changed since version 1.6.**", "",
         "- The poles of light each fill a fifth of the pupil (a leaf-shaped dipole at %.1f%% for the lines, four round poles at %.1f%% for the contacts), so the illuminator's loss is counted once. Light for the rating then has a fifth to spare only at the share this design allots the illuminator, %.0f%%, which is an allocation with no source." % (k["leaf"]["fill_percent"], k["con"]["fill_percent"], k["fl"]["allocation_percent"]),
         "- The image's position is taken from a running average of the last %d wafers' readings, at the one figure anyone has published (%.2f nm after %d wafers are averaged). Two layers printed alike are then expected within %.3f nm of each other along the scan and %.3f nm across it: inside the 1.4 nm required, with %.1f%% and %.1f%% to spare and not a fifth." % (k["ch"]["N"], k["inp"]["published_nm"], k["inp"]["wafers_averaged"], *bd["position_new"], *bd["spare_new"]),
         "- The wafer and mask tables were simulated a thousand times, and their pass marks were set and checked on fresh simulated tests.",
         "- The pair of layers a chip uses has one budget, for the machine at the 90th percentile: its part is expected at %.3f-%.3f nm along the scan against 1.4 nm, and the whole pair at %.3f-%.3f nm against 2.0 nm. Neither scoring has a fifth, and which scoring applies is the author's to rule on (U13)." % (*a17["machine_part"], *a17["whole"]),
         "- The mirror heaters were redrawn for the leaf-shaped poles and sized for the end of the mirrors' life. The two items once called first designs by hand are first numbers. %d of the %d things the claim rests on have no design." % (k["cnt"]["without_a_design"], k["cnt"]["packages"]),
         "- The specification sheets and the build tests were written again from these results. At least %d of the %d tests wait on a measurement nothing read shows can be made." % (k["nw"], k["nt"]), "",
         "**What this version cannot do.** Two reviews in a row found that the first and fourth proposal conditions, as written, cannot be met from public sources: the designs and the instruments they ask for are the makers' unpublished work. No further drafting changes that. The drafter does not amend those conditions; whether they are re-scoped, and what the pair of layers is held to, are the author's rulings."]
    return "\n".join(o)
# ------------------------------------------------------------------------------------------ THE REQUIREMENT'S PROSE
def reqa_block(D=None):
    return "\n".join(["Ledger: U9 (OPEN-UNVERIFIED: the overlay requirement), U13 (OPEN-UNVERIFIED: the requirement for a real pair of layers, and what counts toward it), G28 (OPEN-UNVERIFIED: light in one convention), G30 (OPEN-UNVERIFIED: the source and the first numbers for contamination); their sources U6, U7, U8, U17, G21, U28, U29 and U30 (REPORTED). How each was decided, and the requirement as earlier versions stated it, is in History.", "",
        "**Overlay in plain words.** A chip is built in layers, and each layer must land on the one beneath it. Overlay is the distance by which it misses. The requirement is the largest miss allowed.", "",
        "**Who decided.** The author set the 130 wafers an hour (2026-12-09). On 2026-12-10 he wrote \"do research and make an informed decision on what 'useful' is for overlay, i am not a fabrication expert\", and on 2026-12-11 \"use your best judgement on deeper research and best guesses at every stopping point\". Every other line of the table is the drafter's ruling under that delegation, made from published figures that are all a maker's or a trade report's (REPORTED). The author may overrule any of them."])
def reqb_block(D=None):
    D = data() if D is None else D; k = _k(D); a17 = k["al"]["at17"]["p90"]
    return "\n".join(["**The guard, and what the eleventh referee said of this table.** This dossier's rule is that when a check fails the paper is fixed and the tolerance is never widened. Three lines of the table were decided after a failure, by the party under test. (1) The 1.4 nm replaced a pair of targets this dossier had scaled from the maker's newest machine (1.046 and 1.177 nm, kept as a comparison only; nothing is scored against them, or against the 1.5 nm proposed in between). The tenth referee judged those numbers not a widened tolerance. (2) The line for the pair of layers a chip uses is a change of test after a failure: the pair was first held to 1.4 nm, then to 2.5 nm of an on-product need (struck), then to 2.0 nm. The eleventh referee ruled that it cannot count toward the second proposal condition until the author rules on it himself. Until then the pair is scored two ways - the machine's part against 1.4 nm, and the whole pair against 2.0 nm with 1.9 nm beside it - and counts toward nothing. On the present figures it has a fifth to spare under neither (%.3f-%.3f nm and %.3f-%.3f nm along the scan). (3) The source requirement was raised from 300 W to 360, 370 and 415 W in two days. That widens nothing at the wafer, but each raise moved difficulty onto a bought-in subsystem. It has not been raised since, and the drafter's decision is that it is not raised again before an illuminator is traced." % (*a17["machine_part"], *a17["whole"]), "",
        "**What is not settled.** That the maker's 1.4 nm is a figure for layers printed alike is the drafter's reading: what was read says the maker's test prints the marks of a test mask twice and reads them with the machine's own alignment sensor (U17), which supports the reading and does not prove it. The 2.0 nm is the maker's figure for a second wafer table or a second machine, measured mark to mark; applying it to unlike layers is the drafter's choice and has no source. The 1.9 nm beside it comes from one trade report (U8). Reading the author's 130 as a rating at 20 mJ/cm2 is the drafter's (U13). Nothing here models the processing between two layers. The author has ruled on none of this."])
# ------------------------------------------------------------------------------------------ THE CLAIM
def claims(D=None):
    D = data() if D is None else D; k = _k(D); L, bd, ch, ff, inp = k["L"], k["bd"], k["ch"], k["ff"], k["inp"]; a17, x17, jt = k["al"]["at17"]["p90"], k["ax"]["at17"]["p90"], k["al"]["at17"]["joint"]; mk = k["mk"]; e = k["e"]; C16 = k["C16"]
    st = lambda key: mk[key]["set_on_four_lots"]; rates = [mk[key]["its_rate_on_the_other_half"] for key in mk]
    return [
     "**What this document is.** A requirement (the table above), an allocation of budgets against it, and %d open work packages. Every figure below is an expectation from this dossier's own models and picked values. None has been measured. No budget is called closed." % k["cnt"]["packages"],
     "**The image.** 17 nm lines under a leaf-shaped dipole that fills %.1f%% of the pupil are expected at a steepness of %.2f in focus, and at 2.0 or better over %d nm of focus at the 5th percentile of trials (%d nm in the worst trial), with flare, blur and the design's own wavefront counted. Contacts at 54 nm pitch under four round poles (%.1f%% of the pupil) are expected at %.2f in focus and %.2f with those allowances at 70 nm of defocus. The bar is 2.0. This holds for two patterns in one orientation each; the contacts come from a thin-mask model, the mask's response away from the repeat direction is not in the model, and the resist is an assumed blur." % (k["leaf"]["fill_percent"], k["leaf"]["in_focus"], k["leaf"]["range_p5"], k["leaf"]["range_worst"], k["con"]["fill_percent"], k["con"]["in_focus"][0], k["con"]["allowances_70nm"][0]),
     "**Overlay, two layers printed alike, one machine and one wafer table.** Expected within %.3f nm of each other along the scan and %.3f nm across it, against 1.4 nm: inside, with %+.1f%% and %+.1f%% to spare. That is NOT a fifth. It is an ALLOCATION: %d of the budget's %d rows are values the drafter picked. It rests on the image's position being taken from a running average of the last %d wafers' readings at %.2f nm, the one published figure, which is for another kind of machine; on the frame's slow states taking about four lots or more to swing, on which nothing was read; and on the tables' row, which is assumed noise through a simulated loop. A fifth to spare would need one reading good to %.2f nm, %.1f times finer than what is published, or the frame's drift held to %.2f of its bounds." % (*bd["position_new"], *bd["spare_new"], k["alw"], k["nrows"], ch["N"], inp["published_nm"], ff["one_reading_nm"], ff["gap"], ff["frame_factor"]),
     "**The same with one reading at every wafer and no averaging,** as version 1.6 had it: %.3f / %.3f nm, OUTSIDE 1.4 nm. (Computed before the across-scan tables' row was corrected; the correction makes it no better.)" % tuple(k["NR"]["cases"]["R1"]["like"]),
     "**Overlay, the pair of layers a chip uses** (17 nm lines over contacts, each under its own poles), for the machine at the 90th percentile of the fixed difference between the two settings, with that difference measured once on device patterns at 17 places in both directions and written into one mask of the pair. The machine's part is expected at %.3f-%.3f nm along the scan and %.3f-%.3f nm across it, against 1.4 nm: at the requirement or just outside it. The whole pair is expected at %.3f-%.3f nm and %.3f-%.3f nm against 2.0 nm (%+.1f%% to %+.1f%% and %+.1f%% to %+.1f%% to spare; %+.1f%% to %+.1f%% along the scan under 1.9 nm). There is NO fifth under either scoring, and the pair counts toward nothing until the author rules on how it is scored (U13). With every stated condition at its limit together the whole pair is %.3f-%.3f nm. Placed from alignment marks alone it is %.3f-%.3f nm: OUTSIDE." % (*a17["machine_part"], *x17["machine_part"], *a17["whole"], *x17["whole"], *a17["whole_spare"], *x17["whole_spare"], *a17["whole_spare_next"], *jt["whole"], *k["al"]["marks_nine"]["p90"]["whole"]),
     "**What limits the pair.** With no fixed difference between the settings at all, the machine's part would be %.3f nm and the whole pair %.3f-%.3f nm along the scan. So the correction at 17 places has done what a correction can; the errors that change from exposure to exposure limit the pair, and a fifth would need every one of those rows at %.2f of its size (%.2f for the machine's part)." % (k["nf"]["along"]["machine_part"], *k["nf"]["along"]["whole"], k["pf"]["whole_factor"], k["pf"]["part_factor"]),
     "**Light.** The rating of 130 wafers an hour at 20 mJ/cm2 needs %.3f-%.3f W at the wafer with lots falling well and %.3f-%.3f W in the worst listed case. The ceiling is %.3f W to the end of the mirrors' life, from a %d W source, IF the illuminator passes %.0f%% of what reaches it. That share is this design's allocation; no factor of it has a source. At the allotted share the worst listed case has %+.1f%% to %+.1f%% to spare; at the low end of the share inferred for the maker's machine it has %+.1f%% to %+.1f%%, which is not a fifth throughout; if a mirror's loss of one percent of reflectivity is read as one point, %+.1f%% to %+.1f%%; with both, %+.1f%% to %+.1f%%. The illuminator must pass %.1f%% for a fifth and %.1f%% for the bare need." % (*k["need"]["well"], *k["need"]["worst"], k["A1"]["end_W"][0], L["source_W"], k["fl"]["allocation_percent"], *k["A1"]["spare_worst"], *k["A2"]["spare_worst"], *k["A3"]["spare_worst"], *k["A4"]["spare_worst"], k["fl"]["for_a_fifth_percent"], k["fl"]["bare_need_percent"]),
     "**Wafers an hour.** At the ceiling and the allotted share: %.1f-%.1f in the worst listed case and %.1f-%.1f with lots falling well, a layer at 20 mJ/cm2, every reading and calibration counted. A layer that needs more dose is slower and is not held to 130." % (*k["A1"]["wph_worst"], *k["A1"]["wph_well"]),
     "**Wavefront.** %.4f nm of 0.30 nm with fresh mirrors and %.4f nm at the end of their life: inside the fifth by %.4f nm and %.4f nm. It rests on six mirror substrates figured to 0.035 nm each, which no published absolute test can confirm." % (k["lf"]["wavefront"], e["wavefront"], round(0.8 * 0.30 - k["lf"]["wavefront"], 4), e["wavefront_room_nm"]),
     "**The tables.** In one exposure the wafer table is expected to follow within %.3f nm along the scan and %.3f nm after the sideways step, the mask table within %.3f nm (mean plus three standard deviations of a thousand simulated exposures). Between two layers the two tables together are %.3f nm along the scan and %.3f nm across it. The pass marks (%.3f, %.3f, %.3f, %.3f, %.3f and %.3f nm, on four lots of ten exposures) are failed by a machine that behaves as the model in %.1f%% to %.1f%% of fresh simulated tests. All of it is assumed sensor and force noise through a one-axis simulated loop, with 100 ppm of force varying with position as a picked value. It is not a measured property of any table." % (k["fig"]["wafer"]["mean3"], k["fig"]["step"]["mean3"], k["fig"]["mask"]["mean3"], *bd["row_new"], st("wafer"), st("step"), st("mask"), st("standing"), st("pair_along"), st("pair_across"), 100 * min(rates), 100 * max(rates)),
     "**Mirror heat.** What would hold the mirrors' shape is a requirement and not a design: seven driven zones a mirror, three of them leaf-shaped, %.1f W carried at the end of the mirrors' life, each zone steady to %.1f mW (%.2f%% of its power), each mask's light known zone by zone to %.2f%%, the glass trimmed to %d mK of its zero-expansion temperature, the heater pattern placed to %d um. Nothing read gives a figure for any of these." % (e["carried_W"], e["zone_mW"], e["zone_percent"], e["know_linear_percent"], e["trim_mK"], e["heater_may_move_um"][0]),
     "**Dose.** OPEN. The source's own control loop must give %.2f%% (3 sigma) over the %.1f ms a point spends in the strip (%d pulses). What is published runs from %.1f%% to %.1f%%, for other powers and other windows, and neither meets nor misses it." % (round(k["dose"]["source_may_be_percent"], 2), k["dose"]["window_ms"], k["dose"]["pulses"], *k["dose"]["reported_percent"]),
     "**Focus and line width,** carried from version 1.6 and not worked again: focus %.0f nm of the %d nm either side of focus over which the lines hold in the worst trial under the new poles, and line width %.3f nm of 0.34 nm. Every row of both is a picked value of an earlier version." % (C16["focus"], k["leaf"]["range_worst"] // 2, C16["linewidth"]),
     "**Designs.** %d of the %d things the claim rests on have no design. Cooling and the fine stage have a first number each, which shows what a design must overcome and is not one." % (k["cnt"]["without_a_design"], k["cnt"]["packages"]),
     "**Tests.** %d build tests, each with a numeric pass mark. At least %d of them stop at one of %d measurements nothing read shows can be made; that count is a floor." % (k["nt"], k["nw"], k["nwalls"])]
NOT_CLAIMED = ["that this is a blueprint or a proposed blueprint, or that any proposal condition but the statement of limits is met in any part",
               "that anything here has been reviewed: no referee has read version 1.7",
               "that any budget is closed or has a fifth to spare as a result: where a fifth is expected it is expected on an allocation, and the conditions are stated with the figure",
               "that light has its fifth: it has it only at the share this design allots the illuminator, and less at the low end of the range inferred for the maker's machine",
               "that 130 wafers an hour is shown: it is expected only if the illuminator's allotted share and the source requirement are both delivered",
               "that overlay has a fifth to spare for any case, alike or unlike, under either scoring",
               "that the pair of layers counts toward the second proposal condition: that waits for the author's ruling",
               "that 2.0 nm is the maker's figure for unlike layers, or that the requirement for the pair has a source",
               "overlay between two machines, or on the other wafer table: neither was worked again for the present position",
               "a dose budget: it is a requirement on the source's loop that the published figures neither meet nor miss",
               "a design for the mirror heaters, the knowledge of each mask's light, the cooling, the isolation, the illuminator, the fine stage, the device-pattern instrument, the mask correction, the image sensor, the vacuum, the pole-setting changer or the dose loop",
               "that the build tests can be run: most cannot, on any instrument found",
               "that the checker guards more than it does: it compares this text with the scripts' results, not the scripts with the world",
               "that a machine built to this would compete: that is a forecast, and the author's"]
def claim_block(D=None):
    D = data() if D is None else D; c = claims(D)
    return "\n".join(["%d. %s" % (i + 1, s) for i, s in enumerate(c)] + ["", "**What version 1.7 does NOT claim:**", ""] + ["- %s;" % s for s in NOT_CLAIMED[:-1]] + ["- %s." % NOT_CLAIMED[-1]])
JUDGEMENTS = ["Two layers 'printed alike' means the same pattern, mask and dose on one machine and one wafer table. That this is what the maker's 1.4 nm measures is the drafter's reading (U17).",
              "A pattern that repeats exactly between two such layers adds nothing to their difference; the heating pattern of the wafer is counted that way, and the model has no slip of the wafer on its burls.",
              "A slow state held inside a bound is drawn evenly inside it, unrelated in the two layers; states that cycle between their limits are worse and are given as a separate case.",
              "A running average of ten wafers follows the frame only if the frame's states take about four lots or more to swing.",
              "The tables' errors are the model's assumed noise; nothing anchors the 60 pm of sensor noise it uses.",
              "The machine budgeted for is the one at the 90th percentile of the fixed difference between the two pole settings, over an assumed polishing spectrum; one machine in ten is worse.",
              "The fixed difference comes from a thin-mask image model for the contacts; a thick-mask model may move it.",
              "A mirror's loss of one percent of reflectivity is read as one part in a hundred of what it reflected.",
              "The illuminator's 66% is one allocation covering every loss between the source's doorway and the mask that is not a mirror's reflectivity; it is counted once.",
              "A picked value is a requirement on a subsystem, with a build test, and not a result."]
def judge_block(D=None): return "**The judgements the figures rest on** (each is the drafter's; refusing any of them makes the figures worse): " + " ".join("(%d) %s" % (i + 1, s) for i, s in enumerate(JUDGEMENTS))
def maynot_table(D=None):
    D = data() if D is None else D; k = _k(D); bd, a17, jt = k["bd"], k["al"]["at17"]["p90"], k["al"]["at17"]["joint"]; mk = k["mk"]; rates = [mk[key]["its_rate_on_the_other_half"] for key in mk]
    rows = [("That it is a proposed blueprint, or that any of P1 to P5 is met in any part", "Not said. The title, the status and the drafter's column say it is not a blueprint and that no such condition is met."),
            ("That light keeps a fifth, until the illuminator's 66% is shown to cover every loss together", "Not said. Light is given at the allotted share (%+.1f%% to %+.1f%% in the worst listed case) and at the low end of the inferred range (%+.1f%% to %+.1f%%), and the share is called an allocation with no source." % (*k["A1"]["spare_worst"], *k["A2"]["spare_worst"])),
            ("That 130 wafers an hour is shown at any listed case", "Not said. The rating is expected only if the allotted share and the %d W source are both delivered." % k["L"]["source_W"]),
            ("That the reading is 'two and a half times' from what is published, or that 0.43 nm 'may be' a ten-wafer average", "Withdrawn. The design now uses the published figure as published: %.2f nm after %d wafers are averaged. A fifth would need one reading %.1f times finer." % (k["inp"]["published_nm"], k["inp"]["wafers_averaged"], k["ff"]["gap"])),
            ("'+34.5%' or '+44.1%' for layers printed alike without the figures at the published reading beside them", "Those figures are withdrawn. The present ones are %.3f / %.3f nm (%+.1f%% / %+.1f%%), on the published reading." % (*bd["position_new"], *bd["spare_new"])),
            ("That the pair is expected to keep a fifth 'if every one of the following holds'", "Withdrawn. The pair has no fifth under either scoring; with every condition at its limit it is %.3f-%.3f nm." % tuple(jt["whole"])),
            ("That 2.0 nm is the maker's figure for unlike layers, or that the requirement for the pair is sourced", "Not said. The requirement section says the 2.0 nm is a mark-to-mark figure for a second table or machine and that applying it to unlike layers has no source."),
            ("That a machine behaving as the model fails a table mark one time in twenty; or 'the model expects 0.111 nm'", "Withdrawn. The model expects %.3f nm on a thousand exposures, and the new marks are failed in %.1f%% to %.1f%% of fresh simulated tests." % (k["fig"]["wafer"]["mean3"], 100 * min(rates), 100 * max(rates))),
            ("That the cooling and the fine stage have a first design", "Withdrawn. They have a first number each; %d of %d packages have no design." % (k["cnt"]["without_a_design"], k["cnt"]["packages"])),
            ("That the illuminator's 66% is sourced, by inference or otherwise", "Not said. It is an allocation. What was read says only that the makers report no loss of light down to a fifth of the pupil."),
            ("That 24 of 36 tests stop at a wall, as a full count", "Not said. At least %d of %d, stated as a floor." % (k["nw"], k["nt"])),
            ("That a number cannot be changed in one place and left standing in another, of anything but the generated blocks", "Said only of the generated blocks and of the hand-written text kept in a copy. The public chapter page and the ledger's prose are guarded for a minority of their numbers, and that is measured and stated."),
            ("That the sheets and build tests are written from the same results as the claim, while eleven tests carry text of earlier versions", "Those eleven were written again in chain 10 run 6. Still carrying older figures, and said to: the placement test of the finest lines (old poles) and the tests the design changes did not touch.")]
    return "\n".join(["| What the eleventh referee said may not be said | What version 1.7 does |", "|---|---|"] + ["| %s | %s |" % r for r in rows])
# ------------------------------------------------------------------------------------------ ACCEPTANCE
def accept_table(D=None):
    D = data() if D is None else D; k = _k(D); bd, a17 = k["bd"], k["al"]["at17"]["p90"]; e = k["e"]; C16 = k["C16"]; iso = k["PK"]["isolation"]
    rows = [("A1", "Every subsystem has a stated design with numbers", "PARTLY - ten sheets written from the results, each with numbers and a test; of the %d things the claim rests on, none has a design" % k["cnt"]["packages"]),
            ("A2", "Imaging: a traced prescription meets its wavefront target, and a computed image of the target lines has usable contrast with the specified flare, aberration and vibration", "PARTLY - the prescription reaches 0.04-0.10 nm over a 1 mm strip (D7, two tracers). With every allowance on, 17 nm lines under the leaf-shaped poles are expected at %.2f in focus and at least 2.0 over %d nm (E59); contacts %.2f, from a thin-mask model. Two patterns, one orientation each; the resist is an assumed blur" % (k["leaf"]["in_focus"], k["leaf"]["range_worst"], k["con"]["allowances_70nm"][0])),
            ("A3", "Light: source-to-wafer budget closes with no unexplained factor above 1.2", "FAIL - a count of reflections gives 1.2-1.8%% and the maker's throughputs imply 0.49-0.64%%: a factor of 1.4-3 is unexplained (G4, H4). The illuminator's %.0f%% is an allocation, not a ray trace" % k["fl"]["allocation_percent"]),
            ("A4", "Throughput: one model reproduces a real machine and gives the design its rating (the criterion's 135 was the dossier's earlier figure; the author set 130 at 20 mJ/cm2)", "PARTLY - the rating needs %.3f-%.3f W at the wafer (%.3f-%.3f W in the worst listed case) and the ceiling of %.3f W is there only at the allotted share; the model was fitted to one machine and reads 11%% low on the one machine it was tried on unfitted (G9)" % (*k["need"]["well"], *k["need"]["worst"], k["A1"]["end_W"][0])),
            ("A5", "Overlay: every term modelled or sourced; total within target with 20% margin", "FAIL - %d of %d rows are picked values, and no case has a fifth: layers alike %.3f / %.3f nm of 1.4 nm; the pair's machine part %.3f-%.3f nm of 1.4 nm and the whole pair %.3f-%.3f nm of 2.0 nm along the scan" % (k["alw"], k["nrows"], *bd["position_new"], *a17["machine_part"], *a17["whole"])),
            ("A6", "Every critical part has public evidence that it has been made, or nearly; every unknown is a named experiment", "PARTLY - reported: mirrors of 0.04 nm by one maker (J3), a mask writer at 0.99 nm, sources of 250 W delivered and more than 500 W reported against %d W asked, electron-microscope overlay under 0.4 nm, an image reading of %.2f nm after %d wafers. Not shown: a single reading good to %.2f nm, picometre sensors over a lot, heaters steady to %.2f%% of a zone's power" % (k["L"]["source_W"], k["inp"]["published_nm"], k["inp"]["wafers_averaged"], k["ff"]["one_reading_nm"], e["zone_percent"])),
            ("A7", "A fresh hostile-referee pass leaves no major finding open", "FAIL - the eleventh pass failed version 1.6 (20 findings, 7 major); version 1.7 has not been reviewed"),
            ("A8", "Each part has a specification and an acceptance test a supplier could be held to", "PARTLY - every subsystem has a sheet with a test and a numeric pass mark; at least %d of the %d tests need a measurement nothing read shows can be made (G37)" % (k["nw"], k["nt"])),
            ("A9", "Focus: a budget for levelling, mask flatness and image tilt against the depth of focus", "PARTLY - seven rows (%.0f nm) against %d nm either side of focus under the new poles (E59, E14); every row is a picked value of an earlier version" % (C16["focus"], k["leaf"]["range_worst"] // 2)),
            ("A10", "Line-width uniformity and dose control: a budget from source noise, slit uniformity, flare and resist", "PARTLY - line width %.3f of 0.34 nm from picked values, no resist model. Dose is OPEN: a requirement of %.2f%% on the source's loop over %.1f ms" % (C16["linewidth"], round(k["dose"]["source_may_be_percent"], 2), k["dose"]["window_ms"])),
            ("A11", "Heat in the mirrors, contamination and optics lifetime", "FAIL - mirror heat is modelled (H21) and what would hold it is a requirement with no design and no published figure: %.1f W over 42 zones, each steady to %.1f mW. Contamination and lifetime have first numbers taken from reported figures and paid for with the %d W source; how the vacuum keeps to them has no design" % (e["carried_W"], e["zone_mW"], k["L"]["source_W"])),
            ("A12", "Measurement architecture: what is measured against what, how it is calibrated, with sourced disturbance spectra", "PARTLY - an architecture with sensor and frame figures (G6, G8, G27), the image's position from a running average of %d wafers' readings (G33), carriers at %d Hz or above with a %.1f Hz corner (G30); the floor's spectrum is assumed, there are no six-axis dynamics, and nothing read says how slowly a frame's states swing" % (k["ch"]["N"], iso["need_now"], iso["corner_read"]))]
    return "\n".join(["| # | Criterion | State 2026-12-12 (v1.7, the drafter's scoring; no referee has read it) |", "|---|---|---|"] + ["| %s | %s | %s |" % r for r in rows])
# ------------------------------------------------------------------------------------------ DESIGN POINT
def design_table(D=None):
    D = data() if D is None else D; k = _k(D); L, e, mk, bd = k["L"], k["e"], k["mk"], k["bd"]; cool, fs = k["cool"], k["fs"]; pm = k["PR"]["masks"]
    rows = [("Light for the lines", "a leaf-shaped dipole: every source point whose two beams both pass the pupil; %.1f%% of the pupil" % k["leaf"]["fill_percent"], "changed: it was a pair of rectangles at %.0f%%" % k["rect"]["fill_percent"], "E59, G32"),
            ("Light for the contacts", "four round poles on the pupil's diagonals, radius %.4f; %.1f%% of the pupil" % (k["con"]["radius"], k["con"]["fill_percent"]), "changed: the radius was %.2f" % k["con18"]["radius"], "E59, G32"),
            ("Illuminator", "steers into either setting without loss at a fifth of the pupil and passes %.0f%% (an allocation; %.1f%% needed for a fifth, %.1f%% for the bare need)" % (k["fl"]["allocation_percent"], k["fl"]["for_a_fifth_percent"], k["fl"]["bare_need_percent"]), "changed: the same share had been counted twice", "E60, G32"),
            ("Source, in band at the doorway", "%d W, of which a fresh machine uses %d W" % (L["source_W"], L["source_used_fresh_W"]), "as it was", "G30"),
            ("Light at the wafer, the ceiling", "%.3f W, scanning at 0.370 m/s" % L["ceiling_sized_W"], "as it was", "G28"),
            ("Where the image is, from wafer to wafer", "a running average of the last %d wafers' readings through the optics, each reading taken as about %.2f nm (%.2f nm after averaging, as published); the frame's states to take four lots or more to swing" % (k["ch"]["N"], k["inp"]["one_reading_nm"], k["inp"]["published_nm"]), "changed: it was one reading at every wafer, assumed far finer than anything published", "E61, G33"),
            ("Wafer alignment", "60 marks a wafer read on the idle table, 1 nm (3 sigma) a mark", "as it was", "U15, G27"),
            ("The tables", "feedforward gain re-identified before each lot; no more than 100 ppm of drift in a lot and 100 ppm of force varying with position; tested as four lots of ten exposures against marks of %.3f, %.3f, %.3f and %.3f nm (one exposure) and %.3f / %.3f nm (two tables, two layers)" % (mk["wafer"]["set_on_four_lots"], mk["step"]["set_on_four_lots"], mk["mask"]["set_on_four_lots"], mk["standing"]["set_on_four_lots"], mk["pair_along"]["set_on_four_lots"], mk["pair_across"]["set_on_four_lots"]), "changed: the marks, and the across-scan row (%.3f nm, was %.3f)" % (bd["row_new"][1], bd["row_was"][1]), "E62, G34"),
            ("The pair of layers", "the difference between the two pole settings measured once per machine on device patterns after etch, at 17 places or more along the strip in both directions, and written into one mask of the pair; masks within %.2f nm at the mask" % pm["writer_limit_nm"], "changed: budgeted for the machine at the 90th percentile; a curve of order 8 is no longer taken as enough", "E63, E64, G35"),
            ("Mask blanks", "each blank's flatness map written out in the mask writer, leaving %.1f nm" % k["RW"]["mask"]["mapped_nm"], "as it was", "U21, G29"),
            ("Mirror heaters", "seven driven zones a mirror, three leaf-shaped; sized for the end of the mirrors' life: %.1f W, each zone steady to %.1f mW, zone light known to %.2f%%, pattern placed to %d um across the scan and %d um along it" % (e["carried_W"], e["zone_mW"], e["know_linear_percent"], *e["heater_may_move_um"]), "changed: zones redrawn for the leaf; sized for the end of life", "H21, G36"),
            ("Cooling under the mirror surfaces", "heat removed 15 mm down in laminar flow; the glass set to its zero-expansion temperature within %d mK by a thermometer in the glass, because the water runs %d to %d mK colder than the glass" % (e["trim_mK"], cool["on_file"]["drop_mean_mK"], cool["on_file"]["drop_developed_mK"][1]), "changed: a requirement, no longer called a design", "E65, G36"),
            ("Fine stage", "no more than 100 ppm of force varying with position, of which the motor's own term takes most: %d N/m is left for every cable and hose" % fs["stiffness_left_linear_N_m"], "changed: a requirement, no longer called a design", "E65, G36"),
            ("Isolation", "air mounts with a corner near %.1f Hz and mirror carriers resonant at %d to %d Hz or above" % (k["iso"]["corner_read"], k["iso"]["carriers_now"]["Q 3"], k["iso"]["carriers_now"]["Q 10"]), "as it was", "G30"),
            ("Contamination", "one part in a hundred of reflectivity a mirror over 30,000 hours; no more than 1 particle of 52 nm added to the mask per 10,000 wafers; no pellicle", "as it was", "G30"),
            ("Dose", "%.2f%% (3 sigma) over %.1f ms from the source's own loop: OPEN" % (round(k["dose"]["source_may_be_percent"], 2), k["dose"]["window_ms"]), "as it was", "G30, U34")]
    return "\n".join(["| Item | Version 1.7 | Against version 1.6 | Ledger |", "|---|---|---|---|"] + ["| %s | %s | %s | %s |" % r for r in rows])
# ------------------------------------------------------------------------------------------ BUDGETS
NOFIFTH = "inside, with no fifth"
def budgets_table(D=None):
    D = data() if D is None else D; k = _k(D); bd, a17, x17 = k["bd"], k["al"]["at17"]["p90"], k["ax"]["at17"]["p90"]; e = k["e"]; C16 = k["C16"]; ds = k["PK"]["dose"]; half = k["leaf"]["range_worst"] // 2
    rows = [("Overlay, layers printed alike, along / across the scan", "%.3f / %.3f nm" % tuple(bd["position_new"]), "1.4 nm", "%+.1f%% / %+.1f%%" % tuple(bd["spare_new"]), NOFIFTH + "; an allocation, %d of %d rows picked values" % (k["alw"], k["nrows"]), "E61, E62, G33"),
            ("Overlay, the pair of layers: the machine's part, along / across", "%.3f-%.3f / %.3f-%.3f nm" % (*a17["machine_part"], *x17["machine_part"]), "1.4 nm", "%+.1f%% to %+.1f%% / %+.1f%% to %+.1f%%" % (*a17["part_spare"], *x17["part_spare"]), "at the requirement or just outside; no fifth; the scoring is the author's to rule on", "E64, G35, U13"),
            ("Overlay, the pair of layers: the whole pair, along / across", "%.3f-%.3f / %.3f-%.3f nm" % (*a17["whole"], *x17["whole"]), "2.0 nm", "%+.1f%% to %+.1f%% / %+.1f%% to %+.1f%%" % (*a17["whole_spare"], *x17["whole_spare"]), NOFIFTH + "; under 1.9 nm %+.1f%% to %+.1f%% along the scan; the scoring is the author's to rule on" % tuple(a17["whole_spare_next"]), "E64, G35, U13"),
            ("Wavefront, fresh mirrors / end of their life", "%.4f / %.4f nm" % (k["lf"]["wavefront"], e["wavefront"]), "0.30 nm", "%+.1f%% / %+.1f%%" % (spare(k["lf"]["wavefront"], 0.30), spare(e["wavefront"], 0.30)), "inside its fifth by %.4f nm at the end of life; the substrate figure it rests on cannot yet be tested" % e["wavefront_room_nm"], "E14, J8, H21"),
            ("Focus, 7 rows (carried from version 1.6)", "%.0f nm" % C16["focus"], "%d nm, half the %d nm over which the lines hold in the worst trial under the new poles" % (half, k["leaf"]["range_worst"]), "%+.1f%%" % spare(C16["focus"], half), "expected inside with a fifth only at 5% flare and 3 nm of blur; every row a picked value of an earlier version, not worked again", "E14, E22, E59"),
            ("Line width, 5 rows (carried from version 1.6)", "%.3f nm" % C16["linewidth"], "0.34 nm", "%+.1f%%" % spare(C16["linewidth"], 0.34), "every row a picked value of an earlier version, not worked again", "E15, E53"),
            ("Dose at a point", "%.3f%% to %.3f%% over the published range of the source's loop" % tuple(ds["totals"]), "%.1f%%" % ds["allowed"], "%+.1f%% to %+.1f%%" % tuple(ds["spares"]), "OPEN: a requirement on the source of %.2f%% over %.1f ms" % (round(ds["source_may_be"], 2), ds["slit_ms"]), "G30, U34"),
            ("Light for the rating, worst listed case, end of the mirrors' life, at the allotted share", "%.3f-%.3f W needed at the wafer" % tuple(k["need"]["worst"]), "%.3f W, the ceiling" % k["A1"]["end_W"][0], "%+.1f%% to %+.1f%%" % tuple(k["A1"]["spare_worst"]), "a fifth only if the illuminator passes its allotted %.0f%% and the source delivers %d W" % (k["fl"]["allocation_percent"], k["L"]["source_W"]), "E60, G32"),
            ("The same at the low end of the share inferred for the maker's machine", "%.3f-%.3f W needed at the wafer" % tuple(k["need"]["worst"]), "%.3f W" % k["A2"]["end_W"][0], "%+.1f%% to %+.1f%%" % tuple(k["A2"]["spare_worst"]), "not a fifth throughout", "E60")]
    return "\n".join(["| Budget | Expected | Allowed | To spare | Reading | Ledger |", "|---|---|---|---|---|---|"] + ["| %s | %s | %s | %s | %s | %s |" % r for r in rows])
def overlay_block(D=None):
    D = data() if D is None else D; k = _k(D); C, NR, bd = k["C"], k["NR"], k["bd"]; al, ax = k["al"], k["ax"]
    out = ["| Cause | Row | What the figure is | One exposure, nm (along / across) | How it counts between two layers printed alike | nm (along / across) | Ledger |", "|---|---|---|---|---|---|---|"]
    for q in C["rows"]: out.append("| %s | %s | %s | %.3f / %.3f | %s | %.3f / %.3f | %s |" % (q["cause"], q["row"], STATUS[q["status"]], *q["one"], SAY[q["kind"]], *q["two"], q["ledger"]))
    out.append("| | **what 99.73%% of drawn differences between two layers printed alike stay inside** | | | | **%.3f / %.3f** | E62 |" % tuple(C["totals"]["like"]))
    out.append("| | the same between two unlike layers (the patterns that repeat counted whole) | | | | %.3f / %.3f | E62 |" % tuple(C["totals"]["unlike"]))
    bs = C["counts"]["by_status"]; out += ["", "Of the %d rows: %d picked values, %d computed, %d simulated, %d a published figure, %d a model on a published figure, %d assumed noise through a simulated loop. The mirror-heat rows are those computed for round heater zones at an earlier load; the leaf-shaped zones give rows no larger (H21), and they were not put in again." % (C["counts"]["rows"], bs.get("ALLOWANCE", 0), bs.get("COMPUTED", 0), bs.get("SIMULATED", 0), bs.get("SOURCED", 0), bs.get("MODEL", 0), bs.get("NOISE", 0)), ""]
    out += ["| Layers printed alike (1.4 nm) | Along / across, nm | To spare |", "|---|---|---|", "| the position as it stands | %.3f / %.3f | %+.1f%% / %+.1f%% |" % (*bd["position_new"], *bd["spare_new"])]
    cs = NR["cases"]; ch = NR["chosen"]
    for key, name in (("R1", "one reading at every wafer, nothing averaged (about %.2f nm a reading)" % NR["inputs"]["one_reading_nm"]), ("R3h", "the running average, if the frame can move a fifth of its bound at every wafer"), ("R3a", "the running average, if %.2f nm were the figure for one reading" % NR["inputs"]["published_nm"])):
        out.append("| %s (computed with the earlier across-scan tables' row) | %.3f / %.3f | %+.1f%% / %+.1f%% |" % (name, *cs[key]["like"], *cs[key]["spare"]))
    out.append("| the frame's slow states cycling between their limits (the same note) | %.3f / %.3f | %+.1f%% / %+.1f%% |" % (*ch["cycling"], *ch["cycling_spare"]))
    out += ["", "| The pair of layers a chip uses, for the machine at the 90th percentile | The machine's part, nm | Against 1.4 nm | The whole pair, nm | Against 2.0 nm | Against 1.9 nm |", "|---|---|---|---|---|---|"]
    names = (("marks_nine", "each layer placed from alignment marks alone"), ("calibrated", "an offset and a rotation calibrated once on device patterns"), ("order8", "and a curve of order 8 written into one mask"), ("at17", "and the profile at 17 places written into one mask"))
    def line(pre, c): return "| %s | %.3f-%.3f | %+.1f%% to %+.1f%% | %.3f-%.3f | %+.1f%% to %+.1f%% | %+.1f%% to %+.1f%% |" % (pre, *c["machine_part"], *c["part_spare"], *c["whole"], *c["whole_spare"], *c["whole_spare_next"])
    for key, name in names: out.append(line("ALONG the scan: " + name, al[key]["p90"]))
    out.append(line("ALONG, 17 places, every stated condition at its limit together", al["at17"]["joint"])); out.append(line("ALONG, 17 places, what is left counted as a fixed offset", al["at17"]["bias"]))
    for key, name in names[1:]: out.append(line("ACROSS the scan: " + name, ax[key]["p90"]))
    out.append(line("ACROSS, 17 places, every stated condition at its limit together", ax["at17"]["joint"]))
    out += ["", "No line of either table has a fifth to spare. Two machines and the other wafer table were not worked again for this position."]
    return "\n".join(out)
def packages_table(D=None):
    D = data() if D is None else D; sys.path.insert(0, HERE); import hand20 as HDM
    t = HDM.table(D["HD"]); i = t.index("**The twelve work packages as they stand"); t = t[i:].strip(); assert t.count("the hand numbers above") == 2
    return t.replace("the hand numbers above", "first hand numbers, which show what a design must overcome (E65)")
def unpublished_block(D=None):
    D = data() if D is None else D; k = _k(D)
    items = ["How mirrors of this quality are made and tested. The wavefront budget rests on substrates figured to 0.035 nm; the best published absolute test read is no finer than that, and the makers' methods are craft they do not publish.",
             "A real machine's error budget, row by row. %d of the %d overlay rows here are picked values because nothing published gives them: the clamps, the frame's drift, the mirrors' servo, the floor." % (k["alw"], k["nrows"]),
             "The makers' instruments. One reading of the image through the optics would have to be good to %.2f nm for a fifth to spare; the one published figure is %.2f nm after %d wafers are averaged, for another kind of machine. The same holds for position sensors steady to picometres over a lot." % (k["ff"]["one_reading_nm"], k["inp"]["published_nm"], k["inp"]["wafers_averaged"]),
             "The illuminator. No facet layout and no transmission figure is published; the %.0f%% here is an allocation." % k["fl"]["allocation_percent"],
             "The source's dose stability at the power asked, over the %.1f ms that matter." % k["dose"]["window_ms"],
             "The mirror heaters. Patents describe the method; no power, steadiness or accuracy is published.",
             "Disturbances: the floor's spectrum under such a machine, the shaking of coolant, the tables' reaction forces.",
             "How well lines can be measured against contacts on finished device patterns, on these patterns."]
    return "\n".join(["These are the things on which the open conditions rest and which, as far as the drafter could find, nobody publishes. More reading has not closed any of them in two days of trying, and a twelfth review is asked to say whether anything else stands between this document and the proposal test.", ""] + ["%d. %s" % (i + 1, s) for i, s in enumerate(items)])
def reading17(D=None):
    """The drafter's column of the proposal table for version 1.7: no condition but the limits is claimed, and none is claimed met."""
    D = data() if D is None else D; k = _k(D); bd, a17 = k["bd"], k["al"]["at17"]["p90"]
    return {"P1": "**NOT MET, in the drafter's reading.** None of the %d things the claim rests on has a design; the mirror heaters and the knowledge of each mask's light have not even a published figure. At least %d of the %d build tests cannot be run. Two reviews found this condition cannot be met from public sources as written" % (k["cnt"]["packages"], k["nw"], k["nt"]),
            "P2": "**NOT MET, in the drafter's reading.** No budget is closed. Overlay has no fifth for any case: layers printed alike %+.1f%% / %+.1f%%, the pair's whole %+.1f%% to %+.1f%% along the scan under 2.0 nm and its machine part at 1.4 nm, with %d of %d rows picked values. Light has a fifth only at an allotted share with no source. Wavefront is inside its fifth by %.4f nm. Dose is open" % (*bd["spare_new"], *a17["whole_spare"], k["alw"], k["nrows"], k["e"]["wavefront_room_nm"]),
            "P3": "**Not claimed.** The status, requirement, claim, design point, budgets, overlay rows, work packages, sheets and tests are written by scripts from the same results and compared whole; the hand-written text is compared with a kept copy. The placement test of the finest lines still carries the old poles' figures, and the ledger's prose is guarded for a minority of its numbers",
            "P4": "**Not claimed.** Every unverified row and every picked value this file cites names a build test with a numeric pass mark; at least %d of the %d stop at one of %d measurements nothing read shows can be made, so most hooks cannot be pulled" % (k["nw"], k["nt"], k["nwalls"]),
            "P5": "**NOT YET RUN on v1.7.** The twelfth pass is the next step",
            "P6": "**Stated.** The limits are in the title, the status and the claim: what the document is, every figure with its conditions, and %d things not claimed" % len(NOT_CLAIMED)}
BLOCKS = (("V17 STATUS", status_block), ("V17 REQA", reqa_block), ("V17 REQB", reqb_block), ("V17 CLAIM", claim_block), ("V17 JUDGE", judge_block), ("V17 MAYNOT", maynot_table), ("V17 ACCEPT", accept_table),
          ("V17 DESIGN", design_table), ("V17 BUDGETS", budgets_table), ("V17 OVERLAY", overlay_block), ("V17 PACKAGES", packages_table), ("V17 UNPUBLISHED", unpublished_block))
GENERATED = ("SPEC SHEETS", "METROLOGY WALLS", "REQ17")
COL17 = "Drafter's reading of v1.7"
def handwritten(cur):
    """The current part of BLUEPRINT.md with every generated block replaced by its tag and the version 1.7 column taken out of the proposal table: what is
    written by hand. A copy is kept in referee/v17.handwritten.md; consistency.py compares the two, so a single change to a hand-written line is noticed."""
    import re; t = cur
    for tag in [x for x, _ in BLOCKS] + list(GENERATED):
        i, j = t.find("<!-- %s BEGIN" % tag), t.find("<!-- %s END -->" % tag)
        if i < 0 or j < 0: return None
        t = t[:i] + "<%s>" % tag + t[j + len("<!-- %s END -->" % tag):]
    out = []; k17 = None
    for l in t.split("\n"):
        if l.startswith("| # | Proposal condition |"):
            c = l.split("|"); k17 = [i for i, x in enumerate(c) if x.strip().startswith(COL17)]
            if len(k17) != 1: return None
            k17 = k17[0]; c.pop(k17); l = "|".join(c)
        elif k17 is not None and (l.startswith("|---|---|") or re.match(r"\| P[1-6] \|", l)): c = l.split("|"); c.pop(k17); l = "|".join(c)
        out.append(l)
    return "\n".join(out)
def main():
    D = data(); ok = True; print("VALIDATION (no new physics)")
    for key in ("L20", "P20", "NR", "SD", "FX", "PR", "LF", "HD", "DC", "RW", "PK", "C16"): ok &= D[key].get("validation_ok", True) is True
    print("0. every results file read reports its own checks as passed -> %s" % ("PASS" if ok else "FAIL"))
    RES = rebuild(D); ok &= RES["validation_ok"]; D["C"] = RES; k = _k(D)
    a17 = k["al"]["at17"]["p90"]; bd = k["bd"]
    t = abs(spare(bd["position_new"][0], ONE) - bd["spare_new"][0]) < 0.06 and abs(spare(a17["whole"][1], TWO) - a17["whole_spare"][0]) < 0.06 and abs(spare(k["need"]["worst"][1], k["A1"]["end_W"][0]) - k["A1"]["spare_worst"][0]) < 0.06; ok &= t
    print("3. the spares of the claim recomputed from their figures (alike, the whole pair, light in the worst case) -> %s" % ("PASS" if t else "FAIL"))
    t = not k["PR"]["any_fifth"] and not bd["fifth"] and bd["inside"] and k["cnt"]["without_a_design"] == k["cnt"]["packages"] == 12 and k["A1"]["keeps"] and not k["A2"]["keeps"]; ok &= t
    print("4. the results say what the claim says: no fifth for any overlay case, layers alike inside, 12 of 12 packages without a design, light with a fifth at the allotted share only -> %s" % ("PASS" if t else "FAIL"))
    RES["validation_ok"] = bool(ok); RES["statements"] = len(claims(D)); RES["not_claimed"] = len(NOT_CLAIMED)
    for tag, fn in BLOCKS: RES[tag.lower().replace(" ", "_") + "_sha256"] = hashlib.sha256(fn(D).encode()).hexdigest()
    RES["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest(); json.dump(RES, open(HERE + "/claim17.results.json", "w"), indent=1, sort_keys=True)
    for tag, fn in BLOCKS: print("\n<!-- %s -->\n%s" % (tag, fn(D)))
    print("\nvalidation: %s" % ("ALL PASS" if ok else "FAIL")); return ok
if __name__ == "__main__": sys.exit(0 if main() else 1)
