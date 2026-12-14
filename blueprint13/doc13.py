#!/usr/bin/env python3
"""Chapter 3, chain 11 run 5: THE DOCUMENT AND THE PAGE, GENERATED.

Writes, from the four results files of this folder and the ledger's Y rows, and from nothing else:
  blueprint13/SPEC13.md                - the chapter's working document, version 0.1, named for what it is;
  editions/chapter-3.source.html       - the chapter's living page (its body, its own citation cards, its footer).
Every number in both is formatted here from a results file; every 'Yn (LABEL)' is read from claim_ledger.csv. Nothing in either
file is to be edited by hand: change a script, re-run it, re-run this. blueprint13/check13.py compares both files whole against
render() and fails on any difference, on a results file older than its script, and on a label that is not the ledger's.
Run: python3 doc13.py (seconds)."""
import os, csv, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(HERE + '/..')
RESULTS = ("gate13", "image13", "light13", "overlay13")
RESULTS02 = ("anchor13", "fix13", "review13", "second13", "ruling13", "blur13")
def load():
    R = {k: json.load(open(os.path.join(HERE, k + '.results.json'))) for k in RESULTS}
    L = {r[0]: r for r in csv.reader(open(os.path.join(REPO, 'claim_ledger.csv'), encoding='utf-8', newline=''))}
    return R, L
def lab(L, i): return "%s (%s)" % (i, L[i][4])
def pct(x): return ("%+.1f%%" % x)

# The chapter's own citation cards: full identity, a plain summary of what each showed and why it matters HERE. Re-stated in this
# chapter; no pointer into another chapter.
CARDS = {
 "asml3400c": dict(who="ASML (product page, read December 2026)",
   what="The maker's page for the TWINSCAN NXE:3400C, sold for volume production at the 7 and 5 nm nodes: aperture 0.33, a resolution of 13 nm, at least 170 wafers an hour at 20 mJ/cm2 and 135 at 30. It is where this chapter's 13 nm rating case comes from (version 0.1 asked for 13 nm lines). A specification, not a measurement this dossier can check.",
   src="ASML, ‘TWINSCAN NXE:3400C’, https://www.asml.com/en/products/euv-lithography-systems/twinscan-nxe3400c"),
 "asml3600d": dict(who="ASML (product page, read December 2026)",
   what="The maker's page for the TWINSCAN NXE:3600D, sold for the 5 and 3 nm logic nodes: 13 nm resolution at aperture 0.33 and at least 160 wafers an hour at 30 mJ/cm2. This chapter's rating, 120 wafers an hour at 30 mJ/cm2, is three quarters of that figure. The page's numbers were read from a third-party copy; the stored copy's number fields did not survive the automated reader.",
   src="ASML, ‘TWINSCAN NXE:3600D’, https://www.asml.com/en/products/euv-lithography-systems/twinscan-nxe-3600d"),
 "smeets2022": dict(who="Smeets et al. (ASML, 2022), as reported by S. Jones (SemiWiki / TechInsights, 24 June 2022)",
   what="A conference talk on the NXE:3600D giving a matched-machine overlay of 1.1 nm against the NXE:3400C's 1.5 nm. Version 0.1 of this chapter took its overlay requirement, 1.1 nm, from that figure; version 0.2 asks 1.0 nm on one table and 1.1 nm between matched machines. Only the report and the abstract were read.",
   src="Proc. SPIE PC12051, PC1205103 (2022), doi:10.1117/12.2614220; report: S. Jones, SemiWiki, 24 June 2022"),
 "hudyma2008": dict(who="Hudyma, Mann & Dinger (Carl Zeiss SMT patent, granted 2008; priority 1999)",
   what="A Zeiss patent tabulating six-mirror EUV projection designs up to aperture 0.30. Its Table 14, recovered from scrambled machine text and traced by this dossier, is the only optics in hand: aperture 0.2965, the mask lit at 9.3 degrees, 0.21 to 0.28 nm of wavefront error. Here it is a named stand-in for layout, not the design a 13 nm machine needs.",
   src="US Patent 7,375,798 B2, ‘Projection system for EUV lithography’, filed 24 Jan 2007, https://patents.google.com/patent/US7375798"),
 "erdmann2020": dict(who="Erdmann et al. (2020)",
   what="A review of mask absorber materials for EUV: today's absorber is tantalum-based and about 60 nm high, and materials of lower refractive index or higher extinction are expected to give the image more contrast. It matters here because the image of 13 nm lines needs more mask contrast than the modelled absorber gives. Only the abstract and excerpts were read.",
   src="J. Micro/Nanolith. MEMS MOEMS 19(4), 041001 (2020), doi:10.1117/1.JMM.19.4.041001"),
 "bilski2019": dict(who="Bilski, Zimmermann, Roesch, Liddle, van Setten, Bottiglieri & van Schoot (Zeiss and ASML, 2019)",
   what="The makers' own paper on imaging at the high aperture of 0.55, not 0.33. It says the lowest pupil fill at which that illuminator loses no light is about 20 percent and calls a fixed dipole at 14 percent lossy, without giving a figure. This chapter applies that fill, as its own assumption, to an illuminator for aperture 0.33; it is also why the illuminator's 66 percent stays an allocation.",
   src="Bilski, B. et al., ‘High-NA EUV imaging: challenges and outlook’, Proc. SPIE 11177, 35th European Mask and Lithography Conference (2019), doi:10.1117/12.2536329"),
 "fomenkov2019": dict(who="Fomenkov (ASML Fellow, 2019)",
   what="Slides giving one fully stated operating point of a shipped light source: 21.5 kW of drive laser on the tin droplets at 50 kHz for 250 W out. This chapter scales the drive laser from that ratio; no source of the 550-600 W this chapter asks for is designed here.",
   src="‘EUV Source for Lithography in HVM: performance and prospects’, 2019 Source Workshop, Amsterdam, 5 Nov 2019, https://www.euvlitho.com/2019/S1.pdf"),
 "vankampen2016": dict(who="van Kampen (ASML Research, 2016)",
   what="Workshop slides on the lifetime of EUV optics: one percent of reflectivity lost per mirror costs about ten percent of the machine's productivity. That each of the chapter's eleven reflections may lose one part in a hundred by the end of the mirrors' life, and that the source is sized for it, is this dossier's reading of those slides, not their statement.",
   src="‘EUV optics lifetime’, PXRNMS Workshop, University of Twente, 10 Nov 2016, https://www.utwente.nl/en/tnw/xuv/workshops/archive/pxrnms-workshop-2016/oral-presentations/van-kampen-pxrnms-2016-optics-lifetime.pdf"),
 "pmj2019": dict(who="Authors not shown in what was read (Photomask Japan, 2019)",
   what="An abstract that splits a 0.58 nm mismatch between mask and scanner into the reproducibility of the scanner's mask alignment, about 0.43 nm after averaging ten wafers, and a sampling difference. It is the one published repeatability figure read for an image-type alignment reading, and it is for mask alignment on a deep-ultraviolet machine, not an EUV machine re-zeroing its image. That one reading is about 1.36 nm (0.43 times the square root of ten) is this dossier's inference, not the source's statement. Only the abstract was read.",
   src="‘The impact of the reticle and wafer alignment mark placement accuracy on the intra-field mask-to-mask overlay’, Photomask Japan 2019, Proc. SPIE 11178, 111780R, doi:10.1117/12.2535900"),
 "lee2011": dict(who="Lee et al. (Hynix, 2011)",
   what="Slides on overlay with early EUV tools, giving how well a mask re-seats on its clamp: about 0.62 to 0.66 nm over three days. They are the only measured figures read for that error, and they are many times what this chapter's allocation leaves for it.",
   src="B. Lee et al., ‘Process Overlay Controllability in EUV Lithography’, International Symposium on Extreme Ultraviolet Lithography, October 2011, https://euvlsymposium.lbl.gov/pdf/2011/pres/Byounghoon%20Lee.pdf"),
}

