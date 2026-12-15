#!/usr/bin/env python3
"""Chapter 4: THE DOCUMENT AND THE PAGE, GENERATED.

Writes, from the results files of this folder and the ledger's V rows, and from nothing else:
  blueprint8/SPEC8.md                  - the chapter's working document, named for what it is;
  editions/chapter-4.source.html       - the chapter's living page (its body, its own citation cards, its footer).
Every number in both is formatted here from a results file; every 'Vn (LABEL)' is read from claim_ledger.csv. Never edit either file
by hand: change a script, re-run it, re-run this. blueprint8/check8.py compares both files whole against render().
Run: python3 doc8.py (seconds)."""
import os, csv, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(HERE + '/..')
RESULTS = ("gate8", "budget8")
EXTRA = ("review8",)          # results written after a referee pass
def load():
    R = {k: json.load(open(os.path.join(HERE, k + '.results.json'))) for k in RESULTS + EXTRA}
    for k, v in R.items(): assert v["validation_ok"], k
    L = {r[0]: r for r in csv.reader(open(os.path.join(REPO, 'claim_ledger.csv'), encoding='utf-8', newline=''))}
    return R, L
def lab(L, i): return "%s (%s)" % (i, L[i][4])
def rng(a, f="%.3f"): return (f + "-" + f) % (min(a), max(a)) if abs(a[0] - a[1]) > 1e-12 else f % a[0]

