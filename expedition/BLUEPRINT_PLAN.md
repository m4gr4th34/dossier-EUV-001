# Blueprint research pathway

Working plan for taking Dossier EUV-001 from "how ASML does it" to a first
blueprint: a design for a machine that reaches the same result at comparable
speed. Written by the AI drafter on 2026-12-08 at the author's direction
("map out a research pathway forward for yourself ... without needing me to
handhold every step"). **The author has not reviewed this plan.** It is a
process document, not a claim; claims live in the paper and the ledger.

## The goal, stated so it can be judged

Author's requirement (2026-12-08): reproduce the END RESULT of leading-edge
lithography at COMPARABLE OR BETTER SPEED than ASML. Not a copy of ASML's
machine.

What paper can honestly deliver, and what this plan aims at:

> A complete, self-consistent design in which every number is sourced or
> derived and machine-checked, and every subsystem either (a) points to a
> published demonstration at the required performance, or (b) names the
> experiment that would settle it. Plus a ranked risk register.

What paper cannot deliver: proof that the machine competes. Fabrication yield,
lifetime, uptime and cost are measured on hardware. Any overall probability of
success is a FORECAST and belongs to the author.

## Working target ("T-2019")

Chosen by the drafter; the author may overrule.

- EUV projection scanner, 13.5 nm, NA 0.33, 4x, 26 x 33 mm field, six-mirror
  projection optics. Forced by speed: section 10 of the paper shows a small
  field cannot reach it, and maskless writing is ruled out by data rate.
- About 135-170 wafers/hour (the NXE:3400C class of 2019), run in pairs to
  match one current machine. Reason: it is the most documented generation
  (the 250 W source operating point is fully published), its early optical
  designs are believed to be in expired patents, and halving the speed
  quarters the stage accelerations.
- Overlay target: 0.9 nm matched-machine, as in section 09's tree.

## Resolution ladder (author's direction, 2026-12-08)

"You can start by reverse engineering a 17nm [line], and then move on to 13 and
then 8." Adopted. One complete machine is carried through every stage at each
rung before climbing. Sources stay public documents and physics; nothing is
reverse-engineered from hardware.

| Rung | Lines | NA | Optics | Status |
|------|-------|----|--------|--------|
| 1 | 17 nm (k1 0.32) | 0.25 | six mirrors, the 1999 Hudyma layout (US 6,033,079) | design traced and verified (D1); carry this rung through stages 2-10 FIRST |
| 2 | 13 nm | 0.33 | six mirrors, a different layout (the 1999 one is obscured above about 0.27) | DESIGN IN HAND AT NA 0.30 (D3, 2026-12-08): US 7,375,798 Table 14 recovered from scrambled text and verified by ray trace (mag 0.249999, NA 0.2965, 0.21-0.25 nm RMS after refocus; mirror diameters match the patent). Prints 14.4 nm at k1 0.32, 13 nm at k1 0.29. DONE (D4): unobscured (10.7 mm clearance); tilt 0.31 nrad and shift 0.14 nm per mirror; WARNING: chief ray at the mask is 9.3 degrees (production 6) - model mask shadowing and multilayer angular bandwidth before relying on it. STILL TO DO: compare with the printed patent by eye; mask-angle imaging study; then carry it through stages 2-10 (more light per pulse needed? larger M4 at 0.61 m). No readable unobscured 0.33 design found (L1); own redesign from this layout is the route to 0.33 |
| 3 | 8 nm | 0.55 | anamorphic 4x/8x, obscured, much larger mirrors, half field | STEPPING STONE TRACED (D6, 2026-12-08): an eight-mirror rotationally symmetric 4x NA 0.5 obscured design (US 8,004,755 FIG. 11) verified by ray trace to within x2 of its stated wavefront; the anamorphic design is still not in hand. Earlier note: described in the paper (section 04); no design in hand. Leads (L1): US 8,208,200 (NA 0.5-0.7, 8x, obscured, free-form) and US 9,013,677 (NA 0.5, 4x, 2 x 26 mm, obscured, free-form); tracing them needs free-form (XY-polynomial) and decentred-surface support in the ray tracer |

The "Working target" below now applies to rung 1 with NA 0.25 in place of 0.33;
the speed target is unchanged.

## Evidence classes (used in the confidence ledger)

- **D** demonstrated: open literature shows the required performance in hardware.
- **N** near: demonstrated within about 3x of the requirement, or at smaller scale.
- **P** on paper: derived or simulated here; no hardware evidence found.
- **X** unknown: no public route found. Each X needs a named experiment.

Drafter's confidence per item is stated as low / medium / high with one line of
reasoning. It is the drafter's, not the author's.

## Stages

Each stage ends with: code committed under `blueprint/`, a short labelled
section in the paper, ledger rows, declared checks, findings in the audit
trail, and this file's status table updated.

| # | Stage | Exit test | Status |
|---|-------|-----------|--------|
| 0 | Target and method | This file committed | DONE 2026-12-08 |
| 1 | Projection optics | A public six-mirror prescription found, ray-traced independently (NA, field, wavefront), and toleranced: figure, tilt and position sensitivities replace the assumed 1 m lever arm of B5. Mirror sizes and asphere departures listed. | PART DONE 2026-12-08: US 6,033,079 (NA 0.25) traced and toleranced, ledger D1/B5. Also done (D2): opened to NA 0.33 the traced design gives 0.92 nm RMS BUT IS OBSCURED (clearance +7.5 mm at 0.25, -11 mm at 0.30, -27 mm at 0.33), so the layout cannot be opened up; shape-only re-optimisation (design033.py) barely moved. Curvature stability about 1.9 ppb per mirror. DECISION PENDING FOR THE AUTHOR: the only verified public design is NA 0.25 (about 17 nm lines at k1 0.32, the NXE:3100 class); reaching 13 nm needs either the unread NA 0.30 Zeiss table (14.4 nm), a genuine redesign with spacings and field radius free under a clearance constraint, or later public designs (search Zeiss patents 2008-2012, possibly free-form). Lesson: check geometry before wavefront. Evidence class so far: optical DESIGN = N (public prescription verified at 0.25; a 0.30 table exists in US 7,375,798 Table 14 but the machine-readable text is corrupt - read it from the printed PDF pages and trace it); optical FABRICATION and METROLOGY = X until sourced. MIRROR ROUTE (2026-12-08, J1/J2): evidence class for fabrication and metrology moved X -> N (Nikon EUV1 full-field NA 0.25 optics at 0.4 nm RMS, abstract only; Berkeley PS/PDI accurate to 0.038 nm, needs a synchrotron). Unread: how surfaces are figured (ion-beam figuring, computer-controlled polishing), substrate materials, visible-light interferometry of single aspheres; the Nikon paper itself. STILL TO DO: trace the 0.30 table; re-optimise or find a 0.33 design and check obscuration; figure-error sensitivity per mirror; fabrication and metrology route (start from the Berkeley/SEMATECH micro-field optics literature and at-wavelength interferometry) |
| 2 | Illuminator and light budget | Reflection count fixed; the 1.4-2.3x unexplained loss (K3, O3) either found in the literature or carried as margin; etendue checked | FIRST PASS 2026-12-08: candidate found (E1) - spectral filtering by eleven reflections over-counts by 1.6-1.7 (blueprint/light/passband.py); needs a sourced mirror bandwidth and source spectrum. Reflection count kept at 11 (4 illuminator, mask, 6 projection). STILL TO DO: source the bandwidth; fly's-eye fill loss; etendue of the NA 0.25 field against the plasma; rung-1 operating point = the published 250 W / 21.5 kW point |
| 3 | Source | 250 W operating point reproduced as a power/timing budget; collector lifetime and debris route sourced; accelerator source assessed as the alternative | FIRST PASS 2026-12-08 (G1): per-droplet energy and photon budget, heat load, and the tin-cleanliness demand (a few ppm) derived from the published point. Evidence class D, by its maker only. STILL TO DO: debris-mitigation design from public sources (hydrogen flow, stannane chemistry); independent demonstrations (e.g. other source makers); laser chain; accelerator alternative |
| 4 | Stages and control | Time-domain simulation of a dual-stage scan (feedforward + feedback) giving moving-average and moving-standard-deviation errors against B2 and B7; isolation against B3 | FIRST PASS 2026-12-08 (E2, blueprint/stage/servo.py): rigid single-axis scan meets the 0.28 nm share (MA 0.2 nm, thin margin) and the blur budget; settling 4-30 ms depending on feedforward accuracy and timing; rung-1 timing closes at 170 wph with 54 ms to settle. Evidence class N. STILL TO DO: flexible mode near 1 kHz; long-stroke/short-stroke coupling and cable forces; mask stage at 4x; floor vibration through the 0.5 Hz mounts; six axes |
| 5 | Heat | Finite-difference wafer model with clamp and cooling, against B6; mirror and mask heating against B5 | FIRST PASS 2026-12-08 (E3): analytic budget shows the clamp is too slow within a field (time constant 1.3-4 s vs 0.117 s), so cooling from above is required; sized a cooling plate (0.1 mm gap, 2.5 K colder, matched to 10%). Evidence class N (ASML describes such a hood; its numbers are not public). STILL TO DO: thermoelastic model of a clamped wafer (burl friction); mask heating; mirror heating at 250 W with the traced footprints |
| 6 | Measurement | Alignment, levelling and position sensing schemes with noise budgets; overlay budget closed end to end | FIRST PASS 2026-12-08 (G2): alignment is not photon-limited (1 part in 17,000 of a cycle, 7e6 photons); focus 22 nm per contributor; mask height 16 nm at 4 degrees; overlay could relax to 3.4 nm on this rung. STILL TO DO: sensor schemes from public literature, systematic errors (mark asymmetry), calibration scheme, end-to-end budget closure |
| 7 | Vacuum, contamination, mask | Hydrogen environment, mirror lifetime, pellicle or no pellicle | FIRST PASS 2026-12-08 (H1): mean free path, absorption, monolayer time, mask particle and mask heating sums. STILL TO DO: sourced hydrogen cross-section and cleaning chemistry; carbon and oxidation rates from literature; pellicle decision; mask clamp design |
| 8 | Integration | Throughput model reproduces 135/170 wph; full error budget closes; open items listed | FIRST PASS 2026-12-08 (H2): model gives 170 and 141 wph (spec 170 and 135) with one fitted number, a 3.6 s wafer swap. STILL TO DO: error budget closed end to end with the simulated and traced sensitivities; second axis and step moves; availability |
| 9 | Adversarial review | Fresh hostile-referee pass on each stage; findings published | todo |
| 10 | Risk register and gate | Ranked hardware experiments with cost/time class; author decides on forecasts and release | DRAFT 2026-12-08 (H3): nine risks ranked, mirrors first; drafter's judgment only. STILL TO DO: cost/time class per experiment; author's review; forecasts are the author's |

Stage 9 runs after every stage, not only at the end.

## Queue (author, 2026-12-08 evening: "keep going until you hit something undiscovered, stop waiting on me at every step")

Work the top unfinished item, record the result, move on. Do not pause for the
author between items. STOP and report only when an item cannot be advanced by
public sources or by derivation ("undiscovered"), or for a release or forecast.

1. DONE - mask-angle cost of the NA 0.30 design (D5).
2. DONE - sourced (Cymer US 7,394,083: single mirror 0.6-0.7 nm, ten mirrors 0.27 nm). E1 revised: colour over-count is only 1.2-1.3; a factor of 1.1-1.9 of the missing light is still unexplained (candidates not yet examined: illuminator fill, gas absorption, grazing mirrors, margins).
3. DONE - read (Zeiss 2007 slides, Zygo/SEMATECH 2013 slides, LLNL 1998, Zeiss substrate patent US 8,870,396). Single-mirror figure and finish at the needed level are published by three makers, and laser tests repeating to 16-20 pm by two (J3-J6): grade D for one mirror, N for a full set at size. WALL OF A KIND: the process recipe (removal functions, dwell software, test optics and their calibration) is not published anywhere found; it is craft to be learned by doing, not physics to be discovered. Roughness is also a second candidate (x1.05-1.24) for the missing light.
4. DONE - `blueprint/stage/flex.py` (E4). A 1 kHz non-collocated mode makes the 300 Hz loop unsafe (18-28 deg margin); 200 Hz + notch + snap feedforward + 0.01% mass settles in 14 ms; a 2 kHz mode behaves as rigid; 500 Hz is fatal to throughput (180 ms). Feedforward must lead by 1.5 samples (corrects E2). Mask stage scales to the same wafer-level numbers. NOT DONE: six axes, many modes, position-dependent dynamics, sourced mode frequencies.
5. DONE - `blueprint/heat/wafer.py` (E5). In-slit movement of a field embedded in a cold wafer is 3-6 nm (11-20x the share; B6's 56x was an overestimate). E3's 10 mm plates cut it only 2x (pre-chill ahead and warmth behind push the same way); 2.5 mm plates at 10 K cut 6x; cubic per-field correction leaves 0.15-0.3 nm. NOT DONE: sourced clamp stiffness and friction limit, bending, many fields in sequence, infrared.
6. PARTLY DONE - `blueprint/budget/overlay.py` (E6): three of ten terms simulated (stages, wafer heat), seven still allowances; 0.86 nm in quadrature vs 0.9, 2.7 nm as a plain sum. Rung 1 needs only ~3.4 nm (a fifth of 17 nm), rung 2 ~2.9 nm, so both close even as a plain sum. STILL TO MODEL: alignment sensor, mask heating, mirror steadiness (frame + mirror servo), wafer clamp, mask height.
7. PARTLY DONE - a public NA 0.5 design that the existing tracer CAN follow was found and traced (D6: US 8,004,755 FIG. 11, eight rotationally symmetric mirrors, 4x, obscured; mag/NA/obscuration reproduced, wavefront 0.08 waves vs stated 0.044, within the table's printed precision). It is a stepping stone only: 4x at NA 0.5 puts rays on the mask at 1.5-15.8 degrees. STILL TO DO: free-form, decentred surfaces in the tracer; obtain and trace an anamorphic 4x/8x design (leads US 8,208,200, US 9,013,677; tables not yet reached); compare D6's table by eye with the printed patent.
8. DONE 2026-12-08 - 25 findings, all published in the audit trail ('Second referee pass'); 13 resolved, 12 open. Withdrawn as a result: the 2 kHz mode requirement (E4), 'budget closes on paper' and the fourfold-looser ladder (E6), 'demonstrated' for mirrors, 'verified' for D6. NEXT QUEUE (not started): (a) recompute K3 and everything downstream with consistent turnaround times; (b) redo wafer heating at a consistent dose/speed with many fields and a real gas model for the cooling hood; (c) free-form tracer and an anamorphic design; (d) compare the D6 and D3 tables by eye with the printed patents; (e) model the seven unmodelled overlay terms, mirror servo first; (f) illuminator and collector design.

## Rules for whoever continues this (human or AI)

1. Read `CLAUDE.md` first. Its doctrine governs: every label true; vendor
   numbers REPORTED; fix the paper, never the tolerance.
2. Public sources only: papers, expired or published patents, vendor public
   pages. Nothing proprietary, leaked or reverse-engineered from hardware.
3. Design-study depth. If a stage would produce manufacturing instructions for
   export-controlled equipment rather than an analysis of public knowledge,
   stop and put the question to the author.
4. Compute, do not estimate: every stage's numbers come from code in
   `blueprint/` that anyone can run.
5. A derived design is the dossier's reference design. Never word it as ASML's.
6. When a search finds that an assumption was wrong, say so in the audit trail
   as a RESOLVED finding and fix every copy.
7. Stop and ask the author only for: releases, forecasts, label doctrine,
   scope of the dossier, and rule 3.

## Known scope problem

The paper's title is about ASML's machine; stages 1-10 design a different one.
Recommendation to the author: freeze Chapter 1 at the end of section 08 and
make the blueprint its own chapter. Until the author decides, new material
goes into the working draft, labelled.

## QUEUE 2 (author, 2026-12-09: "don't stop until you can say 'I have a blueprint'")

The bar is the acceptance test A1-A8 in `blueprint/BLUEPRINT.md`. Work these in
order in self-scheduled runs (CHAIN 2: at most six runs, one scheduled at a time;
each run ends by committing, updating the acceptance table, and scheduling the next
unless A1-A8 all pass or a wall stops the work). Never write "I have a blueprint"
unless every criterion passes.

- DONE in chain 2, run 2 (2026-12-09): thick-mask estimate (E10: rung 1 steepness 2.3; rung 2 prints 14.4 nm but not 13 nm at 9.3 degrees); illuminator mirror count sourced (four; light gap now 1.2-2.8); section 08's superseded numbers listed in place (item 4, done by listing, not by recomputation). NEXT: third referee pass, then re-score; then the 13 nm question (needs an NA 0.33, 6-degree prescription: none public found).
- DONE in chain 2, run 1 (2026-12-09): item 2 first pass (G4: illuminator outline, etendue, reflection count - the light gap is 1.2-5.8 and CANNOT be closed without a published transmission or mirror count: a reading wall); item 3 first pass (E9: two more terms sized, three turned into specifications). Item 4 NOT done (section 08 still on the old 0.60%, flagged in the paper).
- DONE earlier: image estimate and photon count (E8; item 1 below, first pass - a rigorous mask model is still owed); throughput refit (H4); mirror steadiness, mask heating and alignment sized (E7); BLUEPRINT.md v0.1.
1. Image simulation for rung 1: partially coherent aerial image of 17 nm lines at NA 0.25 with 8.5% flare, 0.49 nm aberration, stage blur; contrast and dose sensitivity (A2). Photon shot noise per feature at 20-30 mJ/cm2.
2. Illuminator and collector: source the collector's size, reflectivity and the illuminator's mirror count; build a source-to-wafer budget; test what is left of the missing light (A1, A3).
3. The remaining overlay terms: frame thermal drift, wafer clamp flatness to overlay, mask height and flatness, mask alignment; a sourced limit for wafer alignment (A5).
4. Recompute section 08's downstream numbers on H4 (referee finding 6).
5. Rung 2 end to end on the recovered NA 0.30 design, with the same models.
6. Third hostile-referee pass on everything since the second; fix; re-score A1-A8.

## QUEUE 3 (after the third referee pass, 2026-12-09)

The third pass (18 findings, 9 major) showed that fast hand estimates do not survive
review: most of what chain 2 added was withdrawn or relabelled, and four criteria
(A9-A12) were added. No criterion passes. Rule for the remaining runs of chain 2:
fewer claims, each one checked against a known case before it is written down; no
new "sizes" from one-line formulas.

1. DONE, and NOT A WALL (chain 2 runs 3 and 6, D7): over the full 2 mm strip the search reaches a mean of 0.17 nm (0.31 at the edges), stopped at its iteration cap. The fourth referee showed, and reopt_narrow.py confirms, that over a 1 mm strip the same variables reach 0.04-0.10 nm (two tracers agree). The "wall" recorded here in run 3 is WITHDRAWN: it is a trade of strip width against image quality. Left: tolerance the 1 mm prescription; budget the narrower strip in the throughput model. Original item: A better-corrected rung-1 prescription: re-optimise the six-mirror NA 0.25 design
   over all aspheric terms and spacings with a proper merit function (field-weighted
   RMS wavefront plus distortion and telecentricity), starting from D1. Earlier
   shape-only attempts did not converge; if this one does not either, that is a wall
   (a real design needs a lens designer or the unpublished modern prescriptions).
2. DONE (chain 2 runs 4 and 6, E10, E12): `blueprint/imaging/rcwa.py`, five validations (the fifth, a weak-grating limit, added after the fourth referee pass). Rung 1 steepness 2.2-2.6 at 4 degrees. Rung 2 at 9.3 degrees: the poor figures of run 4 came from a mask made for 6 degrees and are WITHDRAWN as a conclusion; with the mask tuned for the angle, 14.4 nm lines 2.1-2.3 and 13 nm lines 1.2-1.9. Original item: A rigorous one-dimensional mask calculation (coupled-wave, with a real multilayer
   stack) validated against a bare multilayer's known reflectivity curve; rerun E10.
3. FIRST STEP DONE (chain 2 runs 5 and 6): depth of focus through the validated mask calculation (E11: 290 nm with matched poles, 90-200 nm with broad poles depending on the bar; the comparison with a reported 60 nm control is WITHDRAWN; focus feeds overlay through pitch, 0.09-0.28 nm at 60 nm) and a per-element power bookkeeping (H5; its ranges hold only if the missing light is lost elsewhere). NOT a focus budget (no sourced wafer/levelling/mask flatness) and NOT a thermal model. Original item: a focus budget (A9) and a mirror heat-load estimate (A11) - only from sourced inputs.
4. DONE (chain 2 run 6): fourth referee pass, 14 findings (5 major), 11 resolved, 3 open; BLUEPRINT.md is v0.3; no criterion passes.

## CHAIN 2 ENDED (2026-12-09). Nothing further is scheduled.

Six self-scheduled runs. The acceptance test stands at: A1, A4, A6, A8 PARTLY; A2, A3,
A5, A7, A9, A10, A11, A12 FAIL. "I have a blueprint" cannot be said.

## LEFT AFTER CHAIN 2 (for whoever continues; none of it is started)

Doable by calculation from here:
1. Tolerance the 1 mm-strip prescription (D7) and put the narrower strip into the throughput model (H2, H4).
2. Feed the traced design's own aberrations, the second polarisation and a resist blur into the image and focus calculations (A2 second clause, A9).
3. Add a through-pitch focus term to the overlay budget (E9, E11).
4. Re-optimise the NA 0.30 design the same way and rerun rung 2 with a tuned mask (E12).
5. A thermal and deformation model of the first mirrors and the mask from H5's loads (A11).
6. Line-width and dose budget (A10); measurement architecture (A12).

Walls (need people or data, not more reading):
- mirror making and absolute testing at 0.05 nm (a maker's craft and metrology);
- a published end-to-end light budget or collector/illuminator prescription (factor 1.4-3 unexplained);
- an anamorphic high-NA prescription and a free-form ray tracer for rung 3;
- a real machine's error budgets and disturbance spectra.

Author's decisions, untouched: forecasts F1-F5; any release; freezing Chapter 1 and giving the
design its own chapter; the REPORTED-label doctrine question.

## CHAIN 3 (started 2026-12-09): Chapter 2, a PROPOSED blueprint for the 17 nm machine

Author, 2026-12-09 morning: "keep going ... make a new chapter for 17nm blueprint, until you
have a blueprint, once you do, then there will be a 13nm chapter until you have a proposed
blueprint for that, and then a new chapter for 8nm ... that way at least engineers have a
blueprint they can try to implement and come back with feedback ... without even a proposed
blueprint, there's very little incentive for an engineer to do any of the hardware work".

What changed: the bar. "Proposed blueprint" = the proposal test P1-P6 in
`blueprint/BLUEPRINT.md`. The verification test A1-A12 stays as the higher bar and is still
scored. Say "I have a proposed blueprint for the 17 nm machine" only when P1-P6 all pass
after a fresh referee pass. Rules carried over: every claim checked against an independent
answer before it is written; no "walls" from one failed attempt; never ASML's design; no
shop recipes; releases and forecasts are the author's.

Chapter mechanics: a chapter is a release tag. Chapter 1 is unreleased, so Chapter 2's draft
shares the working-draft page (sections 09-10) until the author says "release chapter 1"
and rules on forecasts F1-F5. Do NOT tag anything without that.

QUEUE 4 (one item per self-scheduled run; each run ends by scheduling the next):
1. DONE (run 1): chapter marker, proposal test, first-order tolerances of the 1 mm prescription (D8).
2. DONE (run 2; E13, E14; rcwa.py now TE and TM, system.py): unpolarised steepness 2.46 with matched poles, 250 nm of focus; wavefront budget 0.23 of 0.30 nm with 0.04 nm mirrors; pattern moves 1.7 nm per nm of wavefront, so the static part must be calibrated out (conjecture); focus allowances 46 nm. Original item: Imaging and focus budget: the traced design's own aberrations, the second polarisation and a
   resist blur in the image; a wavefront budget table and a focus budget table with allocations.
3. DONE (run 3; G5, E15; light/budget.py): light allocated element by element - illuminator geometry must pass 66%; 1.30 W gives 136 wafers/hour at 20 mJ/cm2 (80% of the 2019 machine's published figure); dose 0.39 of 0.5%; line width 0.15 of 0.34 nm; a 1 mm strip does not worsen wafer heating. Original item: Light, dose and line width: the light budget written as an allocation per element that
   multiplies to the adopted 0.5%; illuminator and source design values with tests; pulses per
   point and a dose budget; wafer heating rerun for a 1 mm strip.
4. DONE (run 4; E16, G6, H6; budget/overlay17.py): twelve rows, 0.77 nm in quadrature against 1.18 (35% to spare; 2.57 as a plain sum; 58% of the variance is allowance); measurement architecture chosen; mask front 2-7 K warmer than its back; cooling plates 5.6 K below the wafer; mirror heat must be balanced to 0.06-0.6 W - the tightest thermal requirement, no design. Original item: Overlay at the rung's own target (1.2 nm: the same share of the line width as the 0.9 nm
   machine), with a through-pitch focus term; measurement architecture; sensor, hood and
   mask-cooling design values; mirror heat as a requirement on the coating and cooling.
5. DONE (run 5; G7, E17; build_tests.py -> BUILD_TESTS.md, consistency.py): 22 build tests covering 16 ledger rows and 44 allowances; ten specification sheets; source specified at 300 W with 250 used (the light budget's 20%); BLUEPRINT.md is v1.0-candidate with P1-P4 judged met by the drafter, P5 not run. Original item: Build tests BT-n for every OPEN-UNVERIFIED row and every allowance; a specification sheet
   with an acceptance test per subsystem; BLUEPRINT.md as a v1.0 candidate.
6. DONE (run 6): fifth referee pass - 18 findings, 5 major; the candidate FAILED (P1-P5 not met). Mask, image, ray trace and arithmetic were rebuilt independently and agree; the focus, overlay, heat and light budgets do not stand as stated (E18). Original item: Fifth hostile-referee pass on the candidate; fix; score P1-P6; final statement. If P1-P6
   pass: say so, and ask the author for the release that seals Chapter 2 and opens the 13 nm
   chapter. If not: say exactly which condition fails and why.

## CHAIN 3 ENDED (2026-12-09) - verdict: CANDIDATE, NOT PROPOSED

The candidate failed its fifth referee pass. No wall was found. The author's standing
instruction is to keep going until there is a proposed blueprint, so the work continues as:

## CHAPTERS ARE SEPARATE LIVING PAGES (author, 2026-12-09 10:36 PT)

"create the chapters as separate pages, but don't doi anything." Done: `index.html` is Chapter 1
(sections 01-08, 11-13), `chapter-2.html` is Chapter 2 (sections 09-10), `lineage.html` lists them;
`provenance.json` says `doi_archived: false`. No Release, no tag. The paper is still AUTHORED as one
file in the scaffold (body_v2.html, split at the `<!--chapter:2-->` and `<!--chapter:1-->` markers by
build.py), so "insert before `<h3>What a blueprint still needs</h3>`" still works; rebuild.sh renders
both. A new chapter (13 nm) = a new marker pair, a new source, one more line in `EDITIONS`, one more
`<li>` in `editions/lineage.source.html`. Each chapter must read alone (no pointers into another
chapter; its own citation cards). Gaps to raise upstream: no markdown twin or projection gate for
Chapter 2; one shared console and `avenues.json`.

## CHAIN 4: rework the budgets the fifth pass broke (QUEUE 5)

One item per self-scheduled run; the list is "What must be redone" in `blueprint/BLUEPRINT.md`.
Rule added: a budget is computed with EVERY allowance switched on at once, by a script that
owns it, and the consistency check reads the tables' rows, not strings.
1. DONE (run 1; E19, E20): stages at the design's parameters - 16 ms settling and mass to 0.03% give 0.18/0.17 nm; flex.py and wafer.py checked independently (wafer.py had a 3% dose defect, fixed); consistency.py now reads the tables row by row with a self-test; budgets17.py owns the tables that had no owner.
2. DONE (run 2; E21, E22): with every allowance on the focus range is 90 nm at 8.5% flare (fails) and 140 nm at 5% flare; the design asks for 5% flare (mid-scale roughness 0.10 nm) and a resist blur of 3 nm or less; focus 46 of 70 nm; poles equal to 2%.
3. DONE (run 3; E23, E24, H7, H8, H9, J7, J8, G8), and the main result is a FAILURE the earlier budgets hid: mirrors at 0.04 nm misplace 17 nm lines by 0.9-1.0 nm between two machines and the design has no corrector (its mirror movements reach four shapes); the correction conjecture is withdrawn and the overlay claim narrowed to errors that change, on one machine. Mirror heat: unheated 10-146 times the allowance; heaters steady to 0.06-0.26 W, mirrors figured hot. Coatings in the wavefront table (total still 0.23). Sensors 6 pm, mounts 8 pm, 0.8 mK, one calibration per lot. Plates 11-22 K below the wafer. Inputs for run 4 are in `overlay17.RUN3`.
   OPEN DESIGN QUESTIONS this run leaves (not walls yet - each has an obvious next calculation): (a) can more correctable shapes be had - the tracer has only half of each mirror's rigid freedoms, and a higher-order correction along the strip would cut it to about 0.6; (b) what do other patterns in the same layer do (only 17 nm lines across the scan are computed); (c) a heater and cooling layout; (d) whether real figure errors are spread as assumed.
4. DONE (run 4; E25, E26, G9). Corrector found for part of the fixed placement error: mirror movements that add no wavefront error give an offset, a rotation and a bow (three shapes, no more). Mirror figure defined over the used area. Overlay on one convention: one machine 0.83 of 1.05 nm (21%; four allowances tightened to get there), two machines 1.14-1.18 of 1.18 nm (no margin), neither closes at 0.8/0.9. Light: 1.5% without the reserve, 22% with it counted once as margin. Throughput model 11% low out of sample.
   WHAT STILL STANDS BETWEEN THIS AND A PROPOSED BLUEPRINT (for runs 5 and 6 and the author): (a) the two-machine overlay has no margin - P2 as written fails unless the claim is stated as one-machine overlay with the two-machine figure reported beside it (decide this explicitly in the rewritten P-table; do not hide it); (b) the tightened allowances (4 pm sensors, 0.20 nm alignment, 11 nm mask height) have no evidence they can be met - they are build tests; (c) no heater design; (d) the light margin exists only if the reserve is real and unspent.
5. DONE (run 5; G10): 25 build tests, every pass mark a number, all six mirrors and every allowance covered (67), unverified rows derived from BLUEPRINT.md itself; consistency.py checks labels, per-mirror figures and more self-test rows; BLUEPRINT.md v1.1-candidate rewritten from the title to the A-table, with an explicit claim (one machine) and explicit limits (two machines without margin, one pole setting, light margin = the reserve). Fifth-pass findings 13, 14, 18 resolved: all 18 answered.
6. DONE (run 6; E27, E28): sixth referee pass - 11 findings, 4 major; v1.1 FAILED (P1-P5 NOT MET, P6 MET). Sound when rebuilt independently: ray trace, footprints, sensitivities, pattern-shift slopes, the three placement shapes, every table's arithmetic, light chain, plate conductance, second-mirror heat. Broken (each confirmed by a rerun): throughput is 130 wph, not 136, because the scan length omitted the arc's 2.96 mm depth; the 'bow' is the magnification and costs 4.4 nm across the scan per nm; no cross-scan overlay budget exists; two machines are 0.89-1.26 nm depending on the assumed polishing spectrum (1.16-1.22 at the two published ones without the 36-term fit) and 17-25% of conforming pairs exceed 1.18; one-machine 0.83 of 1.05 nm needs independent rows, like-on-like lines and one direction. CHAIN 4 ENDED HERE; reported to the author; NO run 7 scheduled.

## QUEUE 6 = CHAIN 5 (started 2026-12-09 after the author's reply)

AUTHOR, 2026-12-09 12:54 PT: "130 is acceptable, to get to a first attempt blueprint ... let's get into the
same ballpark first." Requirement is now 130 wafers/hour. AUTHOR, 12:58 PT: "yes, let's do one machine now ... get into the lithography club ... and THEN we try to
climb the ladder". P2's overlay condition is ONE-machine overlay for the first-attempt blueprint (his
amendment, recorded above the P-table); two-machine overlay is reported beside it as a limit, not worked
toward in this chain. Item 4 below is therefore DECIDED: one-machine scope. Items 2 and 3 still apply to the
one-machine figure (both directions, shared causes, more than like-on-like lines).

WHAT STANDS BETWEEN v1.1 AND A PROPOSED BLUEPRINT, in the order a chain would take it:
1. DONE (chain 5 run 1; G11): 130.4 wph against the author's 130, no margin without the source reserve (21% in watts, 9.7% in wafers); a 30 m/s2 table would give 137 (not adopted - decide in run 5 whether to adopt it and re-simulate the tables); finding 7's text contradictions repaired except the chapter's superseded paragraphs. Original item: Light and throughput at the true scan length (36.96 mm), in `light/budget.py` and `throughput17.py`, with the arc depth as a named input and a check of the scan length against the ray trace's own field geometry. Then a design position: 7% more light at the wafer, a faster table, a narrower arc, or the requirement restated (the requirement is the AUTHOR's). Propagate to BT-20 and the fit to the maker's machine.
2. DONE (chain 5 run 2; E29, E30): along the scan the claim closes with 20% only for fine lines over fine lines with independent rows (0.83; fine over coarse 0.97-1.01; groups 1.05); across the scan 0.87 nm (17% at the high heat loads) and only with the scale measured at every wafer (BT-26); mirror heat moves a coarse feature 0.81-1.10 nm sideways at the arc's ends - NEW OPEN MAJOR, to be reworked with the mask in run 4; the both-axes corrector holds in the real ray trace. FOR RUN 5: decide whether to tighten the field mirrors' heat steadiness (shape row 0.33 for 20%), and what the claim says about coarse features and shared causes. Original item: Overlay in BOTH directions on one convention: a cross-scan table (fixed part from `cross17.py`; changing rows for tables, heating, drift, alignment across the scan), the corrector solved for both axes together with linearity checked at the movements it needs, and the shared-cause rows (two tables; three heat rows; drift with frame) added as groups unless a model shows them independent.
3. PARTLY DONE (chain 5 run 4): BT-02 specifies figure by ripple band and reports the spectrum; BT-06 is per machine with a percentile; the two-machine pair statistic is in the stated limit. OPEN: ripples between the figure and flare bands are in no model. As first written: The fixed placement term made honest: mirror figure specified by ripple band (the result runs 0.22-0.67 nm per machine with the band), computed without the 36-term fit, reported per PAIR of machines with a stated percentile, and for more than like-on-like 17 nm lines (34 nm lines, a coarse feature, the other line direction).
4. Two machines: either a means (better mirrors, machine-specific masks, an adjustable mirror surface) with its cost, or a one-machine scope written into P2 itself - which only the AUTHOR can decide; the sixth referee's reading is that the narrower claim dodges P2 as written.
5. DONE as a calculation (chain 5 run 3; H10, H11): heat taken directly on the mirror, in time (it overshoots), against three masks; steadiness per mirror 0.05-0.65 W, 2.4% at the tightest; cross-scan budget closes at 0.74 of 1.05 nm (29%) with the scale measured at every wafer; fixed two-spot heaters cover ONE FAMILY of masks (17 nm lines and spaces up to half clear, coarse features up to 35% clear) - an open major finding and a stated limit; BT-03 redesigned. No heater design. FOR RUN 5: check the thin-mask order count against rcwa.py; state the mask family in the claim. Original item: Mirror heat as a function of the mask (clear fraction, pitch) as well as the poles; a heater concept; BT-03 redesigned so it can tell heaters from real light and does not ask for less than the metrology resolves.
6. DONE (chain 5 run 4; G12): every pass mark is a number and every test states its instrument and reference. RESULT: 15 of 26 tests stop at one of seven metrology walls (absolute figure near 0.012 nm; heated mirror; in-machine wavefront 0.02 nm; printed position 0.05-0.1 nm; mark accuracy; 4 pm over a lot; image sensor 0.05 nm); the other 11 on instruments judged ordinary, no figure on file. BT-06 per machine at the 90th percentile (0.28 nm). NEXT CHAIN: read metrology sources (overlay tools, picometre interferometry, absolute figure tests, zero-crossing temperature) and redo the count. Run 3's heat figures recomputed with the rigorous mask solver (32% not 35; tightest 1.9%; 28% clear). Two-machine limit stated once. As first written: Build tests: every pass mark a number with an instrument that can resolve it, or the test declared a wall (4 pm references, 10 pm surface changes, 0.1 nm placement against 0.5 nm mask registration); BT-06 and BT-21 restated per machine and per pair with percentiles.
7. DONE (chain 5 run 5): BLUEPRINT.md v1.2-candidate is one current document with a History section last; consistency.py checks the claim section figure by figure and refuses withdrawn figures before History; the chapter opens its 17 nm part with current figures and marks the rest as the record; findings 7 and 8 closed on the drafter's reading. As first written: One set of numbers: repair the contradictions of finding 7 (heater figures, BT-18, BT-12, flare 5.2%, E16 citations, the phantom coverage row, 0.37/0.17), mark or remove the chapter's superseded paragraphs where they stand, reword unverified results (finding 8), rename the ledger's P1-P3 clash. Wire `cross17.py` and `direct17.py` results into `consistency.py`.
8. v1.2-candidate DONE (run 5); the SEVENTH hostile-referee pass is run 6, after which the chain STOPS and reports to the author.
WALLS likely to remain whatever the chain does: whether mirrors exist to a banded figure specification that makes two machines match; metrology for the tightened allowances.

## QUEUE 7 (after the SEVENTH referee pass, 2026-12-09; NOT started - waits for the author)

CHAIN 5 ENDED with run 6. v1.2-candidate FAILED: P1-P5 NOT MET, P6 MET; 13 findings, 4 major, all four confirmed
by rerun (E31). The referee reproduced the figures; it rejected their reading. BLUEPRINT.md is v1.2 AS REFEREED.

For the AUTHOR to rule before any next chain:
- Must P2's 20% hold for the layer pair a real device uses (fine over coarse) and with shared causes grouped? The
  referee says yes; the author's ruling of 12:58 PT narrowed two machines to one and said nothing on this.
- May a first-attempt blueprint say plainly "no light margin" (130.4 against 130), or must it find one?
- Is another chain wanted at all, or is "a candidate with these stated failures" the place to stop the 17 nm rung?

WHAT A NEXT CHAIN WOULD DO, in order (each a calculation or a reading; none started):
1. Light and heat as ONE design point (finding 1). Either figure mirrors, size heaters and simulate tables for the
   300 W / 0.30 m/s state and recompute every heat, stage and overlay row there, or drop the reserve as margin and
   look for margin elsewhere (30 m/s2 tables re-simulated; a shorter exchange; a lower dose).
2. A time budget for the per-wafer scale measurement inside the exchange (finding 2): positions, photons for
   0.05 nm, table moves; then BT-20 with it. If it does not fit, choose between the cross-scan 29% and 130 wph.
3. Overlay for the real case (finding 3): fine over coarse by the DIRECT method (not the 36-shape model), with
   groups, plus the missing rows (vibration with a number, mask clamping distortion, table hand-over). Expect it
   NOT to close; then say what would (tighter rows, per-layer corrections, a different target).
4. Heaters (finding 5, and P1): a design choice with numbers - at least two independently driven spots per mirror,
   how the mask's pole split is known to 2%, what happens along the strip for non-uniform masks - and rerun
   mask17.py with that heater, not a pointwise one. Then the zero-expansion temperature's STATIC budget row
   (finding 6) and the pole imbalance against absorber thickness and mask angle (finding 12; fix 3.86 vs 4.0 deg).
5. Design choices with numbers for vibration isolation and the illuminator (P1): at least an isolation transfer
   function against the assumed floor, and a ray-traced facet illuminator for the 66%.
6. READ metrology sources for the seven walls (overlay and placement tools, picometre interferometry, absolute
   figure tests, zero-crossing temperature, in-machine wavefront sensing, alignment-mark accuracy) and redo G12;
   reclass BT-10, BT-11, BT-18; repair the marks that cannot fail (BT-03, 06, 09, 15, 17, 19, 21, 22).
7. consistency.py (finding 4): tolerances tied to margins, results hashed against every imported script, no
   default-pass, BUILD_TESTS.md and the chapter read; a mutation test in the script itself.
8. Text: findings 7 and 8 (G7, G9 cites, 'five budgets', wording as fact), H10's label; the middle ripple band.
9. v1.3-candidate, then an EIGHTH hostile-referee pass.
WALLS unchanged: mirror making and absolute test at ~0.01 nm; a public light budget; real error budgets and spectra.

## QUEUE 8 = CHAIN 6 (started 2026-12-09 16:25 PT on the author's "keep trying, think creatively")

AUTHOR: "what is a 'useful' lithography machine... if it isn't useful, it isn't a blueprint. keep trying, think
creatively, consider what you [haven't] considered." So: another chain; the machine must be USEFUL (real layer
pairs, more than one mask and pole setting, time for its own measurements); rethink, do not just tighten rows.
QUEUE 7's list stands as the referee's agenda; this queue reorders it around four rethinks.

Run 1. DONE (U1-U5, E32; budget/useful17.py): use case = fine metal over contacts/vias; useful targets 1.5 / 2.5 nm PROPOSED beside the strict pair, the author to rule; the real case is 12-15% over strict and AT the fifth (19.8-22.2%) under useful; two machines inside 2.5 nm; 1.19 s per wafer for the scale measurement at 125 wph, 0.08 s at 130. So even on the useful target the fixed unlike-pattern term must come down (run 4) for a clear margin. As first written: THE REQUIREMENT: what "useful" means, from sources and not from the newest machine's spec sheet scaled.
   Read the maker's published specifications by generation (22 / 16 / 13 nm machines: one-machine and matched
   overlay, on-product overlay, focus, throughput) and what a 17-18 nm half-pitch layer stack needs (which layers,
   which layer pairs, which illumination). Write the USE CASE. Propose targets beside the strict ones; recompute
   every overlay case (like, unlike, grouped, both; across the scan; two machines) and the speed claim with time
   for the scale measurement against BOTH. The re-basing is the AUTHOR's to rule on; say so on the page.
Run 2. DONE (H12, H13, H14; heat/flood17.py). The flood is REJECTED (196 W, more sensitive). Position: three
   driven zones per mirror, heat removed ~15 mm under the surface, each mask's light measured zone by zone
   (1.5%), zones steady to 0.5%, fine-line offset measured per wafer, a static zero-expansion row of 0.035 nm
   (to enter the table in run 7). New open catches: zones must be steady to milliwatts; 2% pole balance is not
   enough through mirror heat. Left for later runs: BT-03 for three zones (run 7); transient for zones; an
   uncooled mirror; a heater and a near-surface cooling design (run 6 at best: choices with numbers).
   Original brief: HEATERS RETHOUGHT: every mirror held at ONE constant heat state (the brightest state any mask, pole
   setting or source level can produce, or a uniform flood), by heaters with independently driven zones. Model it
   with heat/mask17.py's functions: sensitivity, steadiness, the zero-expansion temperature's static row, pole
   imbalance against mask stack. Read what is public on mirror heating in real machines.
Run 3. DONE (E33, G13; budget/point17.py). Tables hold at 0.30 m/s with nothing left in their rows; 30 m/s2
   WITHDRAWN; wafer cooling to 2.1%; pulse noise 1.44%; measurement time 0.12-0.71 s per wafer. With it the
   design level makes 127.1-129.8 wph (SHORT of 130); the reserve 138.7-141.9 (7-9% wafers, 15-20% watts, the
   whole reserve spent). For the AUTHOR: ask the source for 360 W? Left: mask heating at the reserve; the image
   with 0.21 nm blur; rewrite of the claim and the light table (run 7).
   Original brief: LIGHT, HEAT AND TABLES AS ONE DESIGN POINT at the reserve state (tables at 0.30 m/s re-simulated, wafer
   heating at the higher power), so the reserve is a real margin; the measurement time inside the exchange.
Run 4. DONE (E34, E35; imaging/pair17.py, budget/usecase17.py). Coarse-feature term was 3.5x understated
   (1.79-2.07 nm); contacts at 54 nm pitch 0.37-0.47; three rows added (0.08/0.10/0.10); strict: nothing closes
   (identical layers 3% over); real pair 1.14-1.18 (21-24% under the proposed 1.5); masks written for the
   machine -> 1.08 if position metrology reaches 0.05-0.10 nm (a wall). Left for run 7: the rows into the
   table, build tests for them, cross-scan and heat rows under H13. Original brief: PLACEMENT: masks written for the machine (the fixed pattern-dependent shift predicted from the measured
   wavefront and taken out in mask data); the unlike-pattern figure by the direct method; rows for vibration,
   mask clamping and table hand-over; the overlay budget for the use-case layer pair with groups.
Run 5. DONE (G14, G15; deps17.py, lock_deps.py). No wall comes down (gaps 2.5x to ~30x); 30 tests, 22 at
   10 walls; BT-21's half-dose mark repaired; consistency.py fails on stale inputs (deps.lock.json). Left for
   run 7: BT-03 fourth-mirror mark, BT-06 power, flare square, particle bound; BT-21's first mark against the
   new totals. Original brief: METROLOGY READ: sources for the seven walls; reclass the tests; repair marks that cannot fail;
   consistency.py made able to fail (tolerances tied to margins, every imported script hashed, a mutation test).
Run 6. DONE (G16, H15; budget/missing17.py). Requirements with numbers for isolation (corner <= 1.5 Hz, carriers
   >= 500 Hz), illuminator (five factors, 0.715; no sources), heaters (21.6 W absorbed; stray infrared to 0.24%),
   cooling (channels 5 mm at 10 mm; 3.7 l/min), mask at the reserve (correction 71%). None is a design. Rulings:
   H10's label split; mask angle 3.86 degrees. Left for run 7: the text findings in the rewrite; models at 3.86.
   Original brief: Vibration isolation and illuminator as design choices with numbers; text findings 7 and 8; H10's label.
Run 7. DONE: BLUEPRINT.md is v1.3-candidate (one claim section built from results files and checked by
   consistency.py; proposal table with the drafter's reading; v1.2's record in History). NOT rewritten: the
   acceptance table, design table, budget tables and sheets (v1.2's, under notes); BT-03 / BT-06 / flare / particle
   marks; the models at 3.86 degrees. Original brief: v1.3-candidate, one current document. Run 8. DONE (E36; imaging/edge17.py, budget/eighth17.py): EIGHTH hostile-referee pass - v1.3 FAILED, P1-P5 NOT MET, P6 MET, 20 findings (6 major, all confirmed by rerun). CHAIN 6 ENDED; stopped and reported.

## QUEUE 9 = CHAIN 7 (ENDED 2026-12-10 with the ninth referee pass; ran since 12:45 PT: the author's 'yes, keep chipping away'; written after the eighth referee pass)

CHAIN 6 ENDED with v1.3 failing its eighth pass. No chain is running. What a next chain would do, in the order
the findings set (numbers are the eighth pass's findings):

1. A SECOND POLE SETTING INSIDE THE CLAIM (1, 7, 11). Contacts at 54 nm pitch need their own setting (the
   lines' poles give 1.41 across the pole axis; the same poles on both axes give 2.12). Image, mask shares and
   heat state for it (five zones, or switched zones as H14's patents describe); the pair recomputed with each
   layer under its OWN setting; a row for the lower layer sliding with focus; the cross-scan unlike term.
2. THE OVERLAY GROUPING FIXED BY ARGUMENT BEFORE ANY MARGIN IS COMPUTED (2, 13). Which rows share a cause
   (tables; hand-over with frame temperature; mask clamping with mask height), written down and defended; the
   three picked allowances derived or tested; then the margin, against BOTH target pairs.
3. THE COARSE FEATURE, PROPERLY (3). Reconcile the edge model with the referee's (coma 11 against 27 nm per
   nm: threshold, tone, source); marks as well as edges; then rewrite E34/E35 and the limits. CHECK ANY NEW
   MODEL AGAINST AN INDEPENDENT ANSWER BEFORE IT SUPERSEDES A FIGURE.
4. LIGHT (4, 20): the author's ruling first - 360 W from the source, or a first-attempt blueprint that states
   'no light margin'. Dose for contacts (30-50 mJ/cm2) in the throughput claim.
5. MIRROR HEAT (8, 9, 10): zone-light error added linearly over the six mirrors; steadiness against the
   zero-expansion temperature (a near-cancellation); the transient; where 22-50 W of reflected infrared goes.
6. VIBRATION (12): image motion from the design's own tilt tolerances, floor spectrum below 1 Hz.
7. REGENERATE THE BUILD TESTS, DESIGN TABLE AND SHEETS FROM v1.3's DESIGN POINT (6, 16, 17): 0.30 m/s, 167
   pulses, three zones, 15 mm cooling, the 1.5 Hz corner; remove the contradictions rather than marking them.
8. THE CHECKING SCRIPT (15): read the ledger's labels, the proposal table's scores, the design table, the
   sheets and the build tests' marks.
9. v1.4-candidate and a NINTH hostile-referee pass.

WALLS that a chain cannot bring down by itself (5, and G14/G15): designs for the isolation, illuminator,
heaters and near-surface cooling; the ten metrology walls. The AUTHOR's, before or instead of a chain: which
overlay target pair defines 'useful' (U5); the source at 360 W; whether to go on.

### CHAIN 7 STATUS TABLE (eight self-scheduled runs; each ends by scheduling the next; the last is a referee pass and STOPS)

Run 1. DONE (E37, E38; imaging/contact17.py): the contact layer's own setting (four poles on the diagonals; 2.56
       with every allowance on; no slide with focus). The pair with each layer under its own setting: 1.582-1.740
       nm on one machine, OUTSIDE both targets; E35's 1.141-1.179 withdrawn. Remedy conjectured: the fixed
       difference measured once (0.3 nm) and written into the mask -> 1.120 nm (25%), 1.182 tables grouped (21%).
Run 2. DONE (E39, E40; imaging/profile17.py, budget/grouping17.py): profile rough (17+ points), carries over a
       tenth in pitch, NOT obtainable from marks, one machine no better than two; ONE grouping by cause (FIVE):
       changing part 1.226 nm along - identical layers 18.2% under 1.5, NOT a fifth; corrected pair 1.265 (15.6%).
       For a fifth the changing part must fall 5.6%. NEW FOR RUNS 4-5: (a) is linear addition right inside the
       heat group (three separate corrections)? (b) do the tables' errors repeat between layers (stage runs with
       the mass error fixed)? Original text of this item:
       THE FIXED DIFFERENCE BETWEEN SETTINGS, PROPERLY (items 1-2 of the list above): more field points along the
       arc than nine (how rough is the profile? what a mask writer or a per-pair correction must follow); how it
       is measured (printed wafers averaged; what does not average); two machines; the cross-scan pair; THEN the
       overlay grouping fixed by argument and the three picked allowances derived or tested (findings 2, 13).
Run 3. DONE (E41, E42; imaging/marks17.py, stage/repeat17.py): printed edges 9-11 nm/nm robustly, centre of
       gravity = slope model, referee's coma not reproduced; cut marks do not follow the device; offset and
       rotation from marks -> calibration must be ABSOLUTE; tables repeat: with the mass error held to 0.01%
       between layers the changing part is 1.124 nm (25% under 1.5; pair 22%), reversed 1.330. FOR RUN 6: a
       build test for the mass condition and for the absolute calibration. Original text:
       THE COARSE FEATURE AND THE MARKS (finding 3): reconcile the edge model with the referee's coma (11 vs 27
       nm/nm: threshold, tone, source); alignment and overlay marks under each setting; rewrite E34/E35's limits.
Run 4. DONE (H16, H17; heat/two17.py, grouping17.py run-4 block): seven zones needed (3.0 mW, 0.7-1.1% light,
       43-101 ppm stray) - about six times harder, no design; unheated contact light breaks the row; finding 8
       adopted; heat rows share 0.071 nm -> group 0.308 (changing part 0.965 with the mass condition, inside
       strict by 7.7%) - a POSITION, not the booked budget. FOR RUN 6: tests for seven zones and for the heat
       split. Original text:
       MIRROR HEAT FOR TWO SETTINGS (findings 8, 9, 10 and E38's open item): zones needed for the two poles
       AND the four diagonal poles; zone-light error added linearly; steadiness against the zero-expansion
       temperature; the transient on switching settings; where the reflected infrared goes.
Run 5. DONE (E43, G17; budget/layer17.py, grouping17.py run-5 block): per layer 126.5-129.6 / 138.0-141.7 wph at
       20 mJ/cm2, contacts 112.5-114.9 (30) and 82.1-83.4 (50) at the reserve; no light margin; isolation
       restated (carriers ~930-1,340 Hz at a 1.5 Hz corner; G16's gives 0.27 nm); measurement 0.16-0.84 s
       (wait 30 ms, read 40 ms; finding 19 resolved); CATCH: table rows of 0.19 are the median of forty
       exposures (nine in ten 0.22 / 0.20 / 0.23) - mass condition needed along AND across (1.123 / 1.109 nm).
       FOR RUN 6: rebook the table rows at nine in ten; tests for the mass condition, the isolation as
       restated and the measurement's wait and read; throughput stated per layer. Original text:
       LIGHT, TIME, VIBRATION (findings 4, 12, 19, 20): the contact layer's dose (30-50 mJ/cm2) and wafers per
       hour; the statement on light margin with the author's question (360 W) carried; image motion from the
       design's own tilt tolerances and the floor below 1 Hz; the per-wafer measurement's table error.
Run 6. DONE (G18; budget/present17.py, build_tests.py, consistency.py): present design point in ONE generated
       table (17 rows, present beside booked); 32 tests, 24 at a wall; 11 regenerated, BT-31 and BT-32 new; marks
       and sheet figures written from results; checker reads labels, the referee's scores, the table, sheets,
       marks (8 tamper self-tests). NOT done: overlay17.py ROWS not rebooked; three older tests; prose sections.
       FOR RUN 7: decide booked vs present once (rebook overlay17 or generate the budget tables from present17).
       Original text:
       REGENERATE build tests, design table and sheets from the present design point (findings 6, 16, 17);
       consistency.py reads the ledger's labels, the proposal table, the design table, sheets, marks (15).
Run 7. DONE (G19): BLUEPRINT.md is v1.4-candidate - one current part (claim checked against results; overlay
       budget by cause, generated; design table; present design point) and History (v1.3's status and claim,
       the eighth findings, chain 7's run records, superseded sections, withdrawn figures). overlay17.py's rows
       NOT rebooked (shown as held, table rows marked as the median exposure); acceptance table NOT re-scored.
       Original text: v1.4-candidate: one current claim, everything else History.
Run 8. DONE (E44; budget/ninth17.py): NINTH hostile-referee pass - v1.4 FAILED, P1-P5 NOT MET, P6 MET, 18 findings
       (7 major; every one that could be rerun confirmed). Five labels lowered (H16, E43, E37, E39, E41).
       CHAIN 7 ENDED; reported to the author; nothing scheduled.
       Original text: NINTH hostile-referee pass and verdict; STOP and report.

## QUEUE 10 = CHAIN 8 (ENDED 2026-12-11 with the tenth referee pass; ran since 2026-12-10 18:43 PT: the author's 'do research and make an informed decision ... then make the claim and move forward')

RULINGS IT WORKS UNDER (CLAUDE.md has the full text; research note in expedition/research_notes/):
the overlay requirement is 1.4 nm (one machine, same wafer table) and 2.0 nm (other table or other machine),
the NXE:3400B's figures, decided by the drafter under the author's delegation; 1.046 / 1.18 nm stay as a
comparison only; the source requirement is 360 W; 130 wafers/hour at 20 mJ/cm2 (the author's, 2026-12-09).

| Run | Work | State |
|---|---|---|
| 1 | THE RULINGS IN THE REPO. Ledger: REPORTED rows for the new sources (3400B / 3400C pages, 2018 workshop slide, 7 nm need 3.5 / 2.5 nm, source 250 -> >500 -> 600 W), a row for the overlay requirement (the ruling, who made it, what it replaces), a row for the 360 W source. Cite cards in chapter 2. overlay17.py: requirement constants 1.4 / 2.0 beside the comparison pair; every script and check that prints a margin shows both. Light: budget.py / layer17.py with 360 W (margin and reserve a fifth each; wph per layer unchanged at 1.56 W). BLUEPRINT.md's requirement section rewritten; every case of the ninth pass re-scored against 1.4 / 2.0 in ONE table (most will NOT keep a fifth - say so). Chapter + README + audit entry. | DONE (U6-U9, G20, G21, E45; budget/require17.py). One machine: 0 of 12 cases keep a fifth under 1.4 nm, 2 outside; other table or machine: 4 of 6 under 2.0 nm. Catch: 360 W is a fifth in reserve, 13.6-19.3% of margin. overlay17.py NOT yet changed (constants live in require17.py). |
| 2 | TWO TABLES, TWO DIRECTIONS, ONE STATISTIC (ninth findings 1, 2). The rule: both layers of a critical pair on the same table (cost in wafers/hour of routing lots that way: compute it), and the scan direction of every field repeated between layers. Simulate same-table and other-table pairs at the mean plus 3 sigma over >= 120 seeds, field length only; force-calibration drift as a row with a number and a test that runs over days. Rebook overlay17.py's table rows at 3 sigma and repair the scripts that assert on them. Same table vs 1.4; other table vs 2.0. Also: move the requirement constants into overlay17.py and remove the dead 1.5 / 2.5; decide whether the light margin is closed by a 1.65 W ceiling and ~380 W or stated as 13.6-19.3%. | DONE (E46, G22; budget/tables17.py). The mass condition is REPLACED by a per-lot calibration of each table's gain (model: ~1 ppm); rule written and costed (ceiling 131.7-140.6 wph); tables at 3 sigma 0.203 / 0.201 nm between two layers, 0.258 with 100 ppm drift; changing errors 1.132 nm along (+19.1%: NOT a fifth), 1.112 across (+20.6%). overlay17.py FROZEN as v1.4's record (not rebooked: the v1.5 budget is generated from tables17 / require17). Light margin stated, not closed. |
| 3 | THE PAIR OF LAYERS (finding 3). Count the calibration as an offset. READ for what is published on measuring device patterns (SEM overlay, in-die targets) and on mask registration and write accuracy; size the correction on sourced figures. Then THINK about the design, not the bookkeeping: can both layers use ONE illumination setting (contacts under the lines' two poles failed at 1.41 - what about a setting that serves both, or contacts on a pitch that images under two poles, or the lower layer chosen so the pair is lines over lines)? Which layer pairs of a real 7 nm-generation chip did EUV print, and under what settings? Test any new model against an independent answer before it replaces a figure. | DONE (U10-U12, E47, G23; budget/product17.py). Read: device SEM overlay and mask placement are reported practice. One common setting exists (four poles, radius 0.06) but passes ~45% of the light: rejected. RULING U10: unlike layers scored against the machine's 2.5 of 3.5 nm on product - pair 1.66-1.81 nm along, 1.79-1.92 across uncorrected, a fifth kept; as a machine figure the pair stays OUTSIDE 1.4 nm. |
| 4 | THE REST OF THE BUDGET (findings 7, 8, 10-14): tolerance-type groups at twice their size or a stated reason; cross-scan heat rows for seven zones at 15 mm; heater channels with common causes; marks with a stated false-fail rate; the five missing rows; isolation over Q and six carriers. Labels (finding 6): re-read every OPEN-CAVEATED row of chapter 2. | DONE (E48, H18, G24; budget/budget15.py = the budget of record for v1.5). Every row typed by how it behaves between two layers; total by Monte Carlo. As the design stood 1.123 nm (+19.8%: not a fifth). DESIGN CHANGE G24: image re-zeroed at every wafer -> 0.870 nm along (+37.9%), 0.740 across; +21.6% with slow states at limits; +10.2% with two judgements refused at once. Ten labels lowered. NOT done: finding 12 (marks with a false-fail rate: BT-10, BT-11), other line widths in one layer, scale transient at 15 mm. |
| 5 | ONE DOCUMENT: BLUEPRINT.md v1.5-candidate rewritten from results against the new requirement (findings 9, 15, 16, 17); the nine stale build tests and the sheets regenerated; the seven missing designs stated as open work packages; consistency.py against the referee's 48 misses. Claim from tables17 / budget15 (its record, its readings and its seven judgements stated beside the figure) / require17 / product17; overlay table of record = budget15's generated blocks; G24 and the run-4 rules written into the sheets; finding 12's marks. | DONE IN PART (G25; budget/claim15.py). v1.5-candidate is one current document: claim, design point, budgets and seven work packages generated from results; proposal column added (P1, P2 not met; P3, P4 not claimed; P5 not run); v1.4 moved to History; chk_v15 with eight tamper self-tests. NOT DONE: sheets and build tests regenerated (nine stale tests, old wording, finding 12's marks), acceptance table re-scored, checker re-measured. |
| 6 | TENTH hostile-referee pass and verdict; STOP and report. | DONE 2026-12-11: v1.5 FAILED (P1-P5 NOT MET, P6 MET; 16 findings, 6 major; E49). Published; nothing reworked; no further run scheduled. |

Each run: gates, commit, push, preview, then schedule the next. Standing rules: a figure that is right under a
condition is quoted WITH the condition written into the design (a rule, a row, a test); a new model is tested
against an independent answer before it supersedes anything; say 'I have a proposed blueprint for the 17 nm
machine' only if P1-P6 are all MET on the tenth pass.

### The list this queue was written from (2026-12-10, after the ninth referee pass)

CHAIN 7 ENDED with v1.4 failing its ninth pass. No chain is running. What a next chain would do, in the order
the findings set (numbers are the ninth pass's findings):

1. TWO TABLES, TWO DIRECTIONS (finding 1). Decide the rule and budget it: either every wafer returns to the
   same table and every field is scanned the same way in both layers (a scheduling rule with a throughput
   cost to be computed), or the two tables' force calibrations are matched and held (to what, by what
   measurement, how often). Simulate the pair for both; a build test that runs over days, not a software
   change. Until then quote 1.18-1.19 nm (other table / other direction), not 1.12.
2. ONE STATISTIC (finding 2). Every simulated row and group at the mean plus three standard deviations over
   at least 120 seeds and over the field's own length; rebook overlay17.py's table rows (0.262 / 0.221) and
   the scripts that assert on them; regenerate the budget by cause.
3. THE CALIBRATION OF THE PAIR (finding 3). Count it as a bias. Read for what device-pattern metrology and
   mask registration actually achieve (a READING task: SEM overlay, registration tools, mask writers) and
   size the correction on sourced figures; if no source supports 0.3 nm on device patterns, say the pair
   does not close and look for a design change (one illumination setting for both layers; a contact layer
   on a different rule; a corrector in the machine).
4. LIGHT (finding 4). Unchanged: the author's ruling on 360 W or 'no light margin'; the contact layer's dose.
5. DESIGNS (finding 5). Seven requirements without a design; none can be supplied from public sources at the
   depth this dossier works at - state them as the blueprint's open work packages, with their build tests.
6. LABELS (finding 6). Done for five rows; re-read every OPEN-CAVEATED row of chapter 2 against the test
   'does any figure in it hinge on an assumed input?' and split rows where needed.
7. ONE DOCUMENT (findings 9, 15, 16, 17). Rewrite the carried-over tables, sheets and the nine stale build
   tests from results; delete 'could be used as they stand'; one basis for every pair figure.
8. THE REST (findings 7, 8, 10-14, 18): carry 1.4 nm beside 1.5 and 1.046; groups of tolerance type at twice
   their size or a reason why not; cross-scan heat rows for seven zones at 15 mm; heater channels with
   common causes; marks with a stated false-fail rate; the five missing rows; isolation over Q and six
   carriers; consistency.py against the referee's 48 misses.
9. A TENTH referee pass; stop and report.

The drafter's reading, for the author: findings 1-3 are the weight. They say the overlay of this design, for
the layer pair a device uses, is expected at about 1.2-1.4 nm on one machine, not 1.12-1.17 - inside the
proposed 1.5 nm with less than a fifth to spare, outside the strict 1.046 nm by 13-36%. More arithmetic will
not move that; a design change or a sourced metrology figure might.

## CHAIN 8 ENDED (2026-12-11) - verdict of the tenth referee pass: v1.5 FAILS (P1-P5 NOT MET, P6 MET)

16 findings, 6 major; all published in the audit trail and above the claim in BLUEPRINT.md; the drafter's reruns are
ledger E49 (`blueprint/budget/tenth17.py`). The arithmetic was reproduced; the reading was refused. Nothing is
scheduled. The author's rulings are needed BEFORE a next chain builds anything:

1. **U10** (unlike layers against 2.5 nm of 3.5 nm on product): the referee judged it a widened tolerance in
   substance. Keep it, strike it, or score the pair against 2.0 nm (U9's own figure when anything but like layers on
   one table is in play)? The cited article also gives 2.4 / 1.9 nm for the next generation.
2. May a like-on-like overlay figure count toward P2 at all (his 2026-12-09 16:21 'useful' ruling says the narrow
   case does not close)?
3. Light: accept 'no margin of a fifth' and a design level of 125-128 wph for a first attempt, or re-size the ceiling
   (tables, heaters, cooling, source) so that 130 wph keeps a fifth with every per-wafer cost counted?
4. Does a contact layer at 30-50 mJ/cm2 count against his 130? Another chain at all?

## QUEUE 11 = CHAIN 9 (ENDED 2026-12-11 with the eleventh referee pass; ran since 09:28 PT: the author's 'yes, go, keep spinning the cycle, and use your best judgement ... until you're ready to say to me hey, i think i have a blueprint')

What this chain does, drawn from the findings. Not more arithmetic on the same allowances.

RULINGS IT WORKS UNDER (full text in CLAUDE.md, 'AUTHOR, 2026-12-11'): the four questions listed above under 'CHAIN 8
ENDED' were DELEGATED and are DECIDED by the drafter, the author free to overrule: (a) U10 is struck - the real pair
is a machine figure against 2.0 nm, 1.9 nm printed beside it; (b) like-on-like is necessary, not sufficient;
(c) light keeps a fifth in one convention, the ceiling re-sized; (d) 130 wafers/hour is a rating at 20 mJ/cm2;
(e) an allowance is not a result. THE CYCLE DOES NOT STOP AT THE REFEREE PASS: on a failure, publish, write the next
queue, decide what is open by research and judgement, tell the author in three sentences, start the next chain.
Stop only when a fresh referee scores P1-P6 all MET, or at a genuine wall as CLAUDE.md defines it.

| Run | Rows of the table below | Status |
|---|---|---|
| 1 | The rulings in the repo (ledger U13, requirement section, audit); row 1: the pair as a machine places it | DONE 2026-12-11: U13; E50 (no mark of five designs follows the device: tested and rejected); E51 (placed from marks 2.00-2.44 nm, OUTSIDE 2.0; with a one-time calibration on device patterns AND the arc profile written into a mask 1.41-1.54, a fifth under 2.0, along the scan only); G26. LEFT for later runs: the corrected case ACROSS the scan (line ends at 33 places); the four unshown conditions of G26; the minor two-beam catch; mask bending as a cross-scan corrector (untested idea). |
| 2 | Rows 2 and 3: READ the allowances, the image sensor, the maker's test | DONE 2026-12-11: U14-U18, E52, G27. Of 18 allowances 1 sourced (mask height 15 nm, flatness standard), 1 model (alignment, 60 marks), 16 still picked (4 put back). Like layers as read 1.019 / 0.824 nm (a fifth ONLY with the per-wafer reading; 1.375 without). THE PAIR KEEPS A FIFTH IN NO CASE (best 1.50-1.60 nm; changing errors 1.144, may be 1.08-1.14). The maker's test is mark to mark (recorded, nothing loosened). No production budget is published. LEFT: map each mask's height once and correct it (the largest single row); a test, or a sourced figure, for mask clamping and the wafer clamp; the per-wafer sensor. |
| 3 | Row 4: light in one convention, the ceiling re-sized, tables / heaters / cooling re-run there | DONE 2026-12-11: E53, G28, H19. Needed 1.34-1.40 W (1.45-1.53 worst case); SOURCE 370 W, all usable, no separate reserve (supersedes 360 W); ceiling 1.924 W, 0.370 m/s; worst case +20.3 to +24.5%. Tables hold; wavefront keeps its fifth by 0.003 nm; heater requirements tighten (2.4 mW, 0.45%, 54 mK, 23 um), no designs. DOSE KEEPS ~10% at the ceiling (17.9-22.1% at the rated speed): OPEN, not closed by tightening the assumed pulse noise - READ a figure for it. LEFT: contact layer at the new ceiling; heat transient; sheets and tests (run 6). |
| 4 | Row 5: the tables and the missing rows | DONE 2026-12-11: U19-U22, E54, G29. Nothing anchors the tables' noise (row renamed, shown doubled). A first force-ripple model (planar-motor figures straight on the table: 3.3 / 31 nm) was checked and is right for a directly driven table: REJECTED; the fine stage gets an ALLOWANCE of 100 ppm (row 0.275 -> 0.397 nm; no design). Rows added: yaw 0.0067, tilt 0.035 (Abbe arm 0.5 mm), frame scale 0.0024 nm. Mask height mapped and written out: 15 -> 8.1 nm. Pair across the scan computed. RESULT: alike 0.917 / 0.782 nm; the pair 1.449-1.579 nm along and 1.284-1.418 across (case D): EXPECTED to keep a fifth under 2.0 nm in both directions, as an allocation on stated conditions (masks written for the machine, 100 ppm, per-wafer reading, 17 picked rows); lost if the tables' row is doubled. |
| 5 | Designs, or sourced figures, for the things the claim rests on | DONE 2026-12-11: U23-U31, E55, G30. Twelve packages: 2 first designs by hand (cooling channels; fine-stage actuators), 6 sourced (isolation corner 0.5 Hz -> carriers 947 Hz; illuminator's 66% by inference; device instrument; mask writer 0.99 nm; contamination; pole-setting mechanism), 2 reported practice with no figure (heaters; each mask's light: OPEN, no design), dose an open range (averaging raw pulses WITHDRAWN; source loop 0.35%), 1 WALL with a gap (per-wafer reading: 0.43 nm published, 0.167 nm needed for the pair). Contamination's 1% a mirror costs light: SOURCE NOW 415 W. |
| 6 | Row 6: sheets and build tests generated from results; the checker re-measured | DONE 2026-12-11: E56. Nine sheets and twenty tests' marks from results; four new tests (36, of which 24 at a wall); tables' marks with a one-in-twenty false-fail rate; the checker compares sheets, tests and walls whole and the requirement row by row. Measured (tamper17.py): requirement as refereed 12 of 14, as it stands 10 of 10, sheets 20 of 20, marks 72 of 72; the referee's own scripts 38 of 48 (were 30 of 60). |
| 7 | Row 7 and v1.6-candidate as one current document | DONE 2026-12-11: G31, E57. `budget/claim16.py` writes eleven blocks of the current document from results (status, requirement, claim, judgements, the tenth referee's list answered, acceptance scores re-scored, design point, budgets, the 34 overlay rows, twelve packages); v1.5's sections are in History. The claim: alike 0.917 / 0.782 nm and the pair 1.449-1.579 / 1.284-1.418 nm as an ALLOCATION on seven conditions, one of them a wall; light a fifth to the end of life IF 415 W; dose OPEN; 10 of 12 packages without a design. Drafter's reading: no proposal condition met. Checker: 302 of 302 single changes caught on 12 kinds of line. Row 7 of the queue below (the wavefront's hair) was NOT worked: stated in v1.6 as 0.0032 nm inside the fifth. |
| 8 | ELEVENTH hostile-referee pass; publish; then decide and CONTINUE (chain 10) unless MET or a wall | DONE 2026-12-11: v1.6 FAILED (P1-P5 NOT MET, P6 MET; 20 findings, 7 major). The arithmetic was reproduced; four figures failed against the repository's own records (the per-wafer reading 8.1x too coarse; the illuminator's 66% spent twice, so no light margin; the pair's fifth 0.021 nm deep; table marks from 30 seeds). E58 holds the drafter's reruns. Seven labels lowered. Not a wall by the definition; P1 and P4 as written cannot be met from public sources. CHAIN 10 follows. |

| # | Work | From finding |
|---|---|---|
| 1 | THE PAIR AS A MACHINE PLACES IT. One budget for fine lines over contacts with each layer placed from overlay MARKS: either marks designed to move as the device does under each pole setting (segmented marks; test with the image model against marks17.py), or an instrument for device patterns as a stated requirement of the claim and of P1. Score against whatever the author rules (and print 2.0 and 1.9 nm beside it). Add U8's second line everywhere the first is quoted. | 1, 2 |
| 2 | READ, DO NOT PICK: the four allowances that carry 64% of the like-on-like variance (mask height / seating, mask clamping, wafer alignment, wafer clamp) and the image sensor on the wafer table. Search the open literature for measured repeatabilities (alignment-sensor reproducibility, reticle clamp and height repeatability, wafer-table clamping, through-the-lens image sensors) and replace each allowance by a sourced figure or a model; give every allowance ONE ledger row that owns it. Restore the four values tightened in chain 4 run 4 unless a source supports the tighter one. | 3, 8, 13 |
| 3 | THE MAKER'S TEST. Read a definition of 'dedicated chuck overlay' (how many wafers, lots, days; which mask, dose and marks) or say plainly none was found; word U9's scope accordingly; compute the budget the way the test is run (per lot, mean plus three sigma over fields and wafers). | 13 |
| 4 | LIGHT AS ONE CONVENTION. Every margin as (allowed - needed) / allowed; the light row with every per-wafer cost (readings, calibration, plate reading, idle slots for broken lots); if the author wants the fifth, a ceiling sized for it with tables, heaters and cooling re-run at that ceiling. | 4, 16 |
| 5 | THE TABLES. Anchor the stage model's noise to a published figure; add position-dependent motor force and one rotational axis (yaw); relabel the budget row 'assumed noise through a simulated loop' until then. Rows for yaw, tilt, the mask table across the scan and the frame's scale across the wafer. | 9, 14 |
| 6 | THE DOCUMENT. Sheets and build tests GENERATED from the same results as the claim (as the claim, design table and budgets are), with pass marks a conforming machine passes at a stated false-fail rate; the work-package table extended to everything the claim rests on (at least nine); 'is expected to, under ...' in every cell; consistency.py to compare the requirement table with require17 / product17 constants and the sheets and marks whole. Then re-measure the checker with the referee's two scripts (on file since this run: `blueprint/referee/tenth_tamper.py` and `tenth_tamper_bt.py`; they run only on a copy). | 5, 6, 7, 11, 15 |
| 7 | THE WAVEFRONT'S HAIR. A sourced substrate figure with its area, and the band between figure and flare modelled. | 12 |
| 8 | v1.6-candidate as one current document, then an ELEVENTH hostile-referee pass; STOP and report. | - |

Standing rules, added to those above: a ruling on the requirement is put to the author WITH the facts against it
before anything is built on it; every figure says how the machine would do the thing it assumes (marks, not device
patterns; one plate, not the wafer); an allowance is not a result.

## CHAIN 9 ENDED (2026-12-11) - verdict of the eleventh referee pass: v1.6 FAILS (P1-P5 NOT MET, P6 MET)

Full findings: `blueprint/BLUEPRINT.md`, section 'What the eleventh referee pass found'; the referee's report, figures and tamper
list in `blueprint/referee/eleventh_*`; the drafter's reruns in `blueprint/budget/eleventh17.py` (ledger E58). The arithmetic of
v1.6 was reproduced. What failed:

1. The reading through the optics at every wafer: 8.1 times finer than the one published figure (one reading 1.36 nm against 0.167 nm needed). At the published figure both overlay results are outside their requirements.
2. Light: the illuminator's 66% was justified twice. On the dossier's own factors the wafer gets 1.352-1.396 W at end of life with 415 W against 1.452-1.534 W needed in the worst listed case. No fifth; the rating is not shown.
3. The pair of layers: fifth 0.021 nm deep; lost with conditions (2) and (5) at their limits together (1.494-1.622 nm).
4. U13 (2.0 nm for unlike layers): a change of test after a failure; cannot count toward P2 until the AUTHOR rules.
5. Table marks: 0.111 nm was 30 seeds; 0.127 / 0.135 nm on 60 / 120.
6. P1: 12 of 12 packages without a design. 7. P4: at least 26 of 36 tests cannot be run.

IS IT A WALL? Not by the definition on file: findings 1, 2, 3, 5 can be answered by work in reach, and 4 by the author. But the
tenth and the eleventh pass both say that P1 and P4 AS WRITTEN cannot be met from public sources. The drafter does NOT amend
them. The author has been told plainly; re-scoping P1 / P4 (or naming the deliverable an allocation specification with open work
packages) is his.

DECISIONS OF THE DRAFTER under the author's delegation of 2026-12-11 (he may overrule any):
D1 the reading is carried at 1.36 nm a reading; the next design needs nothing finer than ~0.4 nm, or counts the averaging against throughput.
D2 light is stated as NOT keeping a fifth; 415 W stands and is not raised again before the illuminator is traced or the poles enlarged.
D3 the pair's fifth is NOT shown; one joint budget with every condition at its limit and the fixed term per machine.
D4 the pair is scored TWO WAYS until the author rules: machine's part against 1.4 nm with a fifth, whole pair against 2.0 nm with 1.9 beside; nothing about it counts toward P2 meanwhile.
D5 'fails one time in twenty' and 'the model expects 0.111 nm' are withdrawn; 200+ seeds, marks by resampling.
D6 12 of 12 packages without a design; 'first design' withdrawn. D7 at least 26 of 36 tests cannot be run.
D8 D8, B2, B6, D4, E3, J2, G2 lowered to OPEN-UNVERIFIED; U26's note corrected.
D9 chain 10 runs; P1 / P4 are not amended; STOP RULE below.

## QUEUE 12 = CHAIN 10 (ENDED 2026-12-12 at its twelfth referee pass; THE CYCLE STOPPED THERE - see 'STOPPED AT THE WALL' below)

STOP RULE: if the TWELFTH referee pass leaves NOT MET only conditions that rest on data nobody publishes (P1's designs, P4's
instruments, a real machine's error budget), that is the GENUINE WALL of the author's definition: stop, report plainly, do not
start chain 11. Say "I think I have a blueprint" only if that referee scores P1-P6 all MET.

STANDING RULES added: before a figure is used, read the ledger row it comes from to its end; list what each allowance already
pays for before giving it a second justification; a new model is tested against an independent answer before it supersedes
anything; more seeds before a mark; every condition of a claim at its limit TOGETHER with the others.

| # | Work | From finding | Status |
|---|---|---|---|
| 1 | THE ILLUMINATOR AND THE POLES. Either trace the illuminator's losses from a stated layout, or enlarge the poles to the 20% fill the maker's slides give as free of loss and RECOMPUTE THE IMAGE (steepness, focus range, the heaters' zones, the fixed term between settings) with the existing models. Then the light budget ONCE: ceiling, source, margin in one convention, at end of life, reflectivity loss read as stated in its source. No raise of the source without that. | 2, 13 | DONE 2026-12-11: U32, E59, E60, H20, G32. Poles enlarged to a fifth of the pupil (leaf-shaped for the lines, round of radius 0.2236 for the contacts); image expected to hold (focus range 150 nm against 140). Light counted once: worst listed case +20.3% to +24.5% at the allocation, +15.7% to +20.2% at the low end of the inferred share: an allocation, NOT closed; 415 W not raised. NOT re-derived for the new poles: the lines' heater zones; the fixed term between settings. |
| 2 | AN OVERLAY BUDGET WITHOUT A FINE PER-WAFER READING. Carry the reading at 1.36 nm (or 0.43 nm as a ten-wafer running average, with what a running average cannot follow charged as a row). Options to test, each against the 34 rows: re-zero once a lot with a thermal design that makes the frame rows smaller (what would they have to be?); a running average over the lot; a reading on the idle table. Scale row and plate mark at their sourced figures. Frame scale at 15 mK, alignment at the wafer's edge, plates' mismatch as derived. | 1, 11 | DONE 2026-12-11: U33, E61, G33. The image is re-zeroed from a running average of the last 10 wafers' readings (the published sensor as published); three stale inputs corrected. Layers alike 1.294 / 1.334 nm: inside 1.4 nm (+7.6% / +4.7%), NOT a fifth; outside if the slow states sit at their limits or the frame swings faster than once in about four lots. One reading a wafer (2.194) and a once-a-lot zero (1.378; 1.525 with a real zero) rejected. A fifth needs a reading good to 0.61 nm (gap 2.2x, was 8.1x) or frame bounds x 0.35. Pair (old poles' fixed terms): machine's part at or just outside 1.4 nm; whole pair +5.6% to +13.0% under 2.0 nm. OVERLAY NOT CLOSED: a wall with a measured gap. NOT TRIED: a trend fitted to the readings; drift predicted from the frame's temperature sensors. |
| 3 | THE TABLES ON 200+ SEEDS; marks set by RESAMPLING forty exposures from the model's own runs, with a stated false-fail rate that is then CHECKED by simulation; the same for the two-layer marks. | 5 | DONE 2026-12-11: E62, G34. A fast path through flex.run (stage/fast17.py, fastk.c; same to 4e-07 nm at every sample). On 1000 seeds: wafer one exposure 0.128 nm [0.125, 0.132] (0.111 carried), after the step 0.130 (0.094: the position-dependent force had not been on the step), row along 0.397 (stands), across 0.255 (was 0.201). Marks carried fail a conforming machine in 88% (wafer) of fresh tests; marks BY RESAMPLING fail their own check for 2 of 6 statistics (12.6%, 11.9%); ADOPTED: four lots of ten, marks set on 500 fresh tests and checked on 500 others (4.4-5.6%; a quarter worse fails 63-100%). G33's like-on-like figure now 1.295 / 1.343 nm (+7.5% / +4.1%). Still an assumed noise (U19). Marks NOT yet in BUILD_TESTS.md (run 6). |
| 4 | ONE JOINT BUDGET FOR THE PAIR OF LAYERS, WITH THE FIXED TERM RECOMPUTED FOR THE NEW POLES (leaf for the lines, radius 0.224 for the contacts: profile17 / across17 run through a script that changes the source points only): every condition at its stated limit together; slow states cycling; the fixed term as a per-machine statistic (90th percentile of machines, a bias); scored the two ways of D4. State plainly what it gives; no fifth is claimed unless both scorings keep it. | 3, 4, 9, 10 | DONE 2026-12-11: E63, E64, G35. Fixed difference recomputed for the new poles (0.81-0.85 of the old along the scan, 0.65-0.78 across) and kept machine by machine (100 machines per spectrum; one in ten ~1.5x the population figure). Budget drawn for the 90th-percentile machine, its profile added place by place. Profile at 17 places: machine's part 1.396-1.399 / 1.413-1.415 nm (along / across) vs 1.4; whole pair 1.742-1.844 / 1.760-1.861 vs 2.0 (+7.8% to +12.9%); joint case 1.523-1.525 / 1.982-1.984. Order 8 not enough (1.444-1.483); marks alone or calibrated only: outside. NO FIFTH under either scoring. With no fixed difference 1.393 / 1.739-1.839: the changing errors limit the pair (need x0.82). |
| 5 | THE HEATER ZONES FOR LEAF-SHAPED POLES (a unit heat map and a reading of the lines' placement for a leaf, checked against the round-spot model on a round spot). THE TWO HAND DESIGNS AS HONEST FIRST NUMBERS (film drop, flow split, print-through; parasitic stiffness, cable forces) and the package table restated as 12 of 12 with what each would need; dose; the knock-ons not recomputed (mirror-heat transient, heat upstream at end of life, mask, plates' gas load). | 6, 13, 16 | DONE 2026-12-11: H21, E65, G36, U34. Leaf zones through the models on file (round spots reproduced first; a Green's-function check within 1.23%): 38.1 W, zones steady to 4.0 mW (round: 2.4), zone light 0.54% (0.45%), pattern 47 um (23), wavefront 0.2367 nm. In time: 0 of 42 zones tightened. End of mirror life (+8.4% on the first mirror): size the heaters for 40.7 W, 3.7 mW, 0.47%, 52 mK, 40 um. Hand numbers: film drop 160-489 mK vs a 57 mK trim (steady; a thermometer in the glass); header sets the flow split; Re 1611; 840 N/m left for cables; linear force law 400 ppm. Plates' gas 0.02-0.18 Pa m3/s (hand number). Mask scaled 0.26-0.91 nm. Dose read again: nothing at >= 250 W, OPEN at 0.35% over 2.7 ms. 12 of 12 packages without a design. NOT DONE: illuminator mirrors' heat (no model); cable force simulated; tests and sheets (run 6). |
| 6 | THE DOCUMENTS: the 19 contradictions; the eleven tests with old text regenerated; classing 26+ of 36; wording above label; G12 -> G15; U10's coverage line; `once_a_lot`; the checker reading the chapter page's key figures and the ledger rows' numbers. | 7, 8, 15, 17, 18, 19 | DONE 2026-12-12: E66, G37. Tests and sheets regenerated from results for the present design point (25 tests, nine sheets; build_tests.py keeps v1.6's classing beside the present one). Marks: tables 0.149 / 0.143 / 0.084 / 0.056 / 0.385 / 0.255 nm (four lots of ten); like layers at the requirement 1.4 nm with 1.295 / 1.343 expected; the pair 1.396-1.399 / 1.742-1.844 nm under both scorings; heaters for end of life (40.7 W, 3.7 mW). The nineteen: 15 gone from tests and sheets, 2 wholly in v1.6's text, 2 ledger wordings noted. Classing: at least 26 of 36 at 11 walls (a floor). Wording: 5 of 7 fixed. Walls cite G37; nothing scored against U10. Once a lot corrected 1.286 / 1.158 nm. DRAFTING CATCH on run 5: plates are 2.5 mm, gas 0.06-0.50 Pa m3/s. Checker: pubcheck17.py reads 6 chapter paragraphs and 14 ledger rows (88 key figures; notices 34 of 89 and 42 of 731 single changes); tamper17 no longer needs a hand-written placeholder. NOT DONE: BT-06's figures (old poles), two machines, BT-07, BT-08's marks, BT-14 to 16, 19, 22 to 25; v1.6's own text (run 7). |
| 7 | v1.7 AS ONE CURRENT DOCUMENT, named for what it is (a requirement and an allocation with open work packages), generated from results; drafter's column of the proposal table. | - | DONE 2026-12-12: G38, E67. `budget/claim17.py` writes twelve blocks of the current document from results (status, requirement, claim, judgements, the eleventh referee's list answered, acceptance scores, design point, nine budget lines, the 34 overlay rows of the present position, twelve packages, what nobody publishes); v1.6 and the six sections added after its review are in History, headings one level lower. Title: 'a requirement, an allocation and twelve open work packages ... v1.7 (not a blueprint)'. The drafter's column stands first and claims no condition met. Alike 1.295 / 1.343 nm of 1.4 (no fifth); the pair 1.396-1.399 / 1.742-1.844 nm (no fifth under either scoring; U13 with the author); light a fifth only at the allotted 66%; dose open; 12 of 12 without a design; at least 26 of 36 tests at a wall. NOT DONE: focus and line width not worked again; two machines and the other table not recomputed. |
| 8 | TWELFTH hostile-referee pass; publish every finding; apply the STOP RULE. | - | DONE 2026-12-12: v1.7 FAILED (P1-P5 NOT MET, P6 MET; 17 findings, 6 major). The arithmetic was rebuilt and agrees. New: the running average has no beginning (a whole lot started afresh: 1.437 / 1.701 nm, outside 1.4); the light chain holds an unlisted 0.90; 27 of 36 tests cannot be run. E68 (reruns, 15 of 15 agree), G39 (the stop), U35; B3 lowered. THE REFEREE JUDGED THIS A GENUINE WALL; THE STOP RULE APPLIED. |

Carried over, not queued: the wavefront's hair (0.0032 nm inside its fifth); 17 picked rows; two machines; the measure-and-rewrite
route's four unshown conditions; heaters and zone light (no figure to design to).

## STOPPED AT THE WALL (2026-12-12, after the twelfth referee pass)

The stop rule of queue 12 applied. The twelfth referee scored version 1.7 P1-P5 NOT MET, P6 MET and judged, condition by condition,
that the project has reached a genuine wall for the bar it was given: P1 and P4 rest on designs, craft and instruments nobody
publishes (or on the author's ruling whether they should ask for less); P2's overlay and dose rest on a reading, a frame, a machine's
error budget and a source figure nobody publishes, and its pair of layers on the author's ruling; P5 follows them; P3 alone could be
changed by work within reach, and that would not change the verdict. The drafter accepts the judgement (ledger G39).

**No chain is running and none is scheduled. There is no QUEUE 13.** Nothing is to be started until the author rules. [2026-12-12 14:52 PT: the author ruled on (d) - Chapter 3, the 13 nm machine; see the end of this file.]

For the author:
- (a) whether P1 and P4 are re-scoped, or the deliverable stays what version 1.7 calls itself (a requirement, an allocation and twelve open work packages);
- (b) how the pair of unlike layers is scored (U13: 2.0 nm, the drafter's ruling, counted toward nothing);
- (c) whether 130 wafers an hour is a rating at 20 mJ/cm2 or binds every layer of the pair;
- (d) whether to go on to the 13 nm chapter on the same terms, bring in people or data, or stop;
- the older ones: 'release chapter 1' with F1-F5; the REPORTED doctrine question.

Available if he asks for it, and not started: ONE HOUSEKEEPING RUN on P3 - state and budget the start of a lot (ten readings before
the first wafer, or lots of one mask back to back; today 1.437 / 1.701 nm over a lot started afresh); settle the light chain's unlisted 0.90
(counted once or twice); the mask-alignment row at the reading the design actually uses; the twelve contradictions; the three old-pole
rows; the unlike total by the printed rule. It would not make this a blueprint.

## THE AUTHOR'S ANSWER TO THE STOP (2026-12-12 14:52 PT): CHAPTER 3, THE 13 nm MACHINE

"sure, let's do the 13nm chapter.. on the same principles as this one, and hopefully with what you've learned with this chapter,
the 13nm chapter will be much quicker to compile to the same point". Decision (d) above is answered. (a), (b), (c) and the older
ones are NOT. Chapter 2 stays version 1.7 as refereed; the housekeeping run was not asked for.

'The same point' = one document for a 13 nm machine (a requirement, an allocation against it, its open work packages, its tests
classed), generated from results, read once by a fresh hostile referee, every finding published. Not a blueprint: the same wall is
expected. The proposal test P1-P6 is unchanged.

## QUEUE 13 = CHAIN 11 (Chapter 3; RUNNING since 2026-12-12)

STOP RULE: after the referee pass of row 6, publish every finding, record, tell the author in at most six short sentences, schedule
NOTHING. No rework cycle. A run that meets a decision the author has not made decides it by research and best judgement under the
standing delegation, records it as the drafter's, and goes on; it never stops to ask.

STANDING RULES: the nine of CLAUDE.md ('CHAPTER 3'S STANDING RULES'). Files in `blueprint13/`; ledger prefix `Y`; page
`chapter-3.html`.

WHAT IS IN HAND (do not redo): the six-mirror NA 0.30 design of US 7,375,798 recovered and traced (D3, D4: 0.21-0.25 nm, unobscured,
mask lit at 9.3 degrees; `optics/trace_table14.py`, `table14_tolerance.py`); the rigorous mask solver and image model (`imaging/rcwa.py`,
`system.py`, `margin17.py`); E12 (13 nm lines 1.2-1.9 in steepness at NA 0.30 unless the poles are matched to the pattern); the pole
study (`poles20.py`: a leaf filling a fifth of the pupil); the stage model with its fast path (`stage/fast17.py`); the heat models
(`heat/flood17.py`, `two17.py`, `leaf20.py`, `mask17.py`, `wafer.py`); the light chain (`light/budget.py`, with its 0.90 hold-back now
to be LISTED); the overlay machinery (`budget/eleventh17.py` rows and drawing, `pair20.py` joint budget, `fixed20.py` per-machine
profiles); the reading on sensors, masks, tables, source, contamination (ledger U14-U35); no public unobscured NA 0.33 prescription
(L1); `optics/design033.py` (an earlier attempt to open the NA 0.25 design to 0.33).

| # | Work | Status |
|---|---|---|
| 1 | THE REQUIREMENT, THEN THE FIRST GATE. READ what the maker publishes for its 13 nm machines (NXE:3400C, 3600D, 3800E: resolution, overlay on one table and matched, throughput and the dose it is rated at) and what pair of layers a chip of that generation prints with them (pitches). FIX the requirement once (overlay under both scorings, throughput rating and dose, a fifth to spare), as ledger rows, before any budget. THEN the gate: can 13 nm lines and the contact layer be printed with what is in hand - the NA 0.30 design at 9.3 degrees with poles matched to the pattern and every allowance on, or the design opened toward NA 0.33 - or is this honestly a 14.4 nm machine? Decide by calculation, record the decision and what it costs. Set up `blueprint13/`. | DONE 2026-12-12: Y1-Y6. Requirement fixed first: 13 nm lines; overlay 1.1 nm; pair scored two ways (1.1 / 1.7 nm), counted under neither; 120 wph at 30 mJ/cm2; bar 2.0 over 100 nm of focus with every allowance on. THE GATE FAILED: on the Table 14 design (aperture 0.2965, mask at 9.30 degrees) 13 nm lines reach 1.62, finest passing 18 nm; perfect optics at 0.33 / 6 degrees 1.76, finest passing 16 nm, 13 nm only at a 1.0 nm resist blur; Table 14 not openable to 0.33 (clearance -1.8 mm). DECISION Y6: the bar stays; Chapter 3 is top-down - what a 13 nm machine would have to be - with Table 14 as a named stand-in. Rows 2-4 below reworded. |
| 2 | THE IMAGE, TOP-DOWN (reworded after the gate failed): at the TARGET of aperture 0.33 and a mask at 6 degrees, which combinations of mask contrast, resist blur, flare and wavefront error give 13 nm lines the bar over 100 nm of focus - the trade stated as numbers each party must meet, checked by an independent sum; the same for 14 nm lines (what chips of the 5 nm generation print); READ what is published on mask absorbers and resist blur against those numbers; the wavefront, focus and line-width allowances that follow; pattern movement per kind of lens error for the two pole settings at that target; what the optics work package must deliver (aperture, mask angle, residual, clearance), with Table 14 beside it as what is in hand. | DONE 2026-12-13: Y7-Y9. The resist's blur decides it: 13 nm lines need blur <= 1.0-1.5 nm, or a mask contrast >= 0.82 at 26 nm pitch (then 2 nm); 14 nm lines need <= 2.0 nm; lens error changes no outcome. Pattern movement per lens error and focus / line-width budgets carried to row 4. |
| 3 | LIGHT, SPEED, HEAT, TOP-DOWN for 120 wph at 30 mJ/cm2: the chain from source to wafer with EVERY factor listed in words and counted once (the 0.90 held back for dose included, once); watts at the wafer and at the source with every per-wafer and per-lot cost, from the first wafer of a lot; dose; the tables at that speed on many seeds (stage/fast17.py); mirror, wafer and mask heat at that level with Table 14's footprints as a named stand-in; each stated as what the subsystem must reach beside what Chapter 2's models give. | DONE 2026-12-13: Y10-Y11. Source 550 W in band (fifth at end of life, worst listed case, start of lot counted); illuminator 66% still an allocation; dose window 3.05 ms open; tables not limited by speed; heat scaled x1.48, not modelled. |
| 4 | THE OVERLAY ALLOCATION, TOP-DOWN against 1.1 nm with a fifth to spare: every row ALLOTTED a share and typed (model, sourced, picked), with Chapter 2's computed or sourced figure for the same row beside it and the factor between them; layers alike and the pair (two scorings), along and across the scan, from the first wafer of a lot and from the tenth; the rows whose gap is a wall named as such. | DONE 2026-12-13: Y12-Y13. On Chapter 2's 34 rows as a stand-in: every row at 0.66 of Chapter 2's for layers alike, 0.62 for the pair's machine part; 24 readings before the first wafer or one reading 1.53x finer than published; 7 rows at a wall. Lens-error movement, focus and line width at 0.33 NOT done: named as packages. |
| 5 | THE DOCUMENT AND THE PAGE: `blueprint13/` document generated from results and named for what it is; work packages with the number each must meet (none called a design); build tests each classed (runnable / at a wall) with marks set on simulated tests; what nobody publishes; the drafter's reading of P1-P6; a checker that compares it whole and a measured tamper count; `chapter-3.html` as a living page with its own citation cards; lineage; README. | DONE 2026-12-13: Y14. SPEC13.md and chapter-3.source.html generated by doc13.py; check13.py compares them whole (786 of 786 number changes noticed); 16 packages, none with a design; 15 tests, 11 at a wall; drafter's reading: P1, P2, P4 NOT MET, P3 not claimed, P5 not yet run, P6 stated. |
| 6 | THE REFEREE PASS (fresh, hostile, read-only, own code): publish every finding; the drafter's reruns; labels lowered where shown untrue; then STOP and report. | DONE 2026-12-13: Y15-Y16. FAILED: 15 findings, 6 major; P1-P5 NOT MET, P6 MET; 14 of 14 figures reproduced by the drafter. Published in SPEC13.md section 0, the page's section 19 and the audit trail. CHAIN 11 ENDED; nothing scheduled; waiting on the author. |

## QUEUE 14 - Chapter 3, version 0.2 (2026-12-13, at the author's direction to set the requirement by the typical use)

| # | Run | State |
|---|---|---|
| 1 | Research the typical production use (layers, pitches, focus, overlay, resist blur, illumination). | DONE 2026-12-13: Y17; report in expedition/research_notes/typical_use_13nm_2026-12-13.md. |
| 2 | Check the image model and bar against what is printed; decide the requirement from the research (after the failure, facts against stated). | DONE 2026-12-13: Y18, Y19 (bar 1.8; production pair 14 nm + contacts; focus 80 nm; overlay 1.0 nm). |
| 3 | Repair version 0.1 against the first referee's findings; regenerate as version 0.2. | DONE 2026-12-13: Y20, Y21; 16 packages, 16 tests, 10 at a wall. |
| 4 | A fresh referee pass on version 0.2. | DONE 2026-12-14 at the author's word ('yes, let's drill down on this'): version 0.2 FAILED - 18 findings (5 major, 9 moderate, 4 minor), P1-P5 NOT MET, P6 MET; the image result withdrawn as undetermined (it turns on the anchor resist's blur); the re-read requirement's lines, bar and focus parts count for nothing until the author rules; reading 2.11x finer, 45 readings, about 600 W. Y22, Y23; referee files blueprint13/referee/second_*. THE CYCLE STOPS: nothing reworked, nothing scheduled. |
| 5 | The author's ruling and the work it asked for. | DONE 2026-12-14 ('yes, set the target at 13'): Y24 (13 nm lines, judged at the best published resist blur 3.35 nm), Y25 (ruling13.py: 13 nm lines pass if the measured resist blurred >= 4.4 nm - undetermined, a threshold; readings on the binding row, 53, 2.28x finer; source 610 W; heat on one state 62.7 W / 2.43 mW). Unreviewed. Nothing scheduled. |
| 6 | A published blur for a chemically amplified resist. | DONE 2026-12-14 (author: 'yes'): Y26 (REPORTED: Dow 2013 4.9 nm fitted; 5-10 nm typical; Kozawa 2013 9.5 nm 3-D; ASML 2022 assumes 2 nm for a future resist), Y27 (blur13.py: every measured or fitted figure is above the 4.4 nm threshold; 13 nm lines 130-196 nm - EXPECTED to pass, not shown). The anchor resist's own blur is still unpublished. Unreviewed. Nothing scheduled. |

QUEUE 14 CLOSED 2026-12-14 15:13 PT by the author ('a good place to leave it ... the end of the road for publicly available data'). Chapter 3 stops as it stands; nothing scheduled.