def render_v01():
    """Version 0.1 as refereed (the record): unchanged since its first referee pass."""
    R, L = load(); G, I, LT, O = (R[k] for k in RESULTS)
    RF = json.load(open(os.path.join(HERE, 'referee', 'first_findings.json'), encoding='utf-8')); RV = json.load(open(os.path.join(HERE, 'review13.results.json')))
    for k in RESULTS: assert R[k]["validation_ok"]
    req = O["requirement"]; LB = I["largest_blur"]; P = O["pair"]; S = O["start_of_lot"]
    K = list(LT["needed_W"]); well, worst = LT["needed_W"][K[0]], LT["needed_W"][K[1]]
    sx, sw = LT["spare_percent"][K[1]], LT["spare_percent"][K[0]]; wx, ww = LT["wph_at_ceiling"][K[1]], LT["wph_at_ceiling"][K[0]]
    pf033 = G["perfect_033_blur"]
    F = dict(
        lines13_t14=G["lines"]["13.0"]["in_focus"], fin_t14=G["finest_passing"]["table14"], fin_p=G["finest_passing"]["perfect_033"], p033=G["perfect_033_at_6deg"]["13.0"]["in_focus"],
        ap=G["aperture"], ang=G["mask_angle_deg"], open_cl=G["opened"]["0.33"]["clearance_mm"], open_wf=max(G["opened"]["0.33"]["wavefront_nm"]), blur1_range=pf033["1.0"]["range_p5"], blur15_range=pf033["1.5"]["range_p5"],
        c48=G["contacts"]["48"]["allowances_50nm"][0], b13_2=LB["13.0"]["0.020/0.10"], b13_5=LB["13.0"]["0.050/0.10"], b14=LB["14.0"]["0.050/0.21"], n13=I["passing_count"]["13.0"], n14=I["passing_count"]["14.0"], nset=I["settings_tried"],
        c60=I["absorber"]["60"]["contrast"], share=LT["share_percent"], eol=LT["end_of_life_factor"], src=LT["source_W"], laser=LT["laser_kW"], ceil=LT["ceiling_for_a_fifth_W"], ill=LT["illuminator_floor_percent"],
        i500=LT["illuminator_for_a_fifth_at_maker_source_percent"]["500"], i600=LT["illuminator_for_a_fifth_at_maker_source_percent"]["600"], v=LT["speed_m_s"]["fresh"], win=LT["dose"]["window_ms"], pulses=LT["dose"]["pulses_at_50kHz"],
        tw=LT["tables"]["one"]["wafer"], tm=LT["tables"]["one"]["mask"], heat=LT["mirror_heat_scaled"]["carried_W"], zone=LT["mirror_heat_scaled"]["zone_mW_if_scaled_inversely"], lvl=LT["mirror_heat_scaled"]["level_ratio"],
        flux=LT["wafer_heat_scaled"]["flux_each_W_m2"], plateK=LT["wafer_heat_scaled"]["plate_K"], maskcorr=LT["mask_heat_scaled"]["correction_percent"],
        f=O["common_factor"], fa=O["factor_by_direction"][0], held_a=O["held_only"][0], held_x=O["held_only"][1], pk_a=O["picked_factor"][0], pk_x=O["picked_factor"][1], rd=S["allotted_reading"], nrd=S["readings_needed"],
        one_rd=S["single_needed_with_ten"], gap=S["gap_with_ten"], ua=O["unlike_allotted"][0], ux=O["unlike_allotted"][1], fp=P["share_for_machine_part"], walls=O["walls"], nrows=len(O["rows"]), npick=O["picked_rows"],
        p90a=P["chapter2_fixed_p90_at17"]["along"], p90x=P["chapter2_fixed_p90_at17"]["across"], cala=P["chapter2_fixed_p90_calibrated"]["along"], whole_lo=P["whole_at_that_share"][0][0], whole_hi=max(P["whole_at_that_share"][1]),
        ch2a=O["chapter2"]["alike"][0], ch2x=O["chapter2"]["alike"][1])
    # ------------------------------------------------------------------ the work packages: what each must meet; in hand; state
    WP = [
     ("Projection optics", "aperture 0.33, mask lit near 6 degrees, unobscured, design residual and figure together no worse than 0.21 nm", "the recovered Table 14 design: aperture %.4f, mask at %.2f degrees; opened to 0.33 its beam is cut by a mirror (clearance %.1f mm) and its error grows to %.2f nm" % (F["ap"], F["ang"], F["open_cl"], F["open_wf"]), "no design; none public", "Y6, Y9"),
     ("Resist", "blur no more than %.1f nm (2%% flare) or %.1f nm (3.5-5%% flare) for 13 nm lines; %.1f nm would do for 14 nm lines" % (F["b13_2"], F["b13_5"], F["b14"]), "no blur figure for a production EUV resist found in two searches", "wall: no figure", "Y8, Y9"),
     ("Mask absorber", "contrast of at least 0.82 at 26 nm pitch, which would let a 2 nm blur pass", "the modelled tantalum absorber of 60 nm gives %.3f; no published contrast figure at that pitch" % F["c60"], "no design; no figure", "Y7, Y8"),
     ("Light source", "%.0f W in band at the source's doorway, all of it usable, at the end of the mirrors' life" % F["src"], "makers report sources above 500 W (Chapter 2 ledger G21, REPORTED); the drive laser would be about %.0f kW at the 2019 efficiency" % F["laser"], "a specification on a bought-in part", "Y10, Y11"),
     ("Illuminator", "pass at least %.1f%% of its light for the bare need and 66%% for a fifth to spare, with poles filling a fifth of the pupil" % F["ill"], "the makers say no light is lost down to 20% fill; no transmission figure; 66% is an allocation", "no design; allocation", "Y10, Y11"),
     ("Dose", "the source's own loop holds the dose to 0.35%% (3 sigma) over %.2f ms (%d pulses at 50 kHz)" % (F["win"], F["pulses"]), "no published figure at this power and window", "wall: no figure", "Y10, Y11"),
     ("Tables", "the two tables' difference between two layers within %.3f nm along the scan (a third below what was simulated for Chapter 2's machine)" % [r for r in O["rows"] if r["row"].startswith("the two tables")][0]["allotted"][0], "calibrated tables simulated at %.3f m/s give %.3f / %.3f nm in one exposure; the noise is assumed, not measured" % (F["v"], F["tw"], F["tm"]), "simulated on assumed noise; wall", "Y10, Y12"),
     ("Mirror heaters", "carry about %.0f W over the mirrors with each zone steady to about %.1f mW" % (F["heat"], F["zone"]), "SCALED from Chapter 2's heat model by %.2f, not modelled" % F["lvl"], "no design", "Y10, Y11"),
     ("Wafer cooling plates", "take about %d W/m2 each, about %.0f K below the wafer" % (F["flux"], F["plateK"]), "SCALED from Chapter 2's wafer model, not modelled", "no design", "Y10, Y11"),
     ("Mask heat model", "take out about %.0f%% of the mask's heating" % F["maskcorr"], "SCALED from Chapter 2's estimate", "no design", "Y10, Y11"),
     ("Image re-zeroing reading", "one reading good to %.2f nm in a ten-reading average, or %d readings before the first wafer of each lot" % (F["one_rd"], F["nrd"]), "the one published figure: 1.36 nm a reading (0.43 nm after ten wafers' averaging), %.2f times too coarse" % F["gap"], "wall: a published figure far off", "Y12, Y13"),
     ("Mirror position sensors and servo", "together about two thirds of what Chapter 2 allotted (each row %.3f nm along the scan)" % [r for r in O["rows"] if r["row"].startswith("the mirrors' position sensors")][0]["allotted"][0], "no published instrument holds a few picometres over a lot", "wall: no figure", "Y12, Y13"),
     ("Mask clamping", "re-seating within %.3f nm, load to load" % [r for r in O["rows"] if r["row"].startswith("mask clamping")][0]["allotted"][0], "the only measured figures, from 2009-2011 tools, are 0.62 nm and above", "wall: a published figure far off", "Y12, Y13"),
     ("The pair's fixed difference", "measured on device patterns and written into one mask at no fewer than 17 places; every other row then at %.3f of Chapter 2's" % F["fp"], "Chapter 2's per-machine figure at 17 places (90th percentile of machines): %.3f / %.3f nm" % (F["p90a"], F["p90x"]), "no design; rests on the reading and the mask writer", "Y12, Y13"),
     ("The other overlay causes", "each at %.3f of what Chapter 2 reached for its 17 nm machine" % F["f"], "Chapter 2's %d rows, %d of them picked values; none computed for 13 nm" % (F["nrows"], F["npick"]), "an allocation", "Y12, Y13"),
     ("Lens-error movement, focus and line width", "how far 13 nm lines and contacts move per nm of each lens error under their two pole settings at 0.33; focus and line-width budgets", "not computed", "not done", "Y13"),
    ]
    # ------------------------------------------------------------------ the build tests: one per package
    WALLED = {"Resist": "measuring a resist's blur to a fraction of a nanometre", "Dose": "the source's dose inside a 3 ms window at full power", "Tables": "the tables' error between two layers to a hundredth of a nanometre",
              "Image re-zeroing reading": "the image's position to a few tenths of a nanometre per reading", "Mirror position sensors and servo": "a mirror's position to picometres over a lot",
              "Mask clamping": "a mask's seating to a few hundredths of a nanometre", "The pair's fixed difference": "device-pattern overlay to a few tenths of a nanometre at 17 places",
              "Projection optics": "a mirror's figure and a lens's wavefront to hundredths of a nanometre", "Mask absorber": "a mask's image contrast at 26 nm pitch", "Mirror heaters": "a heated mirror's surface to hundredths of a nanometre", "The other overlay causes": "printed overlay to a few hundredths of a nanometre"}
    BT = []
    for i, (name, need, have, state, ids) in enumerate(WP, 1):
        if name == "Lens-error movement, focus and line width": continue
        w = WALLED.get(name); BT.append(("CT-%02d" % len(BT) + "x", name, need, ("AT A WALL: " + w + " - no instrument read shows it can be done") if w else "runnable on ordinary instruments, in the drafter's judgement (no instrument figure on file)"))
    BT = [("CT-%02d" % (j + 1),) + t[1:] for j, t in enumerate(BT)]
    nwall = sum(1 for t in BT if t[3].startswith("AT A WALL"))
    # ------------------------------------------------------------------ SPEC13.md
    md = []; A = md.append
    A("# Chapter 3 working document, version 0.1: what a 13 nm EUV machine would have to be")
    A("")
    A("**A requirement, an allocation against it, and %d open work packages. Not a blueprint, not a design of a machine, and not ASML's design or budget.** Generated by `blueprint13/doc13.py` from the results files of this folder and the ledger; do not edit by hand. Version 0.1 has had ONE referee pass, which it failed; it is kept AS REFEREED, with every finding published below." % len(WP))
    A("")
    A("## Status")
    A("")
    A("- **FIRST REFEREE PASS (%s): version 0.1 FAILED - %d findings (%d major, %d moderate, %d minor); the referee scored P1-P5 NOT MET, P6 MET. Every printed figure it rebuilt agrees; what fails is that the parts contradict each other. The findings are in section 0 below; version 0.1 is kept AS REFEREED, not reworked.**" % (RF["date"], len(RF["findings"]), RF["grades"]["major"], RF["grades"]["moderate"], RF["grades"]["minor"]))
    A("- The first gate failed: with the only optics in hand, 13 nm lines reach a steepness of %.2f against the bar of 2.0; the finest lines that pass are %.0f nm. With perfect optics at the maker's aperture they reach %.2f; the finest passing is %.0f nm. %s." % (F["lines13_t14"], F["fin_t14"], F["p033"], F["fin_p"], lab(L, "Y5")))
    A("- So this chapter states top-down what each part must reach, beside what is in hand (%s). Nothing in it is called closed." % lab(L, "Y6"))
    A("- Every budget here is an ALLOCATION: the overlay rows are Chapter 2's 17 nm rows used as a named stand-in, %d of them picked values; the heat figures are scaled, not modelled; the light chain holds one unsourced allocation (the illuminator's 66%%)." % F["npick"])
    A("")
    A("## 0. What the first referee pass found (%s)" % RF["date"])
    A("")
    A("A fresh AI session, hostile and read-only, with its own code. Its report, figures and scripts are in `blueprint13/referee/`; the drafter reproduced %d of %d of its figures with his own code (`review13.py`, %s)." % (RV["agree"], RV["of"], lab(L, "Y15")))
    A("")
    A("| # | Grade | Finding | Condition |")
    A("|---|---|---|---|")
    for x in RF["findings"]: A("| %d | %s | %s | %s |" % (x["n"], x["grade"], x["finding"], x["p"]))
    A("")
    A("The referee's wall judgement: " + RF["wall"] + " The drafter accepts it. Two findings put questions to the author: the focus range of the image bar (finding 3: 100 nm at any aperture, or 80 nm at the 0.33 target, at which 13 nm lines pass with a 1.5 nm blur at every flare tried) and the overlay requirement (finding 7: 1.1 nm, or about 1.0 nm). Neither is changed here.")
    A("")
    A("## 1. The requirement, fixed before any calculation (%s)" % lab(L, "Y3"))
    A("")
    A("| What | Requirement | Where it comes from |")
    A("|---|---|---|")
    A("| Lines | 13 nm | the maker's stated resolution for its 0.33 machines (%s) |" % lab(L, "Y1"))
    A("| Overlay, layers alike on one wafer table | %.1f nm, a fifth to spare (%.2f nm) | the maker's matched-machine figure for the NXE:3600D; a one-table figure cannot be looser |" % (req["one_nm"], req["alike_target"]))
    A("| The pair of unlike layers | scored two ways, counted under neither: the machine's part against %.1f nm; the whole pair against %.1f nm 'on product' (%.2f nm with a fifth) | the maker's slide; the scoring is the author's to rule on |" % (req["one_nm"], req["product_nm"], req["product_target"]))
    A("| Rating | %.0f wafers an hour at %.0f mJ/cm2, a fifth to spare in light | three quarters of the NXE:3600D's 160 |" % (LT["rating_wph"], LT["dose_mJ"]))
    A("| Image | steepness of at least 2.0 at every field height over 100 nm of focus, every allowance on (5%% flare, 3 nm blur, 0.2 nm jitter, 0.21 nm lens error) | Chapter 2's bar, focus scaled (%s) |" % lab(L, "Y4"))
    A("")
    A("## 2. The image (%s, %s)" % (lab(L, "Y8"), lab(L, "Y9")))
    A("")
    A("At the target (aperture 0.33, mask lit at 6 degrees, perfect optics plus 0.10-0.21 nm of lens error), 13 nm lines pass the bar only with a resist blur of at most %.1f nm (2%% flare) or %.1f nm (3.5 to 5%% flare): %d of %d settings tried. 14 nm lines pass with a blur of %.1f nm at every flare and lens error tried (%d of %d). Lens error changes no outcome. The modelled absorber gives a mask contrast of %.3f at 26 nm pitch; a 2 nm blur would need at least 0.82, a 3 nm blur more than a perfect binary mask can give. Contacts at 48 nm pitch under four poles pass (%.2f with allowances)." % (F["b13_2"], F["b13_5"], F["n13"], F["nset"], F["b14"], F["n14"], F["nset"], F["c60"], F["c48"]))
    A("")
    A("## 3. Light, speed and heat (%s, %s)" % (lab(L, "Y10"), lab(L, "Y11")))
    A("")
    A("| Factor of the chain, each counted once | Value | Why |")
    A("|---|---|---|")
    for c in LT["chain"]: A("| %s | %.3f | %s |" % (c["factor"], c["value"], c["why"]))
    A("| **All eight** | **%.3f%%** of the light in band at the source's doorway | |" % F["share"])
    A("")
    A("From the start of a lot, with every per-wafer cost (readings, plate reading, calibration, ten readings before the first wafer): %.3f-%.3f W at the wafer with lots falling well, %.3f-%.3f W in the worst listed case. A fifth to spare in the worst case at the end of the mirrors' life (each of eleven reflections losing one part in a hundred: x%.3f) needs a ceiling of %.3f W and **a source of %.0f W in band**, all of it usable (drive laser about %.0f kW at the 2019 efficiency). Spare at that source: %s to %s (worst), %s to %s (lots falling well); %.1f-%.1f wafers an hour in the worst case. The illuminator must pass at least %.1f%% for the bare need; at 500 / 600 W it would need %.1f / %.1f%% for a fifth." % (*well, *worst, F["eol"], F["ceil"], F["src"], F["laser"], pct(sx[0]), pct(sx[1]), pct(sw[0]), pct(sw[1]), *wx, F["ill"], F["i500"], F["i600"]))
    A("")
    A("Scan speed %.3f m/s; dose window %.2f ms, %d pulses at 50 kHz. Calibrated tables at that speed (60 seeds, without Chapter 2's 100 ppm force allowance): %.3f / %.3f nm in one exposure, the same as at 0.370 m/s. Heat, SCALED by %.2f from Chapter 2's models, not modelled: heaters about %.0f W, zones about %.1f mW; plates about %d W/m2; a mask model taking out about %.0f%%." % (F["v"], F["win"], F["pulses"], F["tw"], F["tm"], F["lvl"], F["heat"], F["zone"], F["flux"], F["maskcorr"]))
    A("")
    A("## 4. The overlay allocation (%s, %s)" % (lab(L, "Y12"), lab(L, "Y13")))
    A("")
    A("Chapter 2's %d rows (its 17 nm machine, image re-zeroed from a ten-reading average) give %.3f / %.3f nm for layers alike against its own 1.4 nm. For %.2f nm every row must be **%.3f of Chapter 2's** (%.3f along the scan alone). Held at Chapter 2's values, the %d computed, simulated, sourced and model rows alone take %.3f / %.3f nm; squeezing only the picked rows needs them at %.3f / %.3f of Chapter 2's. The reading allotted %.3f nm holds from the first wafer only with %d readings before it, or with one reading good to %.3f nm (%.2f times finer than published) in a ten-reading average. Unlike layers at the same share are %.3f / %.3f nm, above %.2f already: the pair's machine part has no room for a fixed difference; with Chapter 2's per-machine difference written into a mask at 17 places (%.3f / %.3f nm) it needs every row at %.3f, and the whole pair is then %.3f-%.3f nm against %.2f. Calibrated only, Chapter 2's difference is %.3f nm, more than the whole allocation." % (
        F["nrows"], F["ch2a"], F["ch2x"], req["alike_target"], F["f"], F["fa"], len(O["rows"]) - F["npick"], F["held_a"], F["held_x"], F["pk_a"], F["pk_x"], F["rd"], F["nrd"], F["one_rd"], F["gap"], F["ua"], F["ux"], req["alike_target"], F["p90a"], F["p90x"], F["fp"], F["whole_lo"], F["whole_hi"], req["product_target"], F["cala"]))
    A("")
    A("| Row (Chapter 2's cause) | Type | Chapter 2, along / across (nm) | Allotted (nm) | Gap at a wall |")
    A("|---|---|---|---|---|")
    for r in O["rows"]: A("| %s | %s | %.3f / %.3f | %.3f / %.3f | %s |" % (r["row"], r["status"].lower(), *r["chapter2"], *r["allotted"], r["wall"] or ""))
    A("")
    A("## 5. The %d work packages, none with a design" % len(WP))
    A("")
    A("| Package | What it must meet | What is in hand | State | Ledger |")
    A("|---|---|---|---|---|")
    for w in WP: A("| %s | %s | %s | %s | %s |" % w)
    A("")
    A("## 6. Build tests: %d, of which %d at a wall" % (len(BT), nwall))
    A("")
    A("One test per package; its pass mark is the package's number above. A test is AT A WALL when it needs a measurement no instrument read shows can be made; the rest are classed runnable on the drafter's judgement alone, with no instrument figure on file.")
    A("")
    A("| Test | Package | Pass mark | Class |")
    A("|---|---|---|---|")
    for t in BT: A("| %s | %s | %s | %s |" % t)
    A("")
    A("## 7. What was not found in anything read")
    A("")
    for s in ("an unobscured projection design of aperture 0.33 with its prescription", "a production resist's blur", "a mask absorber's contrast at 26 nm pitch", "an illuminator's transmission",
              "a light source's dose stability inside a few milliseconds at full power", "the repeatability of one image-sensor reading in an EUV machine", "a mask clamp's re-seating on a current machine",
              "a production machine's overlay budget, row by row"): A("- " + s)
    A("")
    A("## 8. The proposal test, the drafter's reading of version 0.1")
    A("")
    A("| Condition | The first referee's score | The drafter's reading, before that review |")
    A("|---|---|---|")
    A("| P1 Complete | %s | NOT MET. None of the %d packages has a design. |" % (RF["scores"]["P1"], len(WP)))
    A("| P2 Closes on paper with a fifth to spare | " + RF["scores"]["P2"] + " | NOT MET. The image does not pass at the bar's 3 nm resist blur and needs 1.0-1.5 nm, which no published figure shows; light keeps a fifth only at an allotted illuminator share; dose is open; overlay is an allocation on a stand-in; focus and line width are not computed. |")
    A("| P3 One set of numbers | " + RF["scores"]["P3"] + " | Not claimed. The document and the page are generated from the same results and compared whole by `check13.py`; no referee has looked for contradictions. |")
    A("| P4 Feedback hooks | %s | NOT MET. %d of the %d tests are at a wall. |" % (RF["scores"]["P4"], nwall, len(BT)))
    A("| P5 A fresh hostile referee finds no contradiction | " + RF["scores"]["P5"] + " | NOT YET RUN. |")
    A("| P6 Limits stated | " + RF["scores"]["P6"] + " | Stated: the title, the status, and the list below. |")
    A("")
    A("## 9. What is not claimed")
    A("")
    for s in ("that a 13 nm machine can be built from this document", "that any budget closes", "that any figure here is ASML's design or budget", "that the overlay rows are 13 nm figures (they are Chapter 2's 17 nm rows)",
              "that the heat figures are modelled (they are scaled)", "that the 66% illuminator share is sourced", "that the pair of unlike layers keeps a fifth under either scoring", "that a built machine would compete (the author's FORECAST)"): A("- " + s)
    A("")
    # ------------------------------------------------------------------ the chapter page
    def chip(k, t): return '<button class="cite" data-c="%s">%s</button>' % (k, t)
    P_ = []
    P_.append('<p class="abstract"><b>Chapter 3 — what a 13-nanometre machine would have to be. Working draft, produced by an AI system and not yet reviewed by the author. It failed its first hostile review (section 19).</b> The question of this chapter: if someone set out to build an EUV scanner that prints lines 13 nanometres wide, the finest the maker states for its machines of aperture 0.33 %s, what would each part have to reach? The answer here is not a design. The first test of the optics in hand failed, so the chapter works top-down: a requirement fixed before any calculation, an allocation of every error against it, and %d work packages, each with the number it must meet and none with a design. Every vendor figure is the maker\'s own statement, not a measurement this dossier can check. Nothing here is ASML\'s design or budget.</p>' % (chip("asml3400c", "ASML NXE:3400C"), len(WP)))
    P_.append('<div class="kicker teal">CHAPTER 3 · WHAT A 13 nm MACHINE WOULD HAVE TO BE</div>')
    P_.append('<h2><span class="num">14</span>THE REQUIREMENT, AND THE FIRST GATE</h2>')
    P_.append('<p>The requirement was fixed before anything was calculated, so that no result could move it. Lines 13 nm wide. Two layers printed alike on one machine and one wafer table must land on each other within %.1f nm, with a fifth to spare: the figure the maker gives for its NXE:3600D when two machines are matched %s, which a single table cannot be looser than. A rating of %.0f wafers an hour at %.0f mJ/cm², three quarters of the 160 the maker states for that machine %s. A fifth to spare on every budget. And the image: lines must keep a steepness of at least 2.0 over 100 nm of focus with every allowance on. These are the drafter\'s choices under a standing delegation from the author, who may overrule any of them.</p>' % (req["one_nm"], chip("smeets2022", "Smeets ’22"), LT["rating_wph"], LT["dose_mJ"], chip("asml3600d", "ASML NXE:3600D")))
    P_.append('<p>Then the gate: can 13 nm lines be printed with the optics in hand? The only design this dossier holds near this aperture is a six-mirror table from a Zeiss patent %s, recovered and traced: aperture %.4f, the mask lit at %.1f degrees. With it, 13 nm lines reach a steepness of %.2f; the finest lines that pass are %.0f nm. Opened to the maker\'s 0.33, a mirror cuts the beam. Even perfect optics of aperture 0.33, the mask lit at 6 degrees, reach only %.2f, because the mask and the resist take the contrast away before the optics do. So the gate failed, and the chapter does not pretend otherwise. It does not lower the bar and does not rename itself for wider lines; it asks what each part would have to reach.</p>' % (chip("hudyma2008", "Hudyma ’08"), F["ap"], F["ang"], F["lines13_t14"], F["fin_t14"], F["p033"]))
    P_.append('<h2><span class="num">15</span>THE IMAGE: THE RESIST DECIDES IT</h2>')
    P_.append('<p>With perfect optics at the target and every other allowance on, 13 nm lines pass only if the resist blurs the image by no more than %.1f nm at 2 percent flare, or %.1f nm at 3.5 to 5 percent. No blur figure for a production resist was found. Lens error between 0.10 and 0.21 nm changes nothing. Lines 14 nm wide would need only %.1f nm of blur. The other way out is the mask: today\'s tantalum absorber, as modelled, gives a contrast of %.2f at this pitch, and absorbers of lower refractive index are reported to give more %s, but no figure at 26 nm pitch was read; a contrast of 0.82 would let a 2 nm blur pass.</p>' % (F["b13_2"], F["b13_5"], F["b14"], F["c60"], chip("erdmann2020", "Erdmann ’20")))
    P_.append('<h2><span class="num">16</span>LIGHT, SPEED AND HEAT</h2>')
    P_.append('<p>Light is counted as a chain of eight factors, each named once: four illuminator mirrors, the illuminator\'s geometry (66 percent, an allocation with no source), the mask, six projection mirrors, colour, hydrogen, scatter, and the light held back so the source can hold the dose. Together they pass %.3f percent of the light at the source\'s doorway. Counted from the start of a lot, with every reading and calibration the machine needs, the rating asks for %.2f to %.2f watts at the wafer in the worst case listed. For a fifth to spare when the mirrors have each lost one part in a hundred %s, the source must give <b>%.0f watts in band</b>. The drive laser would be about %.0f kilowatts at the efficiency of 2019 %s. The poles fill a fifth of the pupil, the fill below which the makers\' own paper says their illuminator starts to lose light %s.</p>' % (F["share"], *worst, chip("vankampen2016", "van Kampen ’16"), F["src"], F["laser"], chip("fomenkov2019", "Fomenkov ’19"), chip("bilski2019", "Bilski ’19")))
    P_.append('<p>The scan runs at %.2f metres a second, about as fast as the 17 nm machine\'s, and simulated tables are no worse for it: %.2f nm of error in one exposure. Each point of the wafer gets %d pulses in %.1f milliseconds, and whether a source holds its dose to 0.35 percent over so short a window is unpublished. The heat is half again the 17 nm machine\'s, scaled rather than modelled: mirror heaters carrying about %.0f watts with each zone steady to about %.1f milliwatts, wafer cooling plates taking about %d watts a square metre, and a model of the mask\'s heating that takes out about %.0f percent of it. None of these has a design.</p>' % (F["v"], F["tw"], F["pulses"], F["win"], F["heat"], F["zone"], F["flux"], F["maskcorr"]))
    P_.append('<h2><span class="num">17</span>OVERLAY: EVERY ERROR A THIRD SMALLER</h2>')
    P_.append('<p>No 13 nm machine has been designed, so its overlay errors cannot be computed. Instead the %d error sources found for the 17 nm machine are used as a named stand-in: the same causes, the same way of adding them. There they come to %.2f nm against that machine\'s 1.4 nm. To keep a fifth under 1.1 nm every one of them must be <b>%.2f of what the 17 nm design reached</b>. Squeezing only the %d values that were picked rather than computed does not do it across the scan. The reading the machine uses to re-zero its image must be good to %.2f nm in an average of ten, %.1f times finer than the one published figure %s, or be repeated %d times before the first wafer of every lot. A mask must re-seat on its clamp within %.2f nm; the only measurements read, from early tools, are 0.62 nm and above %s. For the pair of layers a chip actually uses, lines over contacts, every error must be %.2f of the 17 nm figure, and the difference between the two illuminations must be measured on the device patterns and written into one mask at no fewer than 17 places. %d of the error sources rest on a figure nobody publishes or on a published figure far from what is allotted.</p>' % (F["nrows"], F["ch2x"], F["f"], F["npick"], F["one_rd"], F["gap"], chip("pmj2019", "PMJ ’19"), F["nrd"], [r for r in O["rows"] if r["row"].startswith("mask clamping")][0]["allotted"][0], chip("lee2011", "Lee ’11"), F["fp"], F["walls"]))
    P_.append('<h2><span class="num">18</span>WHERE THIS CHAPTER STANDS</h2>')
    P_.append('<p>What this chapter is: a requirement drawn from the maker\'s published figures, an allocation against it, and %d work packages, each with the number it must meet. What it is not: a blueprint, a design, or anything that closes. None of the packages has a design. Of the %d build tests, %d need a measurement no instrument read shows can be made. The overlay figures are the 17 nm machine\'s, scaled; the heat figures are scaled; the illuminator\'s share is an allocation; focus, line width and how far patterns move per lens error at the new aperture were not worked out. Against the dossier\'s proposal test this version meets no condition but the last, that its limits are stated. Its first hostile review is below. The working document, with its tables, is <a href="https://github.com/m4gr4th34/dossier-EUV-001/blob/main/blueprint13/SPEC13.md">blueprint13/SPEC13.md</a> in the repository.</p>' % (len(WP), len(BT), nwall))
    P_.append('<h2><span class="num">19</span>THE FIRST REVIEW</h2>')
    P_.append('<p>A fresh AI session read version 0.1 as a hostile referee, with its own code and no stake in the result. It rebuilt every figure it checked and found them right, and failed the version anyway: of the six conditions a proposed blueprint must meet it found five not met, and only the last, that the limits are stated, met. It made %d findings, %d of them major. The worst: the overlay allocation borrows the 17 nm machine\'s errors at the 17 nm machine\'s light, though this machine runs half again hotter, and with the heat counted the errors that were computed rather than picked already use up the whole allowance across the scan; the mask\'s height matters more at the steeper angle; the image bar\'s focus range was scaled to the stand-in optics, not the target aperture, and at the target\'s range 13 nm lines would pass with a 1.5 nm resist blur; the readings that re-zero the image were not counted against the light; and one paragraph mixed two scan speeds. The drafter reproduced %d of the referee\'s %d figures with his own code. Two findings are questions for the author, not the drafter: which focus range the image bar should use, and whether the overlay requirement should be 1.0 nm rather than 1.1. The referee judged that the chapter has not hit a genuine wall as a whole, since much of it can be repaired with models in hand, but that the parts no repair reaches, designs and instruments nobody publishes, are the same ones that stopped the 17 nm chapter. This version is kept as refereed. Every finding is in the working document and on the <a href="dossier.html">audit trail</a>.</p>' % (len(RF["findings"]), RF["grades"]["major"], RV["agree"], RV["of"]))
    body = "\n\n".join(P_)
    used = sorted(set(k for k in CARDS if 'data-c="%s"' % k in body)); assert used == sorted(CARDS), set(CARDS) - set(used)
    cj = json.dumps({k: CARDS[k] for k in used}, ensure_ascii=False, indent=1); assert '</' not in cj
    page = ('<!--edition\neyebrow: An Open Dossier · <b>EUV-001</b> · Chapter 3\ntitle: What a 13 nm EUV Scanner Would Have to Be\nbyline: Irfan Ali-Khan — Independent Researcher\nactive: lineage.html\n-->\n<!--slot:body-->\n'
            + body + '\n<!--/slot:body-->\n<!--slot:cites-->\n<!-- cite fields. who / what / src. Re-stated in full in this chapter; never a back-reference. GENERATED by blueprint13/doc13.py. -->\n<script type="application/json" id="cites-data">\n'
            + cj + '\n</script>\n<!--/slot:cites-->\n<!--slot:foot-->\n\n<footer>\n  <b>About this chapter:</b> Chapter 3 of Dossier EUV-001, on its own page. It is a living page: it stays open, is amended as the work goes on, and carries no DOI. Its arithmetic is recomputed by the verification console on <a href="index.html#verify">the front page</a>; every finding is on the <a href="dossier.html">audit trail</a>; all chapters are listed <a href="lineage.html">here</a>. This page is generated from the chapter\'s results files by blueprint13/doc13.py.\n  <br><br><span class="mono">An Open Dossier · CC BY 4.0 · AI-assistance: researched, drafted and checked by an AI system (Claude) on 12 and 13 December 2026; not yet reviewed by the author. Nothing here is ASML\'s design or budget.</span>\n</footer>\n\n<!--/slot:foot-->\n')
    return "\n".join(md), page, dict(packages=len(WP), tests=len(BT), walls=nwall)