# The chapter's own citation cards: full identity and a plain summary of what each showed and why it matters HERE.
CARDS = {
 "asmlexe": dict(who="ASML (product pages for the TWINSCAN EXE:5000 and EXE:5200B, read December 2026)",
   what="The maker's pages for its first machines of aperture 0.55. They state a resolution of 8 nm, 40 percent more imaging contrast than the aperture-0.33 machines, features 1.7 times smaller in one exposure, and for the EXE:5200B a throughput rated at a dose of 50 mJ/cm2. They are where this chapter's 8 nm requirement comes from. The maker's statements, not measurements.",
   src="ASML, ‘TWINSCAN EXE:5200B’, https://www.asml.com/en/products/euv-lithography-systems/twinscan-exe-5200b; ‘TWINSCAN EXE:5000’, https://www.asml.com/en/products/euv-lithography-systems/twinscan-exe-5000"),
 "asml5things": dict(who="C. Middleton (ASML), 25 January 2024",
   what="The maker's explainer on its aperture-0.55 machines: the optics are anamorphic, so exposure fields are half the size of the earlier machines' and a wafer takes twice as many exposures. This chapter gives a wafer 192 half fields because of it.",
   src="ASML, ‘5 things you should know about High NA EUV lithography’, https://www.asml.com/en/news/stories/2024/5-things-high-na-euv"),
 "intel5200": dict(who="Press reports of Intel's acceptance of the EXE:5200B (Tom's Hardware and TechPowerUp, December 2025; the maker's LinkedIn post, 2026)",
   what="Reports that the EXE:5200B accepted at Intel exposes 175 wafers an hour at 50 mJ/cm2 and reaches 0.7 nm overlay, and that the earlier EXE:5000 ran 185 wafers an hour at 20 mJ/cm2. Which kind of overlay the 0.7 nm is (one wafer table or two matched machines) is not stated. This chapter's rating (131 wafers an hour, three quarters of 175) and its overlay requirement come from these figures. Relays of the maker's and Intel's claims.",
   src="A. Shilov, ‘Intel installs industry's first commercial High-NA EUV lithography tool’, Tom's Hardware, December 2025, https://www.tomshardware.com/tech-industry/semiconductors/intel-installs-industrys-first-commercial-high-na-euv-lithography-tool-asml-twinscan-exe-5200b-sets-the-stage-for-14a; TechPowerUp, 16 December 2025, https://www.techpowerup.com/344132/intel-installs-asml-twinscan-exe-5200b-high-na-euv-machine-for-14a-node"),
 "heil2015": dict(who="Heil, Kneer, Migura, Ruoff, Rösch, Neumann et al. (Carl Zeiss SMT, 2015)",
   what="Conference slides introducing anamorphic optics for aperture 0.55: the mask is imaged 8 times smaller in the scan direction and 4 times across it, so that the light can meet the mask at a shallow 6 degrees without shadowing and without a larger mask. This chapter models that geometry for lines whose period runs along the scan; it is the makers' concept as presented in 2015, not a production prescription.",
   src="T. Heil et al., ‘Anamorphic High NA Optics enabling EUV Lithography with sub 8nm Resolution’, International Symposium on EUV Lithography, Maastricht, 7 October 2015, https://euvlsymposium.lbl.gov/pdf/2015/Oral_Wednesday/Session9_EUV%20Lithography%20Extendibility/S9.2_Heil.pdf"),
 "vanschoot2019": dict(who="van Schoot et al. (ASML and Carl Zeiss SMT, 2019); abstract read",
   what="A paper on the aperture-0.55 projection optics: a central obscuration in the optics lowers the angles on its mirrors so they reflect more, and its size was chosen to touch imaging as little as possible. This chapter does not model the obscuration; at 16 nm pitch both beams pass outside any central hole, but wider pitches would not.",
   src="J. van Schoot et al., ‘High NA EUV lithography: Next step in EUV imaging’, Proc. SPIE 10957, 1095703 (2019), abstract: https://ui.adsabs.harvard.edu/abs/2019SPIE10957E..09V/abstract"),
 "zeiss026": dict(who="Carl Zeiss SMT (US patent 10,558,026; claims read)",
   what="A Zeiss patent claiming an EUV projection optical unit of image-side aperture at least 0.4 with eight mirrors and an overall reflectivity above 7 percent. It is this chapter's reason to count eight projection mirrors, not six, in the light chain.",
   src="US Patent 10,558,026, ‘Projection optical unit for imaging an object field into an image field’, https://patents.google.com/patent/US10558026"),
 "imec2025": dict(who="imec (article, 2025)",
   what="imec's account of aperture-0.55 printing: 16 nm pitch lines and spaces (8 nm lines) in one exposure on the EXE:5000 in 2024, in a metal-oxide resist, called a world record; and electrical yield on 20 nm pitch metal lines in 2025. It adds that the limit for yielding, industry-relevant structures will be larger than 16 nm pitch. It shows that 8 nm lines have been printed; no depth of focus or resist blur is given.",
   src="imec, ‘The case for High NA EUV: unlocking the next era of chip manufacturing’, https://www.imec-int.com/en/articles/case-high-na-euv-unlocking-next-era-chip-manufacturing"),
 "imec2024": dict(who="imec (article, 2024) and the ASML-imec press release of 3 June 2024",
   what="The first wafers from the ASML-imec high-NA lab: 10 nm lines (20 nm pitch) in metal-oxide resist and 16 nm lines (32 nm pitch) in chemically amplified resist. It shows the two kinds of resist reaching very different line widths on the same machine, which is the point this chapter's image result turns on.",
   src="imec, ‘Entering the High NA EUV Lithography era’, https://www.imec-int.com/en/articles/entering-high-na-euv-lithography-era; ASML, press release, 3 June 2024, https://www.asml.com/en/news/press-releases/2024/asml-imec-opening-high-na-euv-lithography-lab"),
 "maas2018": dict(who="Maas, van Lare, Rispens & Wuister (ASML, 2018)",
   what="A study of randomness in EUV printing whose model, calibrated to 30 nm half-pitch contact holes in a metal-oxide resist, gives a resist blur of 3.35 nm (a Gaussian sigma). It is the one calibrated blur for a named class of production resist that this chapter read, and the blur at which it judges the image.",
   src="J. Micro/Nanolith. MEMS MOEMS 17(4), 041003 (2018), doi:10.1117/1.JMM.17.4.041003"),
 "mack2022": dict(who="Mack, Yannuzzi, Lorusso, Zidan, De Simone et al. (Fractilia and imec, 2022)",
   what="A paper reading process windows from measured focus-exposure data: a depth of focus of 212 nm at 10 percent exposure latitude for 32 nm pitch lines at aperture 0.33 in a 30 nm chemically amplified resist, as a probabilistic window. This chapter uses it only to set its middle image bar, 1.77: the bar at which its image model, with a 3.35 nm blur and 5 percent flare, reproduces that window.",
   src="‘Probabilistic Process Window: a new approach to focus-exposure analysis’, Proc. SPIE 12053 (2022); copy read: https://static1.squarespace.com/static/60106e4f45502509466c0e52/t/628232bf6d24572a467092ff/1652699840379/SPIE+2022+Probabilistic+Process+Window.pdf"),
 "dow2013": dict(who="Dow (authors not read), J. Photopolym. Sci. Technol. 2013",
   what="A resist maker's paper reporting an acid diffusion length of 4.9 nm fitted to one of its chemically amplified EUV resists, with 5-10 nm called typical. Taken as the blur of the resist behind the measured window above, it gives a bar near 1.4, this chapter's lowest bar. Read only as search excerpts.",
   src="J. Photopolym. Sci. Technol. 26(5), 605-610 (2013), doi:10.2494/photopolymer.26.605"),
 "vanschoot2022": dict(who="J. van Schoot (ASML), EUVL Workshop 2022, slides",
   what="Slides on aperture-0.55 imaging that assume, for a future 20 nm thick resist, a blur of 2 nm (one sigma). An assumption about a resist not yet made, not a measurement; it is the size of blur this chapter finds 8 nm lines need.",
   src="https://euvlitho.com/2022/P3.pdf"),
 "smeets2016": dict(who="Smeets (ASML), EUVL Symposium, Hiroshima, October 2016",
   what="Slides giving the focus control of the NXE:3350B as under 70 nm and of the NXE:3400B as under 60 nm. The 80 nm of focus the dossier asked of a 13 nm machine at aperture 0.33 rests on them; this chapter scales it to aperture 0.55 by Rayleigh's law, which gives 29 nm.",
   src="C. Smeets, ‘EUV Lithography Industrialization Progress’, International Symposium on Extreme Ultraviolet Lithography, 2016, https://euvlsymposium.lbl.gov/pdf/2016/Oral/Mon_S3-1.pdf"),
 "fomenkov2019": dict(who="Fomenkov (ASML Fellow, 2019)",
   what="Slides giving one fully stated operating point of a shipped light source: 21.5 kW of drive laser on the tin droplets at 50 kHz for 250 W out. This chapter scales the drive laser from that ratio; no source of the power it asks for is designed here.",
   src="‘EUV Source for Lithography in HVM: performance and prospects’, 2019 Source Workshop, Amsterdam, https://www.euvlitho.com/2019/S1.pdf"),
 "vankampen2016": dict(who="van Kampen (ASML Research, 2016)",
   what="Workshop slides on the lifetime of EUV optics: one percent of reflectivity lost per mirror costs about ten percent of a machine's productivity. That each of this chapter's thirteen reflections may lose one part in a hundred by the end of the mirrors' life, and that the source is sized for it, is this chapter's reading.",
   src="‘EUV optics lifetime’, PXRNMS Workshop, University of Twente, 10 Nov 2016, https://www.utwente.nl/en/tnw/xuv/workshops/archive/pxrnms-workshop-2016/oral-presentations/van-kampen-pxrnms-2016-optics-lifetime.pdf"),
 "pmj2019": dict(who="Authors not shown in what was read (Photomask Japan, 2019)",
   what="An abstract giving the reproducibility of a scanner's mask alignment as about 0.43 nm after averaging ten wafers. One reading is then taken as 1.36 nm (0.43 times the square root of ten: the dossier's inference). It is the one published figure for an image-type reading, and every count of readings in this chapter is made against it.",
   src="‘The impact of the reticle and wafer alignment mark placement accuracy on the intra-field mask-to-mask overlay’, Proc. SPIE 11178, 111780R (2019), doi:10.1117/12.2535900"),
 "bilski2019": dict(who="Bilski, Zimmermann, Roesch, Liddle, van Setten, Bottiglieri & van Schoot (Zeiss and ASML, 2019)",
   what="The makers' paper on imaging at aperture 0.55. It says the lowest pupil fill at which that illuminator loses no light is about 20 percent and calls a fixed dipole at 14 percent lossy. This chapter's leaf-shaped poles fill a fifth of the pupil because of it; the illuminator's 66 percent transmission is still an allocation with no source.",
   src="Proc. SPIE 11177, 35th European Mask and Lithography Conference (2019), doi:10.1117/12.2536329"),
}
def chip(k, t): return '<button class="cite" data-c="%s">%s</button>' % (k, t)
def render():
    R, L = load(); G, B = R["gate8"], R["budget8"]; RV = R["review8"]
    RF = json.load(open(os.path.join(HERE, 'referee', 'first_findings.json'), encoding='utf-8')); gr = RF["grades"]; nf = len(RF["findings"]); Q = B["requirement"]; Lg, O, H = B["light"], B["overlay"], B["heat"]
    e = G["eight"]; e20, e177, e14 = e["2.0"], e["1.77"], e["1.4"]; fin = G["finest_passing_at_best_blur"]; bw = G["by_width"]
    worst = Lg["needed_W"]["a table slot idling a lot (worst listed)"]; well = Lg["needed_W"]["lots falling well"]
    sw = B["sweep"]; ok_pts = [s for s in sw if s["converged"]]; HQ, ACC = B["heat_q_chosen"], B["accel_chosen_m_s2"]
    why = lambda r: "the time a wafer allows runs out" if r.startswith("time") else ("the source passes 20 kW" if r.startswith("diverged") else "the heat part of the cross-scan scale row grows past that row\'s whole allotment")
    q1 = "; ".join("at %d m/s2 %s" % (s_["accel_m_s2"], why(s_["reason"])) for s_ in sw if s_["heat_q"] == 1.0 and not s_["converged"])
    fifth8 = lambda x: "none in the blur grid" if x is None else "%.2f nm" % x
    WP = [
     ("Projection optics", "aperture 0.55, anamorphic (8x along the scan, 4x across), eight mirrors, central obscuration; wavefront no worse than 0.21 nm", "no design in hand; modelled as perfect optics plus 0.21 nm of random error", "no design; none published", "V4", True),
     ("Resist", "blur (Gaussian sigma) no more than %s at the middle bar and %s at the lowest, for 8 nm lines to hold 36 nm of focus" % (fifth8(e177["blur_limit_for_fifth_nm"]), fifth8(e14["blur_limit_for_fifth_nm"])), "best calibrated published figure 3.35 nm; the makers' own slides assume 2 nm for a future resist", "wall: no published resist shown to reach it", "V4", True),
     ("Mask for the other orientation", "lines whose period runs across the scan (4x, light meeting the mask's grating sideways)", "not modelled: the mask solver diffracts in the plane of incidence only", "not done", "V4", False),
     ("Light source", "%d W in band at the source's doorway, all usable, at the end of the mirrors' life, with %d readings before each lot counted" % (Lg["source_W"], Lg["readings_before_lot"]), "drive laser about %.1f kW at the 2019 efficiency; sources above 500 W reported" % Lg["laser_kW"], "no design", "V5", False),
     ("Illuminator", "pass 66%% with leaf poles filling a fifth of the pupil; at least %.1f%% for the bare need" % Lg["illuminator_floor_percent"], "66% is an allocation with no source", "no design", "V5", False),
     ("Dose", "the source's own loop holds the dose over the shortest window, %.2f ms (%d pulses at 50 kHz)" % (Lg["dose_window_shortest"]["ms"], Lg["dose_window_shortest"]["pulses_50kHz"]), "nothing published at this power", "wall: no figure", "V5", True),
     ("Wafer table", "accelerate at %d m/s2 (step between fields %.3f s)" % (ACC, B["step_s_chosen"]), "the dossier's own tables were sized at 20 m/s2; no stage acceleration of the maker's was read", "no design", "V5", False),
     ("Mask table", "move %.2f m/s along the scan and accelerate at %d m/s2: eight times the wafer table, because of the 8x reduction" % (Lg["mask_table_m_s"]["fresh"], Lg["mask_table_accel_m_s2"]), "not simulated", "no design", "V5", False),
     ("Heat corrections", "mirror heaters, wafer cooling plates and the mask's heat model each leave no more than %.2f of what Chapter 2's leave per watt" % HQ, "Chapter 2's designs, scaled with the light (x%.2f), NOT modelled" % O["heat_factor"], "no design", "V5", True),
     ("Image re-zeroing reading", "%d readings before the first wafer of each lot; one reading good to %.3f nm in a ten-reading average" % (Lg["readings_before_lot"], Lg["scale_row_one_reading_nm"]), "one published figure: 1.36 nm for one reading (%.2f times coarser)" % Lg["gap_vs_published"], "wall: the gap is in what is published", "V5", True),
     ("The other overlay causes", "each at %.3f of Chapter 2's 17 nm rows (heat rows also scaled with the light, the mask-height row by %.3f)" % (O["common_share"], B["mask_height_factor"]), "34 rows, none computed for 8 nm lines", "no design", "V5", True),
     ("The pair of unlike layers", "unlike layers at the same share come to %s nm against 0.7 nm; %s" % (" / ".join("%.3f" % x for x in O["unlike_at_share"]), "no room is left for a fixed difference between two pole settings" if O["unlike_over_target"] else "%.3f nm is left for the fixed difference between two pole settings, which nobody has computed at 0.55" % math.sqrt(max(0.0, 0.7 ** 2 - max(O["unlike_at_share"]) ** 2))), "no fixed difference computed at aperture 0.55", "not done", "V5", False),
     ("Lens-error movement, focus and line width", "how far 8 nm lines move per nm of each lens error at 0.55; the focus and line-width budgets", "not computed", "not done", "V6", False),
    ]
    walls = sum(1 for w in WP if w[5])
    # ---------------- SPEC8.md
    md = []
    a = md.append
    a("# Chapter 4: what an 8 nm-class EUV scanner would have to be - version 0.1 (not a blueprint)\n")
    a("GENERATED by blueprint8/doc8.py from gate8.results.json, budget8.results.json and the ledger. Never edit by hand.\n")
    a("## Status\n")
    a("- A working draft produced by an AI system in one session on 14 December 2026. **Not reviewed by the author. Not a blueprint, not a proposed blueprint.** It states top-down what a machine printing 8 nm lines would have to reach, beside what is in hand; no subsystem has a design.")
    a("- The image is NOT shown at the requirement: at the best published resist blur, 8 nm lines hold no focus at any bar printed. They need a resist blur of about 2 nm or less.")
    a("- Light, overlay and heat have a solution only if the heat corrections leave %.2f of what the dossier's 17 nm machine's leave per watt and the wafer table accelerates at %d m/s2 (the mask table at %d m/s2)." % (HQ, ACC, Lg["mask_table_accel_m_s2"]))
    a("- Every overlay row is the 17 nm machine's, scaled. None has been computed for 8 nm lines.")
    a("- **FIRST REFEREE PASS (%s): version 0.1 FAILED - %d findings (%d major, %d moderate, %d minor); the referee scored P1-P5 NOT MET, P6 MET. It is kept AS REFEREED, not reworked: everything below section 0 is the text the referee read, and section 0 says what in it is withdrawn. The chapter's plan was one review: the work stops here and nothing is scheduled; what comes next is the author's call.**\n" % (RF["date"], nf, gr["major"], gr["moderate"], gr["minor"]))
    a("## 0. What the first referee pass found (%s)\n" % RF["date"])
    a("A fresh AI session, briefed as a hostile referee, read the chapter with web access and changed nothing; its report, findings, figures and scripts are kept in blueprint8/referee/. It found the arithmetic sound: every printed figure it checked follows from the results files, and gate8.py rerun in a copy gave an identical results file. The drafter reran the figures the findings rest on (blueprint8/review8.py, %s): %d of %d agree.\n" % (lab(L, "V7"), RV["compared"], RV["of"]))
    a("| # | Grade | Finding | Bears on |\n|---|---|---|---|")
    for f in RF["findings"]: a("| %d | %s | %s | %s |" % (f["n"], f["grade"], f["finding"], f["p"]))
    a("\n**Withdrawn by this review, in the text below:**\n")
    a("- the image verdict 'does not print' / 'the image fails': the result is UNDETERMINED at the requirement. The blur and bars were calibrated at coarser pitches, and together they forbid the 8 nm lines imec printed; it turns on the blur of a metal-oxide resist at 16 nm pitch, which nobody publishes;")
    a("- the source of %d W and the drive laser of %.1f kW as requirements. The same time and light model needs %.2f W at the wafer for the maker's reported 175 wph at 50 mJ/cm2 with no readings and fresh mirrors, about 4.8 kW of source, and makes %.1f wph at 1000 W, so its stand-ins (step and settling, exchange, the eight-mirror chain) contradict the maker's machine;" % (B["light"]["source_W"], B["light"]["laser_kW"], RV["mine"]["model_wafer_W_for_maker_175wph"], RV["mine"]["model_wph_at_1000W"]))
    a("- the heat requirement as printed. The budget uses heat rows at %.3f of the 17 nm design's (%.3f per watt), not 0.15; 'heat rows 2.398' omits the 0.15, and the 0.70 mW zones follow a third, unchecked rule;" % (RV["mine"]["heat_rows_of_chapter2"], RV["mine"]["heat_per_watt_required"]))
    a("- 'no stage acceleration of the maker's was read'. The cited ASML story gives the wafer stage 8g and the reticle stage 32g (%.0f m/s2), so the 640 m/s2 asked of the mask table is about twice the maker's;" % RV["mine"]["mask_accel_m_s2_vs_maker_32g"])
    a("- 'the tighter reading' of 0.7 nm overlay. Read as one table, it is the looser reading; no matched case is scored;")
    a("- '0.377 nm left' for the pair's fixed difference. Unlike layers at 0.590 nm already exceed the 0.56 nm a fifth allows, so none is left;")
    a("- 'the published 1.36 nm'. It is the dossier's inference (0.43 nm x the square root of ten);")
    a("- '36 nm for a fifth'. 36 nm keeps %.1f%% over 29 nm; a fifth needs 37 nm. The 29 nm itself scales a machine focus-control figure by the square of the aperture, which eases the test;" % RV["mine"]["focus_fifth_spare_percent_at_36nm"])
    a("- the blur limits printed as 4.00 nm and the focus printed as 160 nm, which are grid edges, not limits.\n")
    a("**The referee's wall judgement, accepted:** %s\n" % RF["wall"])
    a("**What this leaves.** The one firm result is in the image: with the resist figures that are published, 8 nm lines are not shown, and the answer turns on a number nobody publishes. The machine budgets are not a requirement until the time model is calibrated against the maker's own throughput figures. The chapter stops here, at its planned single review; nothing is scheduled.\n")
    a("## 1. The requirement (%s), fixed before any figure was computed\n" % lab(L, "V3"))
    a("The maker states 8 nm resolution at aperture 0.55 for the EXE:5000 and EXE:5200B, and for the EXE:5200B 175 wafers an hour at 50 mJ/cm2 and 0.7 nm overlay, kind not stated (%s). imec printed 8 nm lines in a metal-oxide resist in 2024; production metal is reported nearer 20 nm pitch (%s).\n" % (lab(L, "V1"), lab(L, "V2")))
    a("| Item | Requirement | Basis |\n|---|---|---|")
    a("| Lines | %.0f nm lines and spaces (16 nm pitch), one exposure, aperture %.2f, anamorphic, chief ray %.0f degrees | the maker's stated resolution; the author's rule for Chapter 3: match the maker's number |" % (G["requirement"]["lines_nm"], G["requirement"]["NA"], G["requirement"]["mask_angle_deg"]))
    a("| Focus | %.0f nm; %.0f nm for a fifth to spare | Chapter 3's 80 nm scaled by (0.33/0.55)^2 (Rayleigh); no measured window at 0.55 was read |" % (G["requirement"]["focus_needed_nm"], G["requirement"]["focus_for_a_fifth_nm"]))
    a("| Resist blur at which the image is judged | %.2f nm | the best calibrated published figure (Maas et al. 2018) |" % G["requirement"]["blur_judged_nm"])
    a("| Image bar | printed at %s | the bar rests on a resist blur nobody publishes: 2.0 is the dossier's first bar; 1.77 reproduces a measured 212 nm window at 3.35 nm blur and 5%% flare; 1.4 is what published chemically amplified blurs of 4.9 nm and above imply |" % ", ".join("%.2f" % b for b in G["requirement"]["bars"]))
    a("| Overlay | %.1f nm, a fifth to spare (%.2f nm) | the EXE:5200B's figure, read as one wafer table (the tighter reading) |" % (Q["overlay_nm"], Q["overlay_target_nm"]))
    a("| Throughput rating | %d wafers an hour at %d mJ/cm2, a fifth to spare on light | three quarters of the maker's 175, the fraction the author took before |\n" % (Q["rating_wph"], Q["dose_mJ"]))
    a("## 2. The image (%s)\n" % lab(L, "V4"))
    a("Perfect optics plus 0.21 nm of random lens error, a rigorous mask model at 8x along the scan, leaf-shaped poles filling %.1f%% of the pupil, 5%% flare, 0.2 nm jitter; the 5th percentile of 60 trials. Only lines whose period runs along the scan are modelled. Four checks pass (blueprint8/gate8.py): the routine at 4x reproduces Chapter 3's 13 nm figure (%.2f); the blur scaling is exact; the contrast in focus, %.3f, is below the two-beam thin-mask bound 0.906; and defocus agrees with a two-beam sum within 3%%.\n" % (G["pupil"]["fill_percent"], G["check_4x"]["in_focus"], G["contrast_perfect_in_focus"]))
    a("| Bar | Steepness in focus at 3.35 nm | Focus held at 3.35 nm | Largest blur for 29 nm | Largest blur for 36 nm (a fifth) |\n|---|---|---|---|---|")
    for b, v in (("2.0", e20), ("1.77", e177), ("1.4", e14)):
        a("| %s | %.2f | %d nm | %s | %s |" % (b, v["in_focus_at_best_blur"], v["range_at_best_blur_nm"], fifth8(v["blur_limit_for_need_nm"]), fifth8(v["blur_limit_for_fifth_nm"])))
    a("\n**8 nm lines are NOT shown at the requirement:** at 3.35 nm they hold no focus at any bar. Holding 36 nm needs a blur of %s (middle bar) to %s (lowest bar). The makers' slides assume 2 nm for a future resist; imec printed 8 nm lines in a metal-oxide resist, which in this model means a blur near 2 nm or a lower bar (the drafter's inference).\n" % (fifth8(e177["blur_limit_for_fifth_nm"]), fifth8(e14["blur_limit_for_fifth_nm"])))
    a("By line width, at 3.35 nm blur (focus held; the model's grid ends at 160 nm):\n")
    a("| Lines | " + " | ".join("bar %s" % b for b in ("2.0", "1.77", "1.4")) + " |\n|---|---|---|---|")
    for hp, v in bw.items(): a("| %s nm | %s |" % (hp.rstrip("0").rstrip("."), " | ".join("%d nm (blur for a fifth %s)" % (v["bars"][b]["range_nm"], fifth8(v["bars"][b]["blur_limit_fifth_nm"])) for b in ("2.0", "1.77", "1.4"))))
    a("\nFinest width holding 36 nm at 3.35 nm blur: %s nm at bar 1.77, %s nm at bar 1.4, none at bar 2.0.\n" % (("%.0f" % fin["1.77"]) if fin["1.77"] else "none", ("%.0f" % fin["1.4"]) if fin["1.4"] else "none"))
    a("## 3. Light, overlay and heat, on one basis (%s)\n" % lab(L, "V5"))
    a("Chapter 3's method, called, not copied (blueprint8/budget8.py): the light chain and time model, then the coupled loop. Source -> light at the wafer -> heat rows of the overlay budget scaled with that light -> the share every row must take for 0.56 nm -> readings before a lot, sized on the binding row at the one published reading -> their time -> light needed -> source, until the source stands still. With Chapter 3's constants the loop reproduces its 610 W, 53 readings and %.3f / %.3f nm.\n" % tuple(B["check1"]["alike"]))
    a("Changes from Chapter 3:\n")
    a("- eight projection mirrors (chain %.4f%%, against %.4f%%); thirteen reflections age;" % (B["share_percent"], B["share_chapter3_percent"]))
    a("- 192 half fields of 26 x 16.5 mm (scan %.2f mm);" % B["scan_length_mm"])
    a("- 50 mJ/cm2;")
    a("- the mask-height row at %.3f (6 degrees at 8x)." % B["mask_height_factor"])
    a("\nThe arc, step model, exchange, per-wafer costs, the illuminator's 66%, heat scaling and the central obscuration stay stand-ins (no light factor given to the obscuration).\n")
    a("**With Chapter 2's heat corrections there is no solution.** Every combination tried:\n")
    a("| Heat corrections (of Chapter 2's per watt) | Wafer table | Result |\n|---|---|---|")
    for s in sw: a("| %.2f | %d m/s2 | %s |" % (s["heat_q"], s["accel_m_s2"], ("source %d W, %d readings" % (s["source_W"], s["readings"])) if s["converged"] else "no solution: " + s["reason"].split(":")[0] + " (sources tried, W: " + ", ".join("%d" % x for x in s["sources_tried"]) + ")"))
    a("\n'heat' means the heat part of the cross-scan scale row exceeds that row's whole allotment; 'time' means the time a wafer allows runs out before the light needed is finite; 'diverged' means the source passed 20 kW.")
    a("\nThe design point was chosen by a rule fixed before the sweep ran: the largest heat factor that has a solution, then the lowest acceleration. That gives **%.2f and %d m/s2**:\n" % (HQ, ACC))
    a("- source %d W in band (laser about %.1f kW at the 2019 efficiency);" % (Lg["source_W"], Lg["laser_kW"]))
    a("- needed at the wafer %s W with lots falling well, %s W in the worst listed case; ceiling %.3f W fresh, %.3f W at end of life;" % (rng(well), rng(worst), Lg["ceiling_W"]["fresh"], Lg["ceiling_W"]["end_of_life"]))
    a("- worst-case spare %.1f%% to %.1f%%; at the low end of the inferred share %.1f%%;" % (Lg["spare_worst"][0], Lg["spare_worst"][1], Lg["low_share"]["spare_worst"]))
    a("- wafer speed %.3f m/s fresh; mask table %.2f m/s and %d m/s2;" % (Lg["speed_m_s"]["fresh"], Lg["mask_table_m_s"]["fresh"], Lg["mask_table_accel_m_s2"]))
    a("- dose window %.2f ms (%d pulses);" % (Lg["dose_window_shortest"]["ms"], Lg["dose_window_shortest"]["pulses_50kHz"]))
    a("- %d readings before each lot (binding row: %s); one reading must be good to %.3f nm, %.2f times finer than the published 1.36 nm." % (Lg["readings_before_lot"], Lg["binding_row"], Lg["scale_row_one_reading_nm"], Lg["gap_vs_published"]))
    a("\n**Overlay:**\n")
    a("- every row at %.3f of Chapter 2's (heat rows %.3f, mask height %.3f) gives %.3f / %.3f nm for layers alike (along / across), against 0.56;" % (O["common_share"], O["heat_rows_of_chapter2"], O["mask_height_of_chapter2"], *O["alike_at_share"]))
    a("- unlike layers come to %.3f / %.3f nm against 0.7 nm; %s;" % (*O["unlike_at_share"], "no room is left for the pair's fixed difference" if O["unlike_over_target"] else "%.3f nm is left for the pair's fixed difference in quadrature" % math.sqrt(max(0.0, 0.7 ** 2 - max(O["unlike_at_share"]) ** 2))))
    a("- heat x%.2f in proportion to light (scaled, not modelled): mirror heaters carry about %.0f W, each zone steady to about %.2f mW (fresh)." % (O["heat_factor"], H["fresh"]["carried_W"], H["fresh"]["zone_mW"]))
    a("\n## 4. Work packages: none has a design\n")
    a("| Package | What it must reach | In hand | Status | Ledger |\n|---|---|---|---|---|")
    for p in WP: a("| %s | %s | %s | %s | %s |" % (p[0], p[1], p[2], p[3], lab(L, p[4])))
    a("\n%d of %d packages wait on what nobody publishes.\n" % (walls, len(WP)))
    a("## 5. The proposal test, the drafter's reading of version 0.1 (%s)\n" % lab(L, "V6"))
    sc = RF["scores"]
    a("| Condition | First referee pass (%s) | The drafter's reading of version 0.1, before that review |\n|---|---|---|" % RF["date"])
    a("| P1 Complete | %s | NOT MET. None of the %d packages has a design. |" % (sc["P1"], len(WP)))
    a("| P2 Closes with a fifth to spare | %s | NOT MET. The image fails at the best published blur; overlay is an allocation on a stand-in; dose is open. |" % sc["P2"])
    a("| P3 One set of numbers | %s | Not claimed; no referee has read it. |" % sc["P3"])
    a("| P4 Feedback hooks | %s | NOT MET. %d packages are at a wall; no build test is set. |" % (sc["P4"], walls))
    a("| P5 No contradiction found by a fresh referee | %s | NOT YET RUN. |" % sc["P5"])
    a("| P6 Limits stated | %s | Stated. |\n" % sc["P6"])
    a("## 6. What is not claimed\n")
    a("That an 8 nm machine can be built from this. That 8 nm lines print at the best published resist blur. That any budget closes. That any row is a figure for an 8 nm machine. That the mask table, wafer table or heat corrections have a design. That any of this is the maker's design or budget.\n")
    md = "\n".join(md) + "\n"
    # ---------------- the page
    P = []
    p = P.append
    p("<!--edition\neyebrow: An Open Dossier · <b>EUV-001</b> · Chapter 4\ntitle: What an 8 nm-Class EUV Scanner Would Have to Be\nbyline: Irfan Ali-Khan — Independent Researcher\nactive: lineage.html\n-->\n<!--slot:body-->")
    p('<p class="abstract"><b>Chapter 4 - what an 8-nanometre-class machine would have to be. Working draft, version 0.1, produced by an AI system in one session and not reviewed by the author.</b> Like Chapter 3 it is a top-down statement of what each part of such a machine must reach, beside what is in hand. It is not a design. In this model, 8 nm lines do not print with the best published resist; they need a resist about twice as sharp. The light, overlay and heat budgets have a solution only if the heat corrections leave %.2f of what the dossier\'s 17 nm design leaves per watt and the wafer table accelerates at %d m/s2, %.0f times the 17 nm design\'s. None of the %d work packages has a design.</p>\n' % (HQ, ACC, ACC / 20.0, len(WP)))
    p('<div class="kicker teal">CHAPTER 4 · WHAT AN 8 nm-CLASS MACHINE WOULD HAVE TO BE</div>\n')
    p('<div class="openclaim"><b>Reviewed: version 0.1 failed its first hostile review (section 26).</b> Sections 22-25 are version 0.1 as its reviewer read it. Withdrawn by that review: the image verdict, now UNDETERMINED (it turns on a resist blur nobody publishes); the source, laser and heat figures as requirements, because the time model contradicts the maker\'s own machine; and the words \'the tighter reading\' for the overlay requirement.</div>\n')
    p('<h2><span class="num">22</span>THE REQUIREMENT</h2>\n')
    p('<p>The maker states a resolution of 8 nm for its machines of aperture 0.55, with 40 percent more imaging contrast than the machines of aperture 0.33 %s. Its optics are anamorphic: the mask is imaged eight times smaller along the scan and four times across it %s, so each exposure field is half as large and a wafer takes twice as many %s. For the EXE:5200B it reports 175 wafers an hour at 50 mJ/cm2 and 0.7 nm overlay, without saying which kind of overlay that is %s. imec printed 8 nm lines in one exposure in 2024, in a metal-oxide resist; production metal is reported nearer 20 nm pitch %s.</p>\n' % (chip("asmlexe", "ASML EXE pages"), chip("heil2015", "Heil 2015"), chip("asml5things", "ASML 2024"), chip("intel5200", "EXE:5200B reports"), chip("imec2025", "imec 2025")))
    p('<p>The requirement was fixed before anything was computed and does not change after a result (%s). It asks for 8 nm lines at aperture 0.55, judged with the best published resist blur, 3.35 nm %s, and 29 nm of focus. That figure is the 80 nm asked of the 13 nm machine %s scaled by Rayleigh\'s law; 36 nm is needed for a fifth to spare. Overlay is 0.7 nm, read as one wafer table, which is the tighter reading, with a fifth to spare. The rating is 131 wafers an hour at 50 mJ/cm2. The image bar is printed at three values because it rests on a resist blur nobody publishes: 2.0, 1.77 (the bar that reproduces a measured window %s) and 1.4 (what published chemically amplified blurs imply %s).</p>\n' % (lab(L, "V3"), chip("maas2018", "Maas 2018"), chip("smeets2016", "Smeets 2016"), chip("mack2022", "Mack 2022"), chip("dow2013", "Dow 2013")))
    p('<h2><span class="num">23</span>THE IMAGE: THE RESIST DECIDES IT</h2>\n')
    p('<p>The image model has perfect optics plus 0.21 nm of random lens error, a rigorous mask at 8x along the scan, and leaf-shaped poles filling a fifth of the pupil, as the makers say their illuminator needs %s. Only lines whose period runs along the scan are modelled, and the central obscuration of the optics %s is not.</p>\n' % (chip("bilski2019", "Bilski 2019"), chip("vanschoot2019", "van Schoot 2019")))
    p('<p>At 3.35 nm blur the steepness of 8 nm lines in focus is %.2f, so they hold no focus at any of the three bars (%s). To hold 36 nm they need a blur of %s at the middle bar, or %s at the lowest. The makers\' own slides assume 2 nm for a future resist %s. imec printed 8 nm lines in a metal-oxide resist, but only 16 nm lines in a chemically amplified one %s. In this model that means a blur near 2 nm, or a lower bar; that reading is the drafter\'s. At 3.35 nm the finest lines holding 36 nm are %s nm at the middle bar and %s nm at the lowest.</p>\n' % (e177["in_focus_at_best_blur"], lab(L, "V4"), fifth8(e177["blur_limit_for_fifth_nm"]), fifth8(e14["blur_limit_for_fifth_nm"]), chip("vanschoot2022", "van Schoot 2022"), chip("imec2024", "imec 2024"), ("%.0f" % fin["1.77"]) if fin["1.77"] else "none", ("%.0f" % fin["1.4"]) if fin["1.4"] else "none"))
    p('<h2><span class="num">24</span>LIGHT, OVERLAY AND HEAT, ON ONE BASIS</h2>\n')
    p('<p>Every overlay row is taken from the dossier\'s 17 nm machine and scaled. Its heat rows grow with the light on the wafer. The source, the heat, the share of the overlay budget left to every other row, the readings through the optics needed before each lot, and their time are then iterated until the source stands still. The light chain has eight projection mirrors, as the makers\' patents claim %s, and 192 half fields. The one published figure for an image-type reading, 1.36 nm for one reading %s, sets how many readings are needed.</p>\n' % (chip("zeiss026", "Zeiss patent"), chip("pmj2019", "PMJ 2019")))
    p('<p>With the 17 nm machine\'s heat corrections there is <b>no solution at any table acceleration tried</b>: %s. Of the %d combinations of heat correction and table acceleration tried, %d has a solution. It needs heat corrections at %.2f of the 17 nm design\'s per watt and a wafer table at %d m/s2 (%s), which puts the mask table at %d m/s2 and %.2f m/s. There the source must give %d W in band, with a drive laser of about %.1f kW at the 2019 efficiency %s, sized for mirrors that have each lost one part in a hundred %s. In the worst listed case the spare is %.1f%% to %.1f%%. %d readings are needed before each lot, one reading good to %.3f nm, %.2f times finer than published. Every overlay row must be %.3f of the 17 nm machine\'s; unlike layers then come to %.3f / %.3f nm against 0.7 nm.</p>\n' % (q1, len(sw), len(ok_pts), HQ, ACC, lab(L, "V5"), Lg["mask_table_accel_m_s2"], Lg["mask_table_m_s"]["fresh"], Lg["source_W"], Lg["laser_kW"], chip("fomenkov2019", "Fomenkov 2019"), chip("vankampen2016", "van Kampen 2016"), Lg["spare_worst"][0], Lg["spare_worst"][1], Lg["readings_before_lot"], Lg["scale_row_one_reading_nm"], Lg["gap_vs_published"], O["common_share"], *O["unlike_at_share"]))
    p('<h2><span class="num">25</span>WHAT IT WOULD TAKE, AND WHERE IT STOPS</h2>\n')
    p('<p>There are %d work packages, and none has a design (%s). %d of them wait on what nobody publishes: the resist, the optics, the dose at this power, the heat corrections, the reading and every overlay row. The drafter scores the proposal test: P1, P2 and P4 NOT MET, P3 not claimed, P5 not yet run, P6 stated. This is not a blueprint. It records how far public sources reach for an 8 nm machine. They describe the machine\'s results; they do not say how the resist, the heat and the tables get there.</p>\n' % (len(WP), lab(L, "V6"), walls))
    p('<h2><span class="num">26</span>THE FIRST REVIEW, OF VERSION 0.1</h2>\n')
    p('<p>A fresh AI session, briefed as a hostile referee, read this chapter with web access and changed nothing. It found the arithmetic sound: every figure it checked follows from the results files, and the image script rerun in a copy gave the same results. It still failed version 0.1, with %d findings (%d major, %d moderate, %d minor), scoring P1-P5 NOT MET and P6 MET. The drafter reran the figures the findings rest on, and %d of %d agree (%s).</p>\n' % (nf, gr["major"], gr["moderate"], gr["minor"], RV["compared"], RV["of"], lab(L, "V7")))
    p('<p>The four major findings:</p>\n')
    p('<p>First, the chapter\'s time and light model needs %.2f W on the wafer to give the maker\'s reported 175 wafers an hour at 50 mJ/cm2, even with no readings and fresh mirrors. That is about 4.8 kW of source, and at 1000 W the model makes only %.1f wafers an hour. Its stand-ins (the time to step and settle between fields, the wafer exchange, eight mirrors at 67 percent) therefore contradict the maker\'s machine, and the %d W source and %.0f kW laser are artifacts of them, not requirements.</p>\n' % (RV["mine"]["model_wafer_W_for_maker_175wph"], RV["mine"]["model_wph_at_1000W"], B["light"]["source_W"], B["light"]["laser_kW"]))
    p('<p>Second, the heat requirement printed is not what the budget uses: the budget asks %.3f of the 17 nm design\'s heat error per watt, not 0.15.</p>\n' % RV["mine"]["heat_per_watt_required"])
    p('<p>Third, the maker\'s own explainer %s, which the chapter cites, gives the wafer stage 8g and the reticle stage 32g, and the ledger had said no acceleration was found. Asking 640 m/s2 of the mask table is about twice the maker\'s %.0f m/s2.</p>\n' % (chip("asml5things", "ASML 2024"), RV["mine"]["mask_accel_m_s2_vs_maker_32g"]))
    p('<p>Fourth, reading 0.7 nm as one-table overlay was called the tighter reading when it is the looser one.</p>\n')
    p('<p>Among the moderate findings: the image verdict is withdrawn as UNDETERMINED, because the resist blur and bars, calibrated at coarser pitches, forbid the 8 nm lines imec printed %s. Unlike layers already exceed the 0.56 nm a fifth allows. And 36 nm of focus keeps %.1f percent over 29 nm, not a fifth.</p>\n' % (chip("imec2025", "imec 2025"), RV["mine"]["focus_fifth_spare_percent_at_36nm"]))
    p('<p>The referee judged that most of this is work within reach: calibrate the time model against the maker\'s throughput, fix the heat bookkeeping, score a matched overlay case. P1 and P4, as in the earlier chapters, rest on designs and instruments nobody publishes. The chapter stops here, at its planned single review. This is how far public sources reach for an 8 nm machine: the image turns on the sharpness of a resist that is not published, and the machine budgets need the maker\'s own stage, light and heat figures before they become requirements.</p>\n')
    p("<!--/slot:body-->\n<!--slot:cites-->\n<!-- cite fields. who / what / src. Re-stated in full in this chapter; never a back-reference. GENERATED by blueprint8/doc8.py. -->\n<script type=\"application/json\" id=\"cites-data\">")
    p(json.dumps({k: dict(who=v["who"], what=v["what"], src=v["src"]) for k, v in sorted(CARDS.items())}, indent=1, ensure_ascii=False))
    p("</script>\n<!--/slot:cites-->\n<!--slot:foot-->\n\n<footer>\n  <b>About this chapter:</b> Chapter 4 of Dossier EUV-001, on its own page. It is a living page: it stays open, is amended as the work goes on, and carries no DOI. Its working document is blueprint8/SPEC8.md in the repository, generated from its results files.\n  <br><br><span class=\"mono\">An Open Dossier · CC BY 4.0 · AI-assistance: researched, drafted and checked by an AI system (Claude) on 14 December 2026; not yet reviewed by the author. Nothing here is ASML's design or budget.</span>\n</footer>\n\n<!--/slot:foot-->")
    page = "\n".join(P) + "\n"
    return md, page, len(WP)
if __name__ == "__main__":
    md, page, n = render()
    open(os.path.join(HERE, 'SPEC8.md'), 'w', encoding='utf-8').write(md)
    open(os.path.join(REPO, 'editions', 'chapter-4.source.html'), 'w', encoding='utf-8').write(page)
    print("wrote SPEC8.md and editions/chapter-4.source.html (%d work packages)" % n)