CARDS02 = {
 "dow2013": dict(who="Dow (authors not read), J. Photopolym. Sci. Technol. 2013",
   what="A resist maker's paper on chemically amplified EUV resists reporting an acid diffusion length of 4.9 nm, fitted with a commercial stochastic resist simulator to one of its resists; the same group put EUV resists' acid diffusion at 5-10 nm. Read only as search excerpts (the journal's site refused the reader). Here it is the published figure nearest the blur of the measured resist this chapter calibrates its image bar against, and it lies above the 4.4 nm at which 13 nm lines begin to pass.",
   src="J. Photopolym. Sci. Technol. 26(5), 605-610 (2013), doi:10.2494/photopolymer.26.605"),
 "kozawa2013": dict(who="Kozawa, Santillan & Itani (2013)",
   what="A measurement of acid diffusion in line-and-space patterns printed with EUV in a standard research resist, giving a three-dimensional diffusion length of 9.5 nm for 21 nm lines. Abstract read; the definition of the length is not given there. Here, read along one axis (about 5.5 nm), it is a second published figure above the 13 nm lines' threshold.",
   src="Jpn. J. Appl. Phys. 52, 076501 (2013), doi:10.7567/JJAP.52.076501"),
 "vanschoot2022": dict(who="J. van Schoot (ASML), EUVL Workshop 2022, slides",
   what="Slides on high-NA EUV that assume, for a future 20 nm thick chemically amplified resist, a blur of 2 nm (one sigma). An assumption about a resist not yet made, not a measurement; it is the one figure read below the 13 nm lines' threshold, and it describes a different resist from the one measured in 2022.",
   src="https://euvlitho.com/2022/P3.pdf"),
 "smeets2016": dict(who="Smeets (ASML), EUVL Symposium, Hiroshima, October 2016",
   what="Slides on the industrialisation of EUV. They report 13 nm dense lines printed on the NXE:3350B prototype with a custom dipole, with about 150 nm of depth of focus in two resists (the exposure latitude behind that figure is not stated), and give the focus control of the NXE:3350B as under 70 nm and of the NXE:3400B as under 60 nm. Here they are the reason the image bar asks for 80 nm of focus, and a second measurement the image model was checked against - and fails: at the bar calibrated on the other measurement the model gives 13 nm lines no focus at all, and would need a bar of about 1.33 to give them 150 nm.",
   src="C. Smeets, ‘EUV Lithography Industrialization Progress’, International Symposium on Extreme Ultraviolet Lithography, 2016, slide 36, https://euvlsymposium.lbl.gov/pdf/2016/Oral/Mon_S3-1.pdf"),
 "mack2022": dict(who="Mack, Yannuzzi, Lorusso, Zidan, De Simone et al. (Fractilia and imec, 2022)",
   what="A paper on reading process windows from measured focus-exposure data. Its Figure 7 gives a depth of focus of 212 nm at 10 percent exposure latitude for 32 nm pitch lines printed at aperture 0.33 on imec wafers; the resist was a 30 nm chemically amplified resist with a source optimised for that pitch, and the window is PROBABILISTIC: the dose and focus range over which 99.73 percent of features stay within the line-width and line-width-roughness specifications (whose values are not given). It is the one measured window this chapter calibrates its image bar against, and that bar depends on the blur assumed for this resist, which no source read gives.",
   src="‘Probabilistic Process Window: a new approach to focus-exposure analysis’, Proc. SPIE 12053 (2022); copy read: https://static1.squarespace.com/static/60106e4f45502509466c0e52/t/628232bf6d24572a467092ff/1652699840379/SPIE+2022+Probabilistic+Process+Window.pdf"),
 "maas2018": dict(who="Maas, van Lare, Rispens & Wuister (ASML, 2018)",
   what="A study of randomness in EUV printing whose analytical model, calibrated to 30 nm half-pitch contact holes in a metal-oxide resist, gives a resist blur of 3.35 nm (a Gaussian sigma). It is the one calibrated blur figure for a named class of production resist that was read, and why this chapter keeps a 3 nm blur in its bar and prints 3.35 nm beside it.",
   src="J. Micro/Nanolith. MEMS MOEMS 17(4), 041003 (2018), doi:10.1117/1.JMM.17.4.041003"),
 "asml2023ws": dict(who="ASML (R. Maas), EUVL Workshop 2023, slides",
   what="Slides on EUV industrialisation giving the NXE:3600D's matched-machine overlay as 1.1 nm and acceptance targets for the NXE:3800E of 0.8 nm on one wafer table and 0.9 nm between matched machines, with 1.4 nm on product. They show the maker quoting one-table overlay tighter than matched overlay, which is why this chapter now asks 1.0 nm on one table. A maker's statement, not a measurement this dossier can check.",
   src="ASML, ‘EUV Industrialization’, 2023 EUVL Workshop, https://euvlitho.com/2023/P62.pdf"),
 "semianalysis2022": dict(who="Patel & Ahmad (SemiAnalysis, 21 December 2022)",
   what="An analyst's account of TSMC's 3 nm process: about 25 EUV layers in its first version, with the vias V1 and V2 and the metals M0, M1 and M2 printed by two EUV exposures each, and 28 nm as the tightest metal pitch of its 5 nm process. It does not say that the 28 nm metal is printed in a single EUV exposure, and it lists contacts among the double-exposed layers of the 3 nm process: that single-exposure lines stop near 28 nm pitch is this chapter's inference from it, not what it states. An analyst's estimate, not the maker's.",
   src="D. Patel and A. Ahmad, ‘TSMC's 3nm conundrum’, SemiAnalysis, 21 Dec 2022, https://newsletter.semianalysis.com/p/tsmcs-3nm-conundrum-does-it-even"),
}

def render():
    """Version 0.2: the requirement re-read against the typical production use, the image bar checked against a measurement, and
    the repairs of the first referee pass. Version 0.1 as refereed follows as the record."""
    R, L = load(); AN = json.load(open(os.path.join(HERE, 'anchor13.results.json'))); FX = json.load(open(os.path.join(HERE, 'fix13.results.json')))
    RF = json.load(open(os.path.join(HERE, 'referee', 'first_findings.json'), encoding='utf-8')); RV = json.load(open(os.path.join(HERE, 'review13.results.json')))
    SF = json.load(open(os.path.join(HERE, 'referee', 'second_findings.json'), encoding='utf-8')); S2 = json.load(open(os.path.join(HERE, 'second13.results.json')))
    for x in (AN, FX, RV, S2): assert x["validation_ok"]
    s1 = S2["finding1"]; s4 = S2["finding4"]; s6 = S2["finding6"]; cal = s1["calibrated"]
    RU = json.load(open(os.path.join(HERE, 'ruling13.results.json'))); assert RU["validation_ok"]
    ru2, ru5, rl, ro, rh = RU["image"]["sweep"]["0.02"], RU["image"]["sweep"]["0.05"], RU["light"], RU["overlay"], RU["heat"]
    BL = json.load(open(os.path.join(HERE, 'blur13.results.json'))); assert BL["validation_ok"]
    meas = [r for f in ("0.02", "0.05") for r in BL["rows"][f] if r["anchor_blur_nm"] > 3]; lo13, hi13 = min(r["lines13_nm"] for r in meas), max(r["lines13_nm"] for r in meas)
    md01, page01, n01 = render_v01()
    Q = FX["requirement"]; O = FX["overlay"]; Lg = FX["light"]; H = FX["heat"]; T = FX["tables"]; IM = FX["image"]; rd = O["reading"]; pr = O["pair"]
    an = IM["anchor_32nm_pitch"]; ln = IM["lines"]; ct = IM["contacts"]
    k14a, k14b, k14c, k14d = ln["14/3.00/0.02"], ln["14/3.00/0.05"], ln["14/3.35/0.02"], ln["14/3.35/0.05"]; k13 = ln["13/3.00/0.02"]
    worst = Lg["needed_W"]["a table slot idling a lot (worst listed)"]; well = Lg["needed_W"]["lots falling well"]
    picked = sum(1 for r in O["rows"] if r["status"] == "ALLOWANCE")
    WP = [
     ("Projection optics", "aperture 0.33, mask lit near 6 degrees, unobscured, design residual and figure together no worse than 0.21 nm", "the recovered Table 14 design at aperture 0.2965 and 9.3 degrees; not openable to 0.33", "no design; none public", "Y6, Y9"),
     ("Resist", "blur no more than %.0f nm (Gaussian sigma) for 14 nm lines at 5%% flare; at %.2f nm the lines hold %d nm at 2%% flare and %d nm at 5%%" % (Q["blur_nm"], Q["blur_high_nm"], k14c["cal"], k14d["cal"]), "reported production-class blur 3 to 5 nm; one calibrated metal-oxide figure, 3.35 nm", "at the edge of what is reported", "Y17, Y20"),
     ("Mask absorber", "the modelled 60 nm tantalum absorber is enough for the production pair; more contrast is the lever if the resist blurs more than 3 nm", "no contrast figure at 28 nm pitch read", "no figure", "Y7, Y20"),
     ("Light source", "%d W in band at the source's doorway, all usable, at the end of the mirrors' life, with %d readings before each lot counted" % (Lg["source_W"], Lg["readings_before_lot"]), "makers report sources above 500 W; drive laser about %.0f kW at the 2019 efficiency" % Lg["laser_kW"], "a specification on a bought-in part", "Y20, Y21"),
     ("Illuminator", "pass at least %.1f%% for the bare need and 66%% for the fifth, poles filling a fifth of the pupil; at the low end of the inferred share the worst case keeps %.1f%%" % (Lg["illuminator_floor_percent"], Lg["low_share"]["spare_worst"]), "no transmission figure; 66% is an allocation", "no design; allocation", "Y20, Y21"),
     ("Dose", "the source's own loop holds the dose to 0.35%% (3 sigma) over the shortest window, %.2f ms with fresh mirrors (%d pulses at 50 kHz)" % (Lg["dose_window_shortest"]["ms"], Lg["dose_window_shortest"]["pulses_50kHz"]), "nothing published at this power and window; the 0.35% is Chapter 2's line-width budget, not derived for 13 nm", "wall: no figure", "Y20"),
     ("Tables", "the two tables' difference between two layers within %.3f / %.3f nm (along / across)" % tuple(round(O["common_share"] * x, 3) for x in T["rows"]), "Chapter 2's 1000-seed simulation with 100 ppm of force allowance: %.3f / %.3f nm at 0.370 m/s, %.1f%% from this machine's %.3f m/s; assumed noise, not measured" % (T["rows"][0], T["rows"][1], T["within_percent"], T["speed_here"]), "simulated on assumed noise; wall", "Y20"),
     ("Mirror heaters", "carry about %.0f W with each zone steady to about %.1f mW" % (H["carried_W"], H["zone_mW"]), "SCALED x%.2f from Chapter 2's leaf heaters at the end of mirror life; the inverse scaling of the zone figure is unchecked" % H["ratio"], "no design", "Y20"),
     ("Wafer cooling plates", "about %.1f times Chapter 2's 14,800 W/m2 a plate" % H["ratio"], "scaled, not modelled", "no design", "Y20"),
     ("Mask heat model", "leave no more than Chapter 2's model leaves from %.2f-%.2f nm of raw heating" % tuple(H["mask_raw_nm"]), "scaled", "no design", "Y20"),
     ("Image re-zeroing reading", "one reading good to %.2f nm in a ten-reading average, and %d readings before the first wafer of each lot; the scale row asks %.2f nm" % (rd["one_reading_in_ten_average"], rd["readings_before_lot"], rd["scale_row_one_reading"]), "the one published figure, 1.36 nm a reading (an inference from 0.43 nm after ten wafers' averaging), %.2f times too coarse" % rd["gap"], "wall: a published figure far off", "Y16, Y20"),
     ("Mask clamping", "re-seating within %.3f nm" % [r for r in O["rows"] if r["row"].startswith("mask clamping")][0]["allotted"][0], "measured figures, 2009-2011 tools: 0.62 nm and above", "wall: a published figure far off", "Y20"),
     ("Mirror position sensors and servo", "each row about %.2f of what Chapter 2 allotted" % O["common_share"], "no published instrument holds a few picometres over a lot", "wall: no figure", "Y20"),
     ("The pair's fixed difference", "measured on device patterns and written into one mask at no fewer than 17 places; every other row then at %.3f of Chapter 2's, with the difference added as a bias" % pr["share_bias"], "Chapter 2's per-machine figure (its own optics, poles and 54 nm contacts): %.3f / %.3f nm - a stand-in" % tuple(pr["fixed_p90_at17"]), "no design", "Y20"),
     ("The other overlay causes", "each at %.3f of Chapter 2's 17 nm rows taken to this machine's heat (x%.3f) and mask angle (x%.3f)" % (O["common_share"], O["heat_factor"], O["mask_angle_factor"]), "%d rows, %d picked; none computed for 13 nm optics" % (len(O["rows"]), picked), "an allocation", "Y20"),
     ("Lens-error movement, focus and line width", "how far 14 nm lines and contacts move per nm of each lens error under their two pole settings at 0.33; focus and line-width budgets", "not computed", "not done", "Y21"),
    ]
    WALLED = {"Resist": None, "Dose": "the source's dose inside a 3 ms window at full power", "Tables": "the tables' error between two layers to hundredths of a nanometre",
              "Image re-zeroing reading": "the image's position to tenths of a nanometre per reading", "Mirror position sensors and servo": "a mirror's position to picometres over a lot",
              "Mask clamping": "a mask's seating to hundredths of a nanometre", "The pair's fixed difference": "device-pattern overlay to tenths of a nanometre at 17 places",
              "Projection optics": "a mirror's figure and a lens's wavefront to hundredths of a nanometre", "Mirror heaters": "a heated mirror's surface to hundredths of a nanometre",
              "The other overlay causes": "printed overlay to hundredths of a nanometre, row by row"}
    DEBT = {"Mask absorber": "actinic aerial-image measurement of a mask exists (a 2025 maker's press release was found, not read): READING DEBT, not a wall", "Resist": "resist blur is fitted from printed patterns in published work; no measurement figure for a production resist was read: READING DEBT"}
    BT = []
    for name, need, have, state, ids in WP:
        if name == "Lens-error movement, focus and line width": continue
        cls = ("AT A WALL: " + WALLED[name]) if WALLED.get(name) else (DEBT[name] if name in DEBT else "runnable in the drafter's judgement; no instrument named, none on file")
        BT.append(("CT-%02d" % (len(BT) + 1), name, need, cls))
    BT.append(("CT-%02d" % (len(BT) + 1), "The %d picked overlay rows" % picked, "each picked row is a requirement on a subsystem with the allotted figure as its mark", "AT A WALL: no instrument read measures any of them at its allotted size"))
    nwall = sum(1 for t in BT if t[3].startswith("AT A WALL"))
    md = []; A = md.append
    A("# Chapter 3 working document, version 0.2: what a 13 nm-class EUV machine would have to be")
    A("")
    A("**A requirement re-read against what 0.33-aperture machines print in production, an allocation against it, and %d open work packages. Not a blueprint, not a design of a machine, and not ASML's design or budget.** Generated by `blueprint13/doc13.py` from the results files of this folder and the ledger; do not edit by hand. Version 0.1 failed its first referee pass; version 0.2 repaired what that pass found and **FAILED its second referee pass (%s)**; it is kept AS REFEREED, with the findings in section 0. Version 0.1 as refereed is kept below as the record." % (len(WP), SF["date"]))
    A("")
    A("## Status of version 0.2")
    A("")
    A("- **AUTHOR'S RULING (2026-12-14), after the second review: the requirement is 13 nm lines again** - the resolution the maker states for these machines - with the image judged at the best published resist blur, 3.35 nm (%s). Under it 13 nm lines are UNDETERMINED with a threshold: they pass if the one measured window's own resist blurred by %.1f nm or more, which no source states; every published figure for such resists read lies above it (%s), so they are EXPECTED to pass, not shown to. The source the reachable repairs ask for is %d W. See 'After the second review' below section 0; nothing of it has been reviewed." % (lab(L, "Y24"), ru5["anchor_blur_where_13nm_passes"], lab(L, "Y27"), rl["source_W"]))
    A("- **SECOND REFEREE PASS (%s): version 0.2 FAILED - %d findings (%d major, %d moderate, %d minor); the referee scored P1-P5 NOT MET, P6 MET. It is kept AS REFEREED, not reworked: everything below section 0 is the text the referee read, and section 0 says what in it is withdrawn.** The drafter reproduced %d of the referee's %d figures with his own code (%s). The image result of version 0.2 - '14 nm lines pass at a 3 nm blur, 13 nm lines fail at every blur' - is WITHDRAWN: it is UNDETERMINED, because it hangs on the blur of the anchor measurement's own resist, which no source read gives." % (SF["date"], len(SF["findings"]), SF["grades"]["major"], SF["grades"]["moderate"], SF["grades"]["minor"], S2["agree"], S2["of"], lab(L, "Y22")))
    A("")
    A("- **The requirement was re-read AFTER version 0.1 failed its review**, at the author's direction of 2026-12-13 ('do deep research on what the typical use case is, and use that to decide how to fix this'). The decisions are the drafter's under that direction (%s); each is printed with the facts against it, and every figure under the old requirement is printed beside the new one." % lab(L, "Y19"))
    A("- The production pair - 14 nm lines over contacts at 36-40 nm pitch - passes the image bar only at a resist blur of 3 nm; 13 nm lines (the maker's resolution) do not pass at any reported blur. Overlay is an allocation that asks every one of %d causes to be %.2f of what the 17 nm design reached. Light needs %d W. None of the %d work packages has a design." % (len(O["rows"]), O["common_share"], Lg["source_W"], len(WP)))
    A("")
    A("## 0. What the second referee pass found (%s)" % SF["date"])
    A("")
    A("A fresh AI session read version 0.2 as a hostile referee, read-only, with its own code. Its report, findings, figures and scripts are kept whole in `blueprint13/referee/` (`second_report.md`, `second_findings.json`, `second_figures.json`, `second_*.py`); the drafter's reruns are `blueprint13/second13.py` (%s). The title's '13 nm-class' names the class of machine (the maker's stated resolution), not a result: nothing here shows 13 nm lines printed, and nothing now shows 14 nm lines printed either." % lab(L, "Y22"))
    A("")
    A("| # | Grade | Finding | Bears on |")
    A("|---|---|---|---|")
    for x in SF["findings"]: A("| %d | %s | %s | %s |" % (x["n"], x["grade"], x["finding"], x["p"]))
    A("")
    A("**The image, recalibrated as the referee did and reproduced (%s).** With one blur and one flare for the anchor (32 nm pitch lines, 212 nm) and for the requirement:" % lab(L, "Y22"))
    A("")
    A("| Blur, flare | Bar that reproduces 212 nm | 14 nm lines at that bar (need 80 nm) | 13 nm lines at that bar |")
    A("|---|---|---|---|")
    for k, v in cal.items():
        b, f = k.split("/"); A("| %s nm, %.0f%% | %.3f | %d nm: fails | %d nm: fails |" % (b, 100 * float(f), v["bar"], v["lines14_nm"], v["lines13_nm"]))
    A("")
    A("If instead the anchor's chemically amplified resist blurs by 4 nm (inside the 3-5 nm reported) and the requirement keeps 3 nm, the bar is %.3f and 14 nm lines hold %d nm, 13 nm lines %d nm: both PASS; with the anchor at 5 nm, 13 nm lines hold %d nm. The 2016 report of 13 nm lines with about 150 nm of focus needs a bar of %.3f at 3.35 nm and 5%%, against %.3f from the 2022 anchor: the two measurements disagree by about half a unit of steepness. **So the image result is undetermined: whether 14 nm, or even 13 nm, lines pass turns on the blur of the anchor's resist, which no source read gives.** The anchor itself was misread in version 0.2: Mack et al. used a 30 nm chemically amplified resist with a source optimised for 32 nm pitch, and their window is PROBABILISTIC (99.73%% of features within the line-width and line-width-roughness specifications), not a +-10%% mean-width window (the drafter confirmed this from the stored copy)." % (s1["anchor_4nm_requirement_3nm"]["bar"], s1["anchor_4nm_requirement_3nm"]["lines14_nm"], s1["anchor_4nm_requirement_3nm"]["lines13_nm"], s1["anchor_5nm_requirement_3nm"]["lines13_nm"], S2["finding2"]["bar_for_150nm"], cal["3.35/0.05"]["bar"]))
    A("")
    A("**The reading and the light (%s).** The binding reading is the scale row: one reading good to %.3f nm in a ten-reading average, %.2f times finer than the one published figure (not 1.74); %d readings before the first wafer of each lot (not 31); worst need %.3f-%.3f W; a fifth to spare at the end of mirror life needs %.1f W, so **%d W** (not 580); at 580 W the worst case keeps %.1f%%, %.1f%% at the low end of the inferred share. A sensor that met the scale row's own figure would need only %d readings. **Heat:** one operating state at 580 W puts end of mirror life at %.3f of Chapter 2's (not %.3f): heaters about %.1f W, zones about %.2f mW. **Contacts** carry no lens error and no jitter in this model; at +-50 nm and 5%% flare, 36 nm pitch: %.2f / %.2f / %.2f at 3.0 / 3.35 / 4.0 nm blur. **Ledger Y18** printed the two anchors' figures swapped; corrected." % (lab(L, "Y22"), s4["scale_row_one_reading_nm"], s4["gap"], s4["readings_before_lot"], *s4["need_worst_W"], s4["source_exact_W"], s4["source_W"], s4["spare_at_580_pct"], s4["spare_low_share_pct"], s4["readings_if_sensor_meets_it"], s6["ratio_consistent"], s6["ratio_used"], s6["heaters_eol_W"], s6["zone_eol_mW"], S2["finding11"]["36/3"], S2["finding11"]["36/3.35"], S2["finding11"]["36/4"]))
    A("")
    A("**The requirement (finding 3, accepted).** Version 0.2's re-read moved the requirement after version 0.1 failed in exactly the three ways the image pass needed - lines 13 -> 14 nm, bar 2.0 -> 1.8, focus 100 -> 80 nm - and with any one of them undone the lines fail. However it was argued, that is a widened tolerance in substance (%s). The research behind it stands as research (%s, %s); **the lines, bar and focus parts of that ruling count toward nothing until the author rules on them himself**, with the figures above in front of him. The one tightening, overlay 1.0 nm on one table, stands. Even on its own terms the image kept %.1f%%, not a fifth." % (lab(L, "Y19"), lab(L, "Y17"), lab(L, "Y23"), S2["finding3"]["image_spare_pct"]))
    A("")
    A("**The referee's wall judgement, accepted:** " + SF["wall"] + " As the author asked for Chapter 3, the cycle stops after this pass: nothing is reworked and nothing is scheduled.")
    A("")
    A("**What may not be said** (the referee's list, accepted): that the production pair passes the image bar at a 3 nm blur as a calibrated result; that 13 nm lines fail at every blur reported, or that the resist is the binding part; that the image model was checked against two measurements (it fails the 2016 one); that the anchor's resist was not stated; that the image keeps a fifth; that the re-read requirement only tightened overlay; that one reading must be 1.74 times finer than published, or that 31 readings and 580 W keep a fifth; that every row must be 0.575 of Chapter 2's, or 0.57 of what the 17 nm design reached (0.853 for the heat rows, 0.896 for mask height); 'ten heat rows' (nine are scaled); that the heat figures describe one operating state; that the contacts pass with every allowance; that 28 nm pitch is the reported production single-exposure floor (an inference, %s); any figure of Y18 as first written; that the checker guards anything but text against results." % lab(L, "Y23"))
    A("")
    A("## After the second review: the author's ruling (2026-12-14) and the work it asked for")
    A("")
    A("Asked whether 14 nm lines 'do it' or the chapter keeps working at 13 nm, the author ruled: 'yes, set the target at 13'. The question put to him was 13 nm lines as the machine's requirement, judged with the best published resist (%s). The resist is not part of the machine, so the image is judged at the blur of the best published production-class resist: a Gaussian sigma of 3.35 nm, calibrated by the maker on a metal-oxide resist; it is the only calibrated figure read, and figures for chemically amplified resists are assumed in print at 2.5-5 nm. Focus stays 80 nm and overlay 1.0 / 1.1 nm. The drafter has NOT confirmed from any source that the maker states its 13 nm rating this way. Everything below is computed by `blueprint13/ruling13.py` (%s) and has had no review." % (lab(L, "Y24"), lab(L, "Y25")))
    A("")
    A("**The image.** At 3.35 nm blur 13 nm lines hold no focus at the old bar 2.0. The bar is now calibrated on the one measured window (32 nm pitch lines, 212 nm of focus) at the same flare and with that measurement's own resist blur, which no source gives - so that blur is swept:")
    A("")
    A("| Blur of the measured resist | Bar (2% flare) | 13 nm lines, 2% (need 80 nm) | Bar (5% flare) | 13 nm lines, 5% |")
    A("|---|---|---|---|---|")
    for a_, b_ in zip(ru2["rows"], ru5["rows"]):
        A("| %.2f nm | %.3f | %d nm: %s | %.3f | %d nm: %s |" % (a_["anchor_blur_nm"], a_["bar"], a_["lines13_nm"], "passes" if a_["passes"] else "fails", b_["bar"], b_["lines13_nm"], "passes" if b_["passes"] else "fails"))
    A("")
    A("**13 nm lines pass once the measured chemically amplified resist blurred by %.1f nm or more, and keep a fifth from %.1f nm.** The 2016 report of 13 nm lines with about 150 nm of focus implies a bar of %.3f / %.3f (2%% / 5%% flare); the 2022 window reaches that bar only if its resist blurred a little more than 5 nm - so the two measurements agree with each other only then, and then 13 nm lines pass. That is the strongest statement the evidence allows: UNDETERMINED, with a threshold that sits inside the range assumed in print, and one published number (the blur of a named chemically amplified resist) would settle it." % (ru5["anchor_blur_where_13nm_passes"], max(ru2["anchor_blur_for_a_fifth"], ru5["anchor_blur_for_a_fifth"]), ru2["bar_from_2016_report"], ru5["bar_from_2016_report"]))
    A("")
    A("**What is published on that blur (%s, %s).** No source gives the blur of the measured resist. Published figures for chemically amplified EUV resists, each taken as that resist's Gaussian blur:" % (lab(L, "Y26"), lab(L, "Y27")))
    A("")
    A("| Published figure | Taken as | Bar (2% / 5% flare) | 13 nm lines, 2% / 5% (need 80 nm) |")
    A("|---|---|---|---|")
    for a_, b_ in zip(BL["rows"]["0.02"], BL["rows"]["0.05"]):
        A("| %s | %.2f nm | %s / %s | %s / %s nm |" % (a_["source"], a_["anchor_blur_nm"], ("%.3f" % a_["bar"]) if a_["bar"] else "-", ("%.3f" % b_["bar"]) if b_["bar"] else "-", a_["lines13_nm"], b_["lines13_nm"]))
    A("")
    A("**Every measured or fitted figure read lies above the threshold, and with any of them 13 nm lines hold %d-%d nm of focus - expected to pass with a fifth to spare; only the 2 nm assumed for a future high-NA resist gives none.** That is an expectation, not a result: a published 'diffusion length' is not shown to equal the model's Gaussian blur, which also lumps in electron spread and development; the figures belong to 2013 resists, not the one measured in 2022, and resists have improved since, which would lower the blur toward the threshold; and the image model uses a thin mask. One calibrated blur for the measured resist would settle it." % (lo13, hi13))
    A("")
    A("**The light, the readings and the overlay share, on one basis (second review, finding 4).** The readings before each lot are now set by the binding row (the scale across the scan), and the source is iterated with the heat it brings into the overlay rows until it stands still: %d readings before the first wafer of a lot; one reading good to %.3f nm in a ten-reading average, %.2f times finer than the one published figure; **source %d W** (laser %.1f kW at the 2019 efficiency); the worst listed case keeps %.1f-%.1f%%, %.1f%% at the low end of the inferred share (not a fifth); scan %.3f / %.3f m/s; shortest dose window %.2f ms (%d pulses at 50 kHz). Overlay at that heat: layers alike %.3f / %.3f nm, unlike %.3f / %.3f nm, against 0.80 nm with a fifth to spare; every row must come to %.3f of its stand-in - %.3f of Chapter 2's for the heat rows, %.3f for mask height, %.3f for the rest." % (rl["readings_before_lot"], rl["scale_row_one_reading_nm"], rl["gap_vs_published"], rl["source_W"], rl["laser_kW"], rl["spare_worst"][0], rl["spare_worst"][1], rl["low_share"]["spare_worst"], rl["speed"]["fresh"], rl["speed"]["end_of_life"], rl["dose_window_shortest"]["ms"], rl["dose_window_shortest"]["pulses_50kHz"], ro["alike"][0], ro["alike"][1], ro["unlike"][0], ro["unlike"][1], ro["common_share"], ro["heat_rows_of_chapter2"], ro["mask_height_of_chapter2"], ro["other_rows_of_chapter2"]))
    A("")
    A("**Heat on one operating point (finding 6).** Scaled from Chapter 2's matching states in proportion to the light on the wafer, not modelled: fresh mirrors %.1f W carried, each zone steady to %.2f mW (binding); end of mirror life %.1f W, %.2f mW; the mask heating model must take out %.1f%%." % (rh["fresh"]["carried_W"], rh["fresh"]["zone_mW"], rh["end_of_life"]["carried_W"], rh["end_of_life"]["zone_mW"], rh["mask"]["correction_needed_percent"]))
    A("")
    A("**Still as refereed:** no package has a design; the tests and their marks; the contacts carry no lens error or jitter; the checker guards text against results only. Version 0.2's sections below keep their 14 nm wording as the record of what the second review read.")
    A("")
    A("## 1. What 0.33-aperture machines print in production (%s)" % lab(L, "Y17"))
    A("")
    A("Read from trade press, analysts and conference slides; no foundry paper or production pupil could be read. Single-exposure lines stop near **28 nm pitch (14 nm lines)**; 26 nm pitch (13 nm lines) is not reported in single-exposure production, and TSMC's first 3 nm process printed its tightest vias and metals (V1, V2, M0, M1, M2) with two EUV exposures each. The critical layers are tight metal lines and vias or contacts at about 32-40 nm pitch, in roughly equal measure. Reported resist blur is a Gaussian sigma of about 3-5 nm (one calibrated metal-oxide figure: 3.35 nm). Two depth-of-focus figures are published: 212 nm at 10% exposure latitude for 32 nm pitch lines, and about 150 nm for 13 nm lines on the NXE:3350B prototype (latitude not stated); focus control is given as under 60 nm on the NXE:3400B. The maker quotes one-table overlay tighter than matched overlay on every machine that gives both (NXE:3400C 1.4 / 1.5 nm; NXE:3800E <= 0.8 / <= 0.9 nm); the NXE:3600D's matched figure is 1.1 nm, its one-table figure was not found. The full report: `expedition/research_notes/typical_use_13nm_2026-12-13.md`.")
    A("")
    A("## 2. The requirement, re-read (%s)" % lab(L, "Y19"))
    A("")
    A("| What | Version 0.2 | Version 0.1 | Why, and the fact against |")
    A("|---|---|---|---|")
    A("| Lines | %.0f nm (28 nm pitch) over contacts at %.0f-%.0f nm pitch - the production pair; %.0f nm lines kept as a rating case, scored, not required | 13 nm | the finest single exposure reported; AGAINST: chosen after 13 nm failed |" % (Q["lines_nm"], *Q["contacts_pitch_nm"], Q["rating_case_nm"]))
    A("| Focus | %.0f nm | 100 nm | Chapter 2's rule applied at 0.33 (finding 3), 20 nm above the maker's 60 nm focus control; AGAINST: it eases the bar |" % Q["focus_nm"])
    A("| Image bar | steepness %.1f, calibrated so the model reproduces the measured 212 nm window | 2.0 | the old bar forbids lines production prints; AGAINST: one anchor, its tolerance and resist not stated |" % Q["bar"])
    A("| Blur | %.0f nm (%.2f nm beside) | 3 nm | low end of the 3-5 nm reported |" % (Q["blur_nm"], Q["blur_high_nm"]))
    A("| Overlay, one table | %.1f nm (%.2f nm with a fifth) | 1.1 nm | the maker's one-table figure is the tighter one; TIGHTER than before |" % (Q["overlay_one_nm"], O["target"]))
    A("| Overlay, matched | %.1f nm | - | the NXE:3600D's figure |" % Q["overlay_matched_nm"])
    A("| The pair of unlike layers | machine's part against %.1f nm; whole pair against %.1f nm on product; counted under neither | the same against 1.1 / 1.7 | the scoring is the author's |" % (Q["overlay_one_nm"], Q["product_nm"]))
    A("| Rating | %.0f wafers an hour at %.0f mJ/cm2 | the same | research doses for these layers are 33-45 mJ/cm2 |" % (Q["rating_wph"], Q["rating_dose_mJ"]))
    A("")
    A("## 3. The image model checked against a measurement (%s)" % lab(L, "Y18"))
    A("")
    A("For 32 nm pitch lines at blur 3.35 nm and 5%% flare, the model gives %d nm of focus above the old bar, %d nm above steepness 1.0 (which is what 10%% exposure latitude at +-10%% width means on the model's image, NILS %.3f), and %d nm above %.1f - against 212 nm measured. So the old bar forbids what production prints, and the published criterion read literally lets the model claim far more focus than was measured: the model leaves something out. The bar is set where the model meets the measurement, %.1f, and applied with every allowance on." % (an["range_p5"]["2.0"], an["range_p5"]["1.0"], AN["nils_for_10pct"], an["range_p5"]["1.8"], Q["bar"], Q["bar"]))
    A("")
    A("| Case | Steepness in focus | Focus above %.1f (need %.0f) | Above the old 2.0 (need 100) |" % (Q["bar"], Q["focus_nm"]))
    A("|---|---|---|---|")
    for key, v in ln.items():
        hp, b, f = key.split("/"); A("| %s nm lines, blur %s nm, flare %.0f%% | %.2f | %d nm: %s | %d nm: %s |" % (hp, b, 100 * float(f), v["in_focus"], v["cal"], "passes" if v["passes_cal_80"] else "fails", v["old"], "passes" if v["passes_old_100"] else "fails"))
    for p, c in ct.items(): A("| contacts at %s nm pitch, four poles (thin mask) | %.2f | at 50 nm of defocus %.2f with every allowance: %s (bar 2.0) | |" % (p, c["in_focus"][0], c["allowances_50nm"][0], "passes" if c["passes"] else "fails"))
    A("")
    A("## 4. Light, from the start of a lot, one operating point (%s, %s)" % (lab(L, "Y20"), lab(L, "Y21")))
    A("")
    A("The chain of eight factors is version 0.1's, each counted once (0.519%% of the doorway's light reaches the wafer; 66%% for the illuminator is an allocation). Now counted: %d readings before the first wafer of each lot (%.3f-%.3f s a wafer). Needed: %.3f-%.3f W with lots falling well, %.3f-%.3f W in the worst listed case. A fifth to spare at the end of the mirrors' life needs a ceiling of %.3f W and **a source of %d W in band** (version 0.1: %d W; drive laser about %.0f kW). Spare in the worst case %.1f%% to %.1f%%; at the low end of the inferred share (0.49%%) %.1f%% - NOT a fifth there. Operating policy: the source runs at full power and the scan slows as the mirrors lose light, %.3f m/s fresh to %.3f m/s at the end of life; the dose window is shortest with fresh mirrors, %.2f ms and %d pulses." % (Lg["readings_before_lot"], *Lg["lot_cost_s"], *well, *worst, Lg["ceiling_for_fifth_W"], Lg["source_W"], Lg["source_v01_W"], Lg["laser_kW"], *Lg["spare_worst"], Lg["low_share"]["spare_worst"], Lg["speed"]["fresh"], Lg["speed"]["end_of_life"], Lg["dose_window_shortest"]["ms"], Lg["dose_window_shortest"]["pulses_50kHz"]))
    A("")
    A("Heat, SCALED x%.3f from Chapter 2's leaf heaters at the end of mirror life (not modelled): heaters carry about %.0f W, zones steady to about %.1f mW (inverse scaling unchecked); the mask's raw heating %.2f-%.2f nm. Tables: Chapter 2's 1000-seed figures with its 100 ppm force allowance, one exposure %.3f / %.3f nm, between two layers %.3f / %.3f nm, at 0.370 m/s (%.1f%% from this machine's speed)." % (H["ratio"], H["carried_W"], H["zone_mW"], *H["mask_raw_nm"], T["wafer_one"], T["mask_one"], T["rows"][0], T["rows"][1], T["within_percent"]))
    A("")
    A("## 5. The overlay allocation, rows at this machine's heat and mask angle (%s)" % lab(L, "Y20"))
    A("")
    A("Chapter 2's 34 rows remain a STAND-IN; now the ten heat rows are taken at this machine's light (x%.3f) and the mask-height row at 6 degrees (x%.3f) before anything is allotted. They give %.3f / %.3f nm alike, %.3f / %.3f nm unlike. For %.2f nm every row must be **%.3f of Chapter 2's** (version 0.1: 0.655 against 0.88). The 16 rows not picked alone give %.3f / %.3f nm: more than the whole allowance, so squeezing only the picked rows cannot do it. The reading allotted %.3f nm needs %d readings before the first wafer and, in steady running, one reading good to %.3f nm in a ten-reading average (%.2f times finer than the one published figure); the scale row asks %.3f nm. The pair, with Chapter 2's per-machine fixed difference added as a BIAS: every row at %.3f of Chapter 2's (%.3f in quadrature); the whole pair is then %.3f-%.3f / %.3f-%.3f nm against %.2f." % (O["heat_factor"], O["mask_angle_factor"], *O["alike_at13"], *O["unlike_at13"], O["target"], O["common_share"], *O["held_at13"], rd["allotted"], rd["readings_before_lot"], rd["one_reading_in_ten_average"], rd["gap"], rd["scale_row_one_reading"], pr["share_bias"], pr["share_quadrature"], *pr["whole_at_bias_share"][0], *pr["whole_at_bias_share"][1], Q["product_nm"] * 0.8))
    A("")
    A("| Row (Chapter 2's cause) | Type | Chapter 2 (nm) | At this machine (nm) | Allotted (nm) | Taken as |")
    A("|---|---|---|---|---|---|")
    for r in O["rows"]: A("| %s | %s | %.3f / %.3f | %.3f / %.3f | %.3f / %.3f | %s |" % (r["row"], r["status"].lower(), *r["chapter2"], *r["at13"], *r["allotted"], r["scaled"] or "as Chapter 2"))
    A("")
    A("## 6. The %d work packages, none with a design" % len(WP))
    A("")
    A("| Package | What it must meet | What is in hand | State | Ledger |")
    A("|---|---|---|---|---|")
    for w in WP: A("| %s | %s | %s | %s | %s |" % w)
    A("")
    A("## 7. Build tests: %d, of which %d at a wall" % (len(BT), nwall))
    A("")
    A("One test per package (the lens-error package is a computation, not a test), plus one for the picked overlay rows. A pass mark is the package's number; none has been set on simulated tests (the tables' marks of Chapter 2, set that way, are 0.149 / 0.084 nm at 0.370 m/s). A test AT A WALL needs a measurement no instrument read shows can be made; READING DEBT means an instrument is reported and was not read.")
    A("")
    A("| Test | Package | Pass mark | Class |")
    A("|---|---|---|---|")
    for t in BT: A("| %s | %s | %s | %s |" % t)
    A("")
    A("## 8. The proposal test")
    A("")
    A("| Condition | The second referee's score of version 0.2 | The drafter's reading of version 0.2, before that review | The first referee's score of version 0.1 |")
    A("|---|---|---|---|")
    for p, txt in (("P1 Complete", "NOT MET. None of the %d packages has a design." % len(WP)), ("P2 Closes with a fifth to spare", "NOT MET. The image holds only at a 3 nm blur; overlay is an allocation on a stand-in; dose is open; light keeps a fifth only at the allotted illuminator share; focus and line width are not computed."),
                   ("P3 One set of numbers", "Not claimed. Version 0.1's contradictions are repaired by computing from one state; no referee has read version 0.2."), ("P4 Feedback hooks", "NOT MET. %d of the %d tests are at a wall." % (nwall, len(BT))),
                   ("P5 No contradiction found by a fresh referee", "NOT YET RUN on version 0.2."), ("P6 Limits stated", "Stated.")):
        A("| %s | %s | %s | %s |" % (p, SF["scores"][p[:2]], txt, RF["scores"][p[:2]]))
    A("")
    A("## 9. What is not claimed")
    A("")
    for s_ in ("that a 13 nm machine, or a 14 nm one, can be built from this document", "that any budget closes", "that any figure here is ASML's design or budget", "that the overlay rows are figures for this machine's optics (they are Chapter 2's, scaled for heat and mask angle)",
               "that the heat figures are modelled", "that the 66% illuminator share is sourced", "that the calibrated bar is more than one anchor deep", "that the re-read requirement was fixed before any result: it was made after version 0.1 failed",
               "that the pair of unlike layers keeps a fifth under either scoring", "that a built machine would compete (the author's FORECAST)"): A("- " + s_)
    A("")
    A("# History: version 0.1 as refereed (the record)")
    A("")
    for line in md01.split("\n"):
        A(("#" + line) if line.startswith("#") else line)
    # ----------------------------------------------------------------- the page
    CARDS_ALL = dict(CARDS, **CARDS02)
    def chip(k, t): return '<button class="cite" data-c="%s">%s</button>' % (k, t)
    P_ = []
    P_.append('<p class="abstract"><b>Chapter 3 — what a 13-nanometre-class machine would have to be. Working draft, version 0.2, produced by an AI system and not yet reviewed by the author; version 0.1 failed its first hostile review and version 0.2 failed its second (section 20), which withdrew its image result; the author then set the target at 13 nm lines (section 21).</b> The question: if someone set out to build an EUV scanner of aperture 0.33 that prints what such machines print in production, what would each part have to reach? The answer here is not a design: a requirement, read from what fabs are reported to print, an allocation of every error against it, and %d work packages, each with the number it must meet and none with a design. Every vendor and analyst figure is someone else\'s statement, not a measurement this dossier can check. Nothing here is ASML\'s design or budget.</p>' % len(WP))
    P_.append('<div class="kicker teal">CHAPTER 3 · WHAT A 13 nm-CLASS MACHINE WOULD HAVE TO BE</div>')
    P_.append('<h2><span class="num">14</span>WHAT THESE MACHINES ARE USED FOR</h2>')
    P_.append('<p>The maker states a resolution of 13 nm for its machines of aperture 0.33 %s. Production uses them a little more gently. By an analyst\'s account of TSMC\'s processes, the tightest metal lines printed in one exposure sit at about 28 nm pitch, that is 14 nm lines, and the first 3 nm process printed its tightest metals and vias with two exposures each %s. The layers that matter are tight metal lines and the vias and contacts between them, at about 32 to 40 nm pitch. So this version asks the machine to print the production pair - 14 nm lines over contacts at 36 to 40 nm pitch - and keeps 13 nm lines as a rating case, scored but not required. That choice was made after version 0.1 failed its review, at the author\'s direction to set the requirement by the typical use, and it is recorded as such.</p>' % (chip("asml3400c", "ASML NXE:3400C"), chip("semianalysis2022", "SemiAnalysis ’22")))
    P_.append('<p>Overlay, the accuracy with which one layer lands on the one below, is asked tighter than before. The maker gives 1.1 nm for two matched NXE:3600D machines %s, and quotes one-table figures tighter than matched ones on every machine where it gives both: 0.8 against 0.9 nm on its newest %s. So two layers printed on one wafer table must land within 1.0 nm, with a fifth to spare. The pair a chip uses is scored two ways and counted under neither until the author rules. The rating stays 120 wafers an hour at 30 mJ/cm², three quarters of the NXE:3600D\'s 160 %s.</p>' % (chip("smeets2022", "Smeets ’22"), chip("asml2023ws", "ASML ’23"), chip("asml3600d", "ASML NXE:3600D")))
    P_.append('<h2><span class="num">15</span>THE IMAGE, CHECKED AGAINST A MEASUREMENT</h2>')
    P_.append('<div class="openclaim"><b>Withdrawn by the second review (section 20).</b> This section is version 0.2 as its reviewer read it. Its conclusion, that 14 nm lines pass at a 3 nm blur and 13 nm lines fail at every blur, does not survive a consistent calibration: the result is undetermined.</div>')
    P_.append('<p>Version 0.1 judged the image by a steepness of 2.0 after the resist\'s blur. By that bar even the 14 nm lines production prints would be impossible at a 3 nm blur, and real resists are reported to blur by 3 to 5 nm %s. A bar that forbids what fabs do is wrong, so it was checked against the one published measurement of a process window: 212 nm of focus at 10 percent exposure latitude for 32 nm pitch lines %s. Read literally, that criterion lets this model claim %d nm, far more than was measured; the steepness at which the model reproduces the measurement is about %.1f, and that is the bar now, applied with every allowance on and over %d nm of focus - the 140 nm asked of the 17 nm machine at aperture 0.25, scaled by the square of the apertures, and 20 nm more than the maker\'s focus control of under 60 nm %s. The bar rests on one measurement whose tolerance and resist were not stated in what was read.</p>' % (chip("maas2018", "Maas ’18"), chip("mack2022", "Mack ’22"), an["range_p5"]["1.0"], Q["bar"], Q["focus_nm"], chip("smeets2016", "Smeets ’16")))
    P_.append('<p>Against it, with perfect optics at the target and 0.21 nm of lens error, the 14 nm lines hold %d nm of focus at a 3 nm blur and 5 percent flare, and %d nm at 2 percent flare: they pass. At a blur of 3.35 nm they hold %d and %d nm and fail. Contacts at 36 and 40 nm pitch under four poles pass. Lines of 13 nm fail at every blur reported; the 150 nm once printed with them on a prototype %s used a criterion that was not stated. So the resist is the binding part: the machine works only with a resist at the sharp end of what is reported.</p>' % (k14b["cal"], k14a["cal"], k14c["cal"], k14d["cal"], chip("smeets2016", "Smeets ’16")))
    P_.append('<h2><span class="num">16</span>LIGHT, SPEED AND HEAT</h2>')
    P_.append('<p>Light is counted as a chain of eight factors, each once, with the illuminator\'s 66 percent an allocation; the illuminator\'s poles fill a fifth of the pupil, where the makers say no light is lost %s. Counted from the start of every lot, with %d readings before the first wafer and every per-wafer cost, a fifth to spare when each mirror has lost one part in a hundred %s needs <b>%d watts in band</b> from the source, and a drive laser of about %.0f kilowatts at the efficiency of 2019 %s. At the low end of the share of light the dossier infers for real machines, the spare falls to %.0f percent, not a fifth. The source runs at full power; the scan slows as the mirrors age, so the shortest dose window is %.1f milliseconds with fresh mirrors, and whether a source holds its dose over so short a window is unpublished. The mirror heaters would carry about %.0f watts with each zone steady to about %.1f milliwatts, figures scaled from the 17 nm machine\'s heat model, not modelled. None of these has a design.</p>' % (chip("bilski2019", "Bilski ’19"), Lg["readings_before_lot"], chip("vankampen2016", "van Kampen ’16"), Lg["source_W"], Lg["laser_kW"], chip("fomenkov2019", "Fomenkov ’19"), Lg["low_share"]["spare_worst"], Lg["dose_window_shortest"]["ms"], H["carried_W"], H["zone_mW"]))
    P_.append('<h2><span class="num">17</span>OVERLAY: EVERY ERROR LITTLE MORE THAN HALF</h2>')
    P_.append('<p>No machine of this class has been designed here, so its overlay errors are not computed. The %d error sources found for the 17 nm machine stand in for them, now taken at this machine\'s heavier heat and steeper mask angle before anything is shared out. To keep a fifth under 1.0 nm every one must be <b>%.2f of what the 17 nm design reached</b>; the computed sources alone already use more than the whole allowance across the scan. The reading that re-zeroes the image must be good to %.2f nm in an average of ten, %.1f times finer than the one published figure, which is itself this dossier\'s inference from a mask-alignment reading on an older kind of machine %s, and it must be taken %d times before every lot. A mask must re-seat on its clamp within %.2f nm; the only measurements read are 0.62 nm and above %s. For the pair of layers a chip uses, every error must be %.2f of the 17 nm figure.</p>' % (len(O["rows"]), O["common_share"], rd["one_reading_in_ten_average"], rd["gap"], chip("pmj2019", "PMJ ’19"), rd["readings_before_lot"], [r for r in O["rows"] if r["row"].startswith("mask clamping")][0]["allotted"][0], chip("lee2011", "Lee ’11"), pr["share_bias"]))
    P_.append('<h2><span class="num">18</span>WHERE THIS CHAPTER STANDS</h2>')
    P_.append('<p>Version 0.2 is a requirement read from what fabs print, an allocation against it and %d work packages, each with the number it must meet, none with a design. The only optics in hand are a recovered patent design of aperture 0.30 %s that cannot be opened to 0.33. Of %d build tests, %d need a measurement no instrument read shows can be made. Against the dossier\'s proposal test it meets no condition but the last, that its limits are stated. It has had no review; the first review, of version 0.1, is below. The working document, with every table, is <a href="https://github.com/m4gr4th34/dossier-EUV-001/blob/main/blueprint13/SPEC13.md">blueprint13/SPEC13.md</a>.</p>' % (len(WP), chip("hudyma2008", "Hudyma ’08"), len(BT), nwall))
    P_.append('<h2><span class="num">19</span>THE FIRST REVIEW, OF VERSION 0.1</h2>')
    P_.append('<p>A fresh AI session read version 0.1 as a hostile referee, with its own code and no stake in the result. It rebuilt every figure it checked and found them right, and failed the version anyway: of the six conditions a proposed blueprint must meet it found five not met. It made %d findings, %d of them major: the overlay allocation borrowed the 17 nm machine\'s errors at that machine\'s lighter heat; the mask\'s height matters more at the steeper angle; the image bar\'s focus range had been scaled to the stand-in optics rather than the target aperture; the readings that re-zero the image were not counted against the light; one paragraph mixed two scan speeds; and the build tests did not follow the chapter\'s own rules. It also found the overlay requirement of 1.1 nm the loosest reading the sources allow. The drafter reproduced %d of the referee\'s %d figures with his own code. Version 0.2 answers those findings as sections 14 to 17 describe. Version 0.1 as refereed, and every finding, are in the working document and on the <a href="dossier.html">audit trail</a>.</p>' % (len(RF["findings"]), RF["grades"]["major"], RV["agree"], RV["of"]))
    P_.append('<h2><span class="num">20</span>THE SECOND REVIEW, OF VERSION 0.2</h2>')
    P_.append('<p>A second fresh AI session read version 0.2 as a hostile referee and failed it too: five of the six conditions not met, and only the last, that the limits are stated, met. It made %d findings, %d of them major, and the drafter reproduced %d of its %d figures with his own code. The worst concerns the image. Version 0.2 had set its bar by making the model reproduce the one measured process window, but it did so assuming one resist blur for the measurement and then applied the bar at a sharper blur. Done consistently, with the same blur and flare for the measurement and the machine, the 14 nm lines hold only %d to %d nm of focus against the %d needed, and fail. Yet if the measured resist blurred by 4 nm, within what is reported, even 13 nm lines would pass, with %d nm. So whether this machine prints 14 nm lines, or 13, turns on how much the measured resist blurred, and no source read says. The measurement was also misread: it used a chemically amplified resist and a window defined by the share of features within specification %s, and a second report of 13 nm lines printed with about 150 nm of focus %s disagrees with the calibrated model.</p>' % (len(SF["findings"]), SF["grades"]["major"], S2["agree"], S2["of"], min(cal[k]["lines14_nm"] for k in ("3/0.02", "3/0.05", "3.35/0.02", "3.35/0.05")), max(cal[k]["lines14_nm"] for k in ("3/0.02", "3/0.05", "3.35/0.02", "3.35/0.05")), Q["focus_nm"], s1["anchor_4nm_requirement_3nm"]["lines13_nm"], chip("mack2022", "Mack ’22"), chip("smeets2016", "Smeets ’16")))
    P_.append('<p>The reviewer also judged that version 0.2 had moved its requirement after the first failure in exactly the three ways the image needed - wider lines, a lower bar, less focus - which in substance is a widened tolerance, however it was argued; the drafter accepts that, and those three choices now count for nothing until the author rules on them himself. The one change that tightened, overlay of 1.0 nm on one table, stands. The readings that re-zero the image were sized on the wrong error: by the one that binds, each reading must be %.1f times finer than the one published figure, %d readings are needed before each lot, and the source must give about %d watts, not 580. Two heat states had been mixed, a ledger row had its two measurements swapped (now corrected), and several citation cards were stale (now corrected). The reviewer judged this no genuine wall as a whole - most of it is work within reach - but the designs and instruments nobody publishes are the same ones that stopped the 17 nm chapter. As the author asked, the cycle stops here: version 0.2 is kept as refereed, and every finding is in the working document and on the <a href="dossier.html">audit trail</a>.</p>' % (s4["gap"], s4["readings_before_lot"], s4["source_W"]))
    P_.append('<h2><span class="num">21</span>THE AUTHOR’S RULING: 13 NANOMETRES</h2>')
    P_.append('<p>After the second review the author ruled that the target is 13 nm lines, the resolution the maker states for these machines, with the image judged at the blur of the best published resist, since the resist is not part of the machine. The best calibrated figure read is a blur of 3.35 nm, for a metal-oxide resist %s. At that blur, 13 nm lines get no focus at all under the old, strict bar. The bar is now set as the second review asked: by making the model match the one measured process window with the same flare, and with that measurement’s own resist blur. No source states that blur; values assumed in print for such resists run from 2.5 to 5 nm. So the calculation was run across that range. <b>13 nm lines pass, with the 80 nm of focus required, if the measured resist blurred by %.1f nm or more, and keep a fifth to spare from %.1f nm.</b> The 2016 report of 13 nm lines printed with about 150 nm of focus %s fits the same model only if that blur was a little above 5 nm, and then 13 nm lines pass. So the answer turns on one number about a resist, not on the machine. The published figures for such resists all lie above the threshold: an acid diffusion length of 4.9 nm fitted to one resist maker’s resist %s, a three-dimensional 9.5 nm in a standard research resist %s, and 5 to 10 nm called typical. Taken as the measured resist’s blur, any of them gives 13 nm lines %d to %d nm of focus, with a fifth to spare. Only the 2 nm the scanner maker assumes for a future high-NA resist %s falls below. So 13 nm lines are <b>expected to pass, not shown to</b>: those figures describe 2013 resists, not the one measured in 2022, and a diffusion length is not quite the model’s blur.</p>' % (chip("maas2018", "Maas ’18"), ru5["anchor_blur_where_13nm_passes"], max(ru2["anchor_blur_for_a_fifth"], ru5["anchor_blur_for_a_fifth"]), chip("smeets2016", "Smeets ’16"), chip("dow2013", "Dow ’13"), chip("kozawa2013", "Kozawa ’13"), lo13, hi13, chip("vanschoot2022", "van Schoot ’22")))
    P_.append('<p>The repairs the second review found within reach were made on one basis. The readings that re-zero the image before each lot are now sized on the error that binds: %d of them, each %.1f times finer than the one published figure, and a light source of %d watts (a %.1f kW drive laser at the 2019 efficiency). The heat figures now describe one operating state: %.1f watts carried by the mirror heaters with fresh mirrors, each zone steady to %.2f milliwatts. None of this has been reviewed, and none of it supplies a design: Chapter 3 remains a requirement, an allocation and sixteen open work packages, not a blueprint.</p>' % (rl["readings_before_lot"], rl["gap_vs_published"], rl["source_W"], rl["laser_kW"], rh["fresh"]["carried_W"], rh["fresh"]["zone_mW"]))
    body = "\n\n".join(P_)
    used = sorted(set(k for k in CARDS_ALL if 'data-c="%s"' % k in body)); assert set(used) == set(k for k in CARDS_ALL if 'data-c="%s"' % k in body)
    cj = json.dumps({k: CARDS_ALL[k] for k in used}, ensure_ascii=False, indent=1); assert '</' not in cj
    head = page01[:page01.index('<!--slot:body-->\n') + len('<!--slot:body-->\n')]; tail = page01[page01.index('\n<!--/slot:cites-->'):]
    page = head + body + '\n<!--/slot:body-->\n<!--slot:cites-->\n<!-- cite fields. who / what / src. Re-stated in full in this chapter; never a back-reference. GENERATED by blueprint13/doc13.py. -->\n<script type="application/json" id="cites-data">\n' + cj + '\n</script>' + tail
    page = page.replace("title: What a 13 nm EUV Scanner Would Have to Be", "title: What a 13 nm-Class EUV Scanner Would Have to Be")
    return "\n".join(md), page, dict(packages=len(WP), tests=len(BT), walls=nwall)

if __name__ == "__main__":
    md, page, n = render()
    open(os.path.join(HERE, 'SPEC13.md'), 'w', encoding='utf-8').write(md); open(os.path.join(REPO, 'editions', 'chapter-3.source.html'), 'w', encoding='utf-8').write(page)
    print("wrote SPEC13.md (%d lines) and editions/chapter-3.source.html (%d bytes): %d packages, %d tests, %d at a wall" % (md.count("\n") + 1, len(page), n["packages"], n["tests"], n["walls"]))
