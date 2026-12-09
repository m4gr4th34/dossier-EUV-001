# Chapter 2 (draft) — a proposed blueprint for a 17 nm EUV scanner — v1.0-candidate

**Status: CANDIDATE THAT FAILED ITS FIFTH REFEREE PASS (2026-12-09). Not a
proposed blueprint.** The referee found five major faults in the budgets and
judged P1-P4 not met; the drafter's reruns confirm the majors (ledger E18). The
calculations underneath (mask, image, ray trace, prescription) were rebuilt
independently by the referee and agree. The budget tables below are printed as
they stood BEFORE that pass: the focus and overlay budgets do NOT close as
stated. This is the working document of the dossier's second chapter. The author's direction (2026-12-09): one chapter per machine - 17 nm
lines first, kept open until it is a proposed blueprint that engineers can
build against and report back on; then 13 nm; then 8 nm.

It is drafted by an AI system from public sources and its own calculations. The
author has not reviewed it. It is this dossier's own design; nothing here is
ASML's budget or ASML's design. Every number carries the label of its row in
`claim_ledger.csv`. Four hostile-referee passes have been run on earlier work.

How to use it. The design is the subsystem table, the budgets and the
specification sheets below. What it assumes but cannot prove on paper is listed
as 22 build tests in `BUILD_TESTS.md`; report a result against its BT number.
`consistency.py` recomputes the headline numbers from the scripts that own them
and fails if this file disagrees.

A blueprint at this level specifies what each part must do and how to prove
that it does. It does not contain suppliers' shop recipes (how a mirror is
polished or coated); it stops at specification and acceptance test, by design.
Out of scope altogether: software, reliability, cost, the factory, and how long
the optics stay clean.

## Two tests, and which one this chapter is working to

**The proposal test (P1-P6)** is the bar for saying "I have a proposed blueprint
for the 17 nm machine". A proposed blueprint is not a verified one: it is the
document an engineer needs before hardware work is worth starting.

| # | Condition | State 2026-12-09 |
|---|---|---|
| P1 | Complete: every subsystem has a design choice, numbers with tolerances, and an acceptance test with a pass mark a builder can run | NOT MET (fifth pass) — no mechanism is named for the pattern-shift correction; no calibration interval is specified; coatings, vibration isolation and out-of-band light have no sheet; several pass marks cannot be run as written |
| P2 | Closes on paper: wavefront, focus, overlay, light-and-throughput and dose-and-line-width budgets each add up with 20% to spare, every allowance counted as a specification on a named subsystem | NOT MET — focus now closes with every allowance on (46 of 70 nm, 35% to spare) at 5% flare and a resist blur of 3 nm or less (E22). Still failing: overlay as a two-machine difference (1.08 of 1.18 nm, 8%); the heat allowance spent six times; the light margin. Wavefront (23%) and dose (22%) close as stated |
| P3 | One set of numbers: no two rows disagree; every number has a ledger row and a true label; every calculation that can be checked against an independent answer has been | NOT MET — repaired since the fifth pass: the stage rows are now simulated at the design's parameters with one settling time (E19), the stage and wafer-heating models have independent checks (E19, E20), and `consistency.py` reads the tables row by row. Still open: the overlay convention, the cooling-plate conductance, and the other contradictions in the fifth-pass list |
| P4 | Feedback hooks: every OPEN-UNVERIFIED number and every allowance names a build test (what to measure, with what, and which result confirms or kills it) | NOT MET (fifth pass) — some allowances have no test (jitter, dose offset, single-mirror roughness, axial and curvature tolerances, pole balance, isolation, coatings) and some tests cannot be acted on (BT-06 has no corrector; BT-17, BT-18, BT-22 have unmeasurable or missing pass marks) |
| P5 | A fresh hostile-referee pass finds no internal contradiction; a major finding may stay open only as a named build test | FAILED — 18 findings, 5 major, all published in the audit trail; 1 resolved, 17 open |
| P6 | Limits: not ASML's design; specification and test only; whether it competes is the author's FORECAST | met |

**The verification test (A1-A12)** below is the higher bar: the design shown
correct on paper. It is kept and scored honestly, but it is no longer the bar
for the word "proposed". No A criterion passes.

## The acceptance test

| # | Criterion | State 2026-12-09 |
|---|---|---|
| A1 | Every subsystem has a stated design with numbers | PARTLY — every subsystem has design choices and specifications (sheets below); none has a detailed design, and the illuminator has no ray trace |
| A2 | Imaging: a traced prescription meets its wavefront target, and a computed image of the target lines has usable contrast with the specified flare, aberration and vibration | PARTLY — a prescription re-optimised for a 1 mm strip reaches 0.04-0.10 nm (D7, two tracers; first-order tolerances D8). The image with both polarisations, that design's own wavefront and flare has a steepness of 2.46 with matched poles and stays above 2 over 250 nm of focus (E13); vibration not folded in (1 nm of jitter costs 1.7%); resist is an assumed blur; one pattern only |
| A3 | Light: source-to-wafer budget closes with no unexplained factor above 1.2 | FAIL — a reflection count gives 1.2-1.8%; the throughputs imply 0.49-0.64%; a factor of 1.4-3 is unexplained (G4, H4) |
| A4 | Throughput: one model reproduces a real machine and gives the design 135 wph or more | PARTLY — the model reproduces 170 for the machine it was fitted to and gives this design 136 (G5), 148 with the source reserve (G7); every input is an allocation |
| A5 | Overlay: every term modelled or sourced; total within target with 20% margin | PARTLY — at the rung's own 1.18 nm target twelve rows give 0.77 nm in quadrature, 35% to spare (E16); but only three rows are simulated and two computed; seven are allowances (58% of the variance); a plain sum is 2.2 times the target |
| A6 | Every critical part has public evidence that it has been made, or nearly; every unknown is a named experiment | PARTLY — mirrors 'reported by makers', sizes unknown |
| A7 | A fresh hostile-referee pass leaves no major finding open | FAIL — fourth pass: 14 findings, 5 major; one major stays open (focus feeds overlay through pitch and the budget has no term); the corrections to the others are unreviewed |
| A8 | Each part has a specification and an acceptance test a supplier could be held to | PARTLY — every subsystem has a sheet with a test and a pass mark; for the mirrors the best published absolute test (0.038 nm) is no finer than the 0.04 nm it must verify (BT-02) |
| A9 | Focus: a budget for levelling, mask flatness and image tilt against the depth of focus | PARTLY — a budget of seven allowances (46 nm) closes against the computed range (E13, E14), but every term is an allowance: none is sourced or modelled |
| A10 | Line-width uniformity and dose control: a budget from source noise, slit uniformity, flare and resist | PARTLY — a budget of allowances closes (0.15 of 0.34 nm, E15) with its two formulas checked; no resist model; other pitches not computed |
| A11 | Heat in the mirrors, contamination and optics lifetime | FAIL — in-band power absorbed per element is counted two ways (H5: first projection mirror 3-12 W, mask 5.5-41 W, first illuminator mirror 20-83 W), and those ranges hold only if the unexplained light is lost elsewhere (155-206 W on the first illuminator mirror if it is lost there); no thermal or deformation model; contamination and lifetime not started |
| A12 | Measurement architecture: what is measured against what, how it is calibrated, with sourced disturbance spectra | PARTLY — an architecture is chosen with resolutions and rates (G6); no disturbance spectra, no six-axis dynamics, no evidence the sensor figures are achievable |

"I have a blueprint" requires every criterion to PASS for a rung. Even then it
would be a paper design: whether a machine built to it competes is a FORECAST
that belongs to the author, with a dated signpost.

## The design, subsystem by subsystem (rung 1)

| Subsystem | Design value | Ledger | Standing |
|---|---|---|---|
| Projection optics | Six mirrors, ring field, NA 0.25, 4x; re-optimised from the first embodiment of US 6,033,079 for a strip 1 mm wide at the wafer (hudyma_reopt_na025_ring1mm.json): design residual 0.04-0.10 nm; largest mirror from a 0.72 m parent | D1, D2, D7, D8 | traced by two independent tracers; first-order tolerances done (D8); no statistical roll-up |
| Mirror figure and finish | figure 0.04 nm RMS per mirror (E14: 0.05 leaves too little margin); mid-scale roughness 0.10 nm (5% flare; E22); fine roughness 0.10 nm; coatings are NOT yet in the budget | E14, E22, J3-J6 | 0.04 nm figure and 0.13 nm mid-scale roughness are reported by ONE maker (J3); the 0.10 nm asked here is beyond that report; another maker reports 0.10 nm figure (J4), which would fail this budget; no single-mirror test of proven absolute accuracy at this level is published (BT-02) |
| Mirror stability | between calibrations, per mirror: tilt 0.06-0.23 nrad, sideways 0.03-0.5 nm, along the axis 0.4-5.6 nm, radius 0.4-7.7 ppb (set by overlay; image sharpness alone would allow 75 to 2,800 times more) | D8, B5 | derived requirement; no mount or sensor designed |
| Illuminator | field-facet mirror with tiltable facets; pupil-facet mirror; two transfer mirrors; two poles matched to the pattern (13% of the pupil); fills a 26 x 1 mm arc; geometric efficiency at least 66%; evenness along the strip 0.5%; poles equal to 2% | G4, G5, E15, E22 | outline plus specifications; no ray trace; whether 66% is achievable is unknown |
| Source | tin laser-produced plasma; 300 W in band at the doorway available, 250 W used; 50 kHz; plasma no larger than 0.2 mm; pulse-to-pulse energy noise 1.5% (1 sigma); a tenth of the output held back for dose control | G1, G5, G7, E15 | power REPORTED by its maker; the rest are specifications |
| Light at wafer | 1.30 W (0.52% of 250 W), allocated element by element; a fifth more source power held in reserve | G5, G7, H4 | an allocation, not an explanation: a real machine's throughputs imply 0.49-0.64% |
| Wafer stage | 20 kg fine stage; 0.25 m/s at 20 mJ/cm2; 20 m/s2; 10 ms allowed for the ramp and 16 ms for settling; 300 Hz loop at 20 kHz; feedforward 1.5 samples early; moving mass known to 0.03%; resonances at 1 kHz or above known to 1% | E19, G5 | one-axis simulation at the design's parameters, checked against a second implementation; sensitivity peak 2.7 is poor |
| Mask stage | as wafer stage at 4x speed and acceleration (1.0 m/s, 80 m/s2); simulated error 0.17 nm at wafer scale | E19 | simulation only |
| Wafer heating | two cooled plates 2.5 mm long either side of the 1 mm strip, 5.6 K below the wafer, 0.1 mm gap with gas at several hundred Pa; per-field correction; residual 0.20 nm | E5, E15, H6 | one-field simulation; plates specified, not designed |
| Mask heating | cooled through its back; 5-20 W on average; front 2-7 K warmer than back; substrate 5 ppb/K; a temperature model corrects the uniform part; residual 0.20 nm | H5, H6 | specification; no clamp or model designed |
| Sensor frame | low-expansion material (20 ppb/K), 0.5 m, held to 15 mK between alignments; carries the optics' reference and every position sensor | G6, B3 | design choice; no dynamics modelled |
| Alignment and sensors | tables to 0.06 nm at 20 kHz; mirrors to 0.01 nm in six axes; alignment 0.28 nm; mask alignment 0.4 nm at the mask; level sensor 20 nm; in-machine wavefront sensor repeatable to 0.02 nm | G2, G6 | specifications; process effects on marks unmodelled |
| Vacuum | hydrogen at about 5 Pa | H1 | REPORTED practice |
| Throughput | 136 wafers/hour at 20 mJ/cm2 (0.25 m/s), 109 at 30; 148 if the source reserve reaches the wafer | G5, G7, H2 | conjecture; 80% of the published figure for ASML's 2019 machine |
| Overlay | 0.77 nm in quadrature against 1.18 (35% to spare); 2.57 nm as a plain sum | E16 | three rows simulated, two computed, seven allowances |

## Budgets (rung 1), as proposed

Illumination: two poles matched to the pattern (about 13% of the pupil), equal
in brightness to 2%. Flare 5%, not the 8.5% of earlier versions: with every
allowance switched on the focus budget closes only at the lower flare (E21,
E22), and that asks for mid-scale mirror roughness of 0.10 nm, tighter than the
0.13 nm of the one maker's report on file. Smaller poles would also restore the
focus range (160 nm) but raise the pattern shift per nm of lens error from 1.7
to 2.5 nm and halve the etendue margin; a resist blur of 2.5 nm would restore it
(150 nm) without touching the machine. Neither is assumed.

Wavefront, for sharpness (nm RMS, added in quadrature; target 0.30):

| Term | Allowance | Specification on |
|---|---|---|
| Design residual, worst field point | 0.10 | the prescription (D7) - computed |
| Six mirrors' figure, 0.04 nm surface each, counted twice | 0.20 | mirror maker |
| Residual after alignment in the machine | 0.05 | assembly and in-machine wavefront sensor |
| Drift between calibrations | 0.035 | mirror mounts and frame (D8) |
| Heat | 0.035 | mirror substrate and cooling |
| **Total** | **0.23** (23% inside) | |

Wavefront, for pattern position: 1.7 nm of shift per nm of wavefront (1 sigma).
The static part is assumed measured and corrected per machine and pattern
(a conjecture, to be a build test). Uncorrectable: drift 0.035, heat 0.035,
wavefront-sensor error 0.02 nm -> 0.28 nm at 3 sigma, one overlay share.

Focus (nm, added in quadrature; half-range 70 nm: the 5th-percentile range of 140 nm
over which steepness stays above 2.0 at five field heights with EVERY allowance on -
0.21 nm of random lens error on top of the design's own, flare 5%, resist blur 3 nm,
jitter 0.2 nm; blueprint/imaging/margin17.py. At a blur of 3.5 nm the range is 60 nm
and this budget fails):

| Term | Allowance | Specification on |
|---|---|---|
| Wafer height measurement | 20 | level sensor |
| Wafer flatness on its table within the 26 x 1 mm strip | 30 | wafer table and clamp |
| Table vertical following | 15 | wafer stage |
| Mask height (16 nm at the mask) | 1 | mask clamp and stage |
| Mirror drift | 10 | mirror mounts |
| Heat | 15 | mirror and mask cooling |
| Setting best focus | 15 | image sensor and calibration |
| **Total** | **46** (65% of 70) | |

Overlay between two machines (nm; target 1.18 = 0.9 x 17/13, this dossier's choice):

| Row | nm | Kind | Specification on |
|---|---|---|---|
| Wafer table when exposure starts | 0.19 | simulated | wafer stage (E4) |
| Mask table, at wafer scale | 0.19 | simulated | mask stage (E4) |
| Wafer heating after per-field correction | 0.20 | simulated | cooling plates (E5, E15) |
| Pattern shift from wavefront change | 0.28 | computed | mounts, cooling, wavefront sensor (E14) |
| Focus error sliding other line widths | 0.23 | computed | focus budget (E13) |
| Mirror drift between calibrations | 0.28 | allowance | mirror mounts and sensors (D8) |
| Wafer alignment | 0.28 | allowance | alignment sensor, mark quality |
| Mask height, 16 nm at the mask | 0.27 | allowance | mask clamp and stage |
| Wafer clamp | 0.20 | allowance | burl heights to 2.6 nm over 5 mm |
| Mask heating after correction | 0.20 | allowance | mask cooling and model (H6) |
| Frame drift | 0.15 | allowance | frame temperature to 15 mK (G6) |
| Mask alignment, at wafer scale | 0.10 | allowance | image sensor |
| **In quadrature** | **0.77** (35% to spare) | | plain sum 2.57 |

Mirror heat (order of magnitude): unbalanced heat on a projection mirror must
stay under 0.06-0.6 W of the 1.5-6 W it absorbs, and its surface within 0.6 K
of the zero-expansion temperature (H6). The tightest thermal requirement here;
no heater or cooling design exists.

Light, doorway to wafer (fractions multiply; source 250 W in band):

| Element | Fraction | Basis |
|---|---|---|
| Four illuminator mirrors, 67% each | 0.202 | typical coating |
| Illuminator geometry (facet gaps, fill, strip overfill) | >= 0.66 | **the specification**; unverified |
| Mask, clear area | 0.65 | H5 |
| Six projection mirrors, 67% each | 0.090 | typical coating |
| Colour mismatch | 0.80 | E1 |
| Hydrogen | 0.97 | H1 |
| Scatter out of the image | 0.95 | allowance |
| Held back for dose control | 0.90 | allowance |
| **At the wafer** | **0.52% = 1.30 W** | 136 wafers/hour at 20 mJ/cm2 |

Reserve: the source is specified at 300 W and the budget uses 250 W, a fifth to
spare (G7). If all of it reached the wafer: 1.56 W, 0.30 m/s, 148 wafers/hour,
and every heat load in H5 and H6 a fifth higher.

Dose (3 sigma): 200 pulses per point; pulse noise 1.5% -> 0.33%; energy sensor
0.2%; total 0.39% of an allowed 0.5%.

Line width of 17 nm lines (3 sigma, nm; allowance 0.34 = 2%): dose 0.081,
evenness along the strip 0.081, flare variation 0.081, focus 0.044, jitter
0.014 -> 0.15 (43% used; computed at a steepness of 2.11 - at the design's 5%
flare it is 2.16 and each term is 2% smaller). Outside the machine's budget: mask line-width errors
and photon counting (0.29 nm per 17 nm of edge, 1 sigma, if a fifth of the
light is absorbed).

<!-- SPEC SHEETS BEGIN (generated by blueprint/build_tests.py) -->
## Specification sheets (rung 1)

One sheet per subsystem: the design choice, the numbers already in the ledger, the acceptance test, and the build
tests (`BUILD_TESTS.md`) that would confirm or kill them.

### Source

- **Design choice:** Tin laser-produced plasma, light collected over 5 sr to a doorway.
- **Numbers:** 300 W in band at the doorway available, 250 W used (G1, G7); 50 kHz; pulse noise 1.5%, 1 sigma (E15); plasma no larger than 0.2 mm (G5); a tenth held back for dose control (G5).
- **Acceptance test:** Maker's acceptance run of several hours at 250 W with the pulse statistics recorded.
- **Build tests:** BT-05

### Illuminator

- **Design choice:** Field-facet mirror with tiltable facets, pupil-facet mirror, two transfer mirrors; two poles matched to the pattern.
- **Numbers:** Fills a 26 x 1 mm arc at the wafer; poles 13% of the pupil; geometric efficiency 66% or more (G5); mirrors 67% (G5); evenness along the strip 0.5% (E15); the two poles equal to 2% (E22).
- **Acceptance test:** Efficiency, evenness and pupil shape measured at the mask plane.
- **Build tests:** BT-01, BT-04, BT-17

### Mask and mask table

- **Design choice:** Reflective mask lit at 3.86 degrees, no membrane; table at four times wafer speed; mask cooled through its back.
- **Numbers:** Clear-area reflectivity 65% (G5); pattern height within 16 nm (E16); table error 0.19 nm at wafer scale (E4, E16); substrate 5 ppb/K, front no more than 7 K above back, 0.20 nm after correction (H6); alignment 0.4 nm at the mask (G6).
- **Acceptance test:** Table error and mask height measured under scan; heated-mask pattern movement before and after correction.
- **Build tests:** BT-04, BT-11, BT-13, BT-15, BT-22

### Projection optics

- **Design choice:** Six mirrors, ring field, NA 0.25, fourfold reduction: the prescription in optics/hudyma_reopt_na025_ring1mm.json.
- **Numbers:** Design residual 0.04-0.10 nm over a 1 mm strip (D7); six mirrors at 0.04 nm figure (E14); total wavefront 0.23 of an allowed 0.30 nm (E14); flare 5%, which asks for mid-scale roughness of 0.10 nm (E22); reflectivity 67% each (G5).
- **Acceptance test:** Wavefront of the assembled optics at wavelength across the strip: 0.30 nm RMS or better, static part mapped for correction.
- **Build tests:** BT-02, BT-04, BT-06, BT-18

### Mirror mounts, sensors and heat

- **Design choice:** Each mirror held and measured against the sensor frame in six axes; heaters keep the heat on each mirror constant and even.
- **Numbers:** Per mirror between calibrations: sideways 0.03-0.5 nm, tilt 0.06-0.23 nrad, along the axis 0.4-5.6 nm (D8); sensor noise 0.01 nm (G6); wavefront drift 0.035 nm and heat 0.035 nm (E14); unbalanced heat under 0.06-0.6 W, surface within 0.6 K of zero expansion (H6).
- **Acceptance test:** Mirror dummy held to its tolerance for a calibration interval under real disturbances; heated-substrate shape change.
- **Build tests:** BT-03, BT-07, BT-08

### Wafer table

- **Design choice:** Coarse and fine stage, six axes, measured against the frame; two tables so that one is measured while the other is exposed.
- **Numbers:** 0.25 m/s at 20 mJ/cm2, 20 m/s2, 10 ms allowed for jerk and 16 ms for settling (G5); 0.19 nm in plane from 16 ms after the end of acceleration, with the moving mass known to 0.03% (E19; simulated: 0.18); 15 nm vertically (E14); 300 Hz loop at 20 kHz, resonances at 1 kHz or above known to 1% (E4).
- **Acceptance test:** Error against the frame during a full wafer of scans.
- **Build tests:** BT-10, BT-20

### Wafer clamp and cooling plates

- **Design choice:** Burl clamp; two cooled plates either side of the lit strip with gas in the gap.
- **Numbers:** Burl heights to 2.6 nm over 5 mm (E16); flatness in the strip 30 nm (E14); plates 2.5 mm long, 5.6 K below the wafer, several hundred Pa in a 0.1 mm gap (H6, E3); 0.20 nm left after per-field correction (E15, E16).
- **Acceptance test:** Mark movement on a heated wafer before and after correction; clamped-wafer shape.
- **Build tests:** BT-12, BT-14

### Sensor frame and measurement

- **Design choice:** One low-expansion frame carrying the optics' reference and every sensor.
- **Numbers:** 0.5 m at 20 ppb/K held to 15 mK, 0.15 nm (G6); tables to 0.06 nm at 20 kHz (G6); alignment 0.28 nm (E16); level sensor 20 nm, best focus 15 nm (E14); wavefront sensor repeatable to 0.02 nm (E14, G6).
- **Acceptance test:** Each sensor against an independent reference; frame length against temperature.
- **Build tests:** BT-07, BT-09, BT-15, BT-16

### Vacuum and cleanliness

- **Design choice:** Hydrogen at about 5 Pa around the optics; a mask without a membrane.
- **Numbers:** Hydrogen transmits 97% over 5 m (H1, G5); a 50 nm particle on the mask prints (H1). Contamination rate and optics lifetime are NOT specified here: no number for them exists in this dossier.
- **Acceptance test:** Gas transmission; particles added per mask load.
- **Build tests:** BT-04, BT-22

### Dose, image and overlay as a system

- **Design choice:** Dose set by pulse count through a graded strip; image and overlay verified on wafers.
- **Numbers:** 200 pulses per point; dose 0.39% of an allowed 0.5% (E15); line width 0.15 of 0.34 nm (E15); with every allowance on, steepness 2.16 in focus and above 2.0 over 140 nm of focus (5th percentile; E21, E22), provided the resist's blur is 3 nm or less; focus errors 46 nm (E14); overlay 0.77 of 1.18 nm in quadrature (E16); 136 wafers/hour (G5).
- **Acceptance test:** Printed 17 nm lines through focus and dose; machine-to-machine overlay on reference wafers.
- **Build tests:** BT-17, BT-18, BT-19, BT-21

<!-- SPEC SHEETS END -->

## Rung 2 (14 nm lines, perhaps 13): what changes

Projection optics: the recovered six-mirror NA 0.30 design of US 7,375,798
(D3, D4). Mask lit at 9.3 degrees (production machines: 6). v0.2 concluded that
this rung needs a design with a gentler mask angle. That is WITHDRAWN: it came
from lighting a mask made for 6 degrees at 9.3. With the mask's mirror tuned for
the angle (films about 1% thicker) the rigorous calculation gives 14.4 nm lines a
steepness of 2.1-2.3 and 13 nm lines 1.2-1.9, close to the 6-degree values
(2.2-2.5 and 1.3-2.0). 13 nm lines need poles matched to the pattern at either
angle. Whether the steeper angle costs more in ways not computed (shadowing in
the other direction, other patterns, the second polarisation) is a conjecture
(E12, OPEN-UNVERIFIED). Mask height tolerance 7 nm (rung 1: 16 nm). Design
residual 0.21-0.25 nm, not re-optimised.

## What the fifth referee pass found (2026-12-09), and what must be redone

Sound, rebuilt independently by the referee: the mask solver (both
polarisations), the image calculation, the ray trace and its mapping into the
image, the 1 mm prescription, and the arithmetic of every table.

Not sound - each a calculation to redo, none a wall:

1. DONE (E21, E22): focus with every allowance switched on at once. At the old
   8.5% flare the range is 90 nm and the budget fails; the design now asks for
   5% flare (mid-scale roughness 0.10 nm), which gives 140 nm: 46 of 70, 35%
   to spare, at the unchanged bar of 2.0 and ONLY if resist blur is 3 nm or less.
2. Overlay with one convention (per exposure or two-machine difference), one
   confidence level, and closure shown at 0.9 nm as well as 1.18.
3. DONE (E19): the stage simulation at the design's own speed, acceleration and
   strip, read at a fixed time: 16 ms of settling and mass known to 0.03% give
   0.18 nm (wafer) and 0.17 nm (mask); the same 16 ms is used by throughput.
4. Pattern shift budgeted per kind of lens error (0.4 to 6.5 nm per nm), with a
   named corrector and its degrees of freedom, or without one.
5. Mirror heat allocated per mirror, with a bound that respects the temperature
   gradient in the glass.
6. Light and throughput margin stated against a requirement, the reserve
   allotted once; the throughput model checked on something it was not fitted to.
7. Frame and sensor specifications derived from the mirror tolerances; coatings
   in the wavefront budget; pole balance through pitch; cooling-plate
   conductance made consistent with E3.
8. Build tests: pass marks that can be measured; a test for every allowance;
   a consistency check that reads the tables.

## What this candidate is, and is not

It is: a complete set of design choices and specifications for one machine,
budgets that close on paper under stated rules, and 22 build tests that say what
hardware must show. Three things in it have passed checks against independent
answers and could be used as they stand: the mask-and-image calculation
(`imaging/rcwa.py`, `imaging/system.py`: fourteen validations), the six-mirror
prescription for a 1 mm strip with its first-order tolerances (two ray tracers
agree), and the one-axis stage-loop sizes.

It is not: a verified design. 58% of the overlay budget by weight, all of the
focus budget and most of the light budget are allowances - specifications this
dossier chose, which nobody has shown can be met. No part has a detailed design.

Highest risks, in the order the build tests take them: whether an illuminator
can pass 66% of its light into a 1 mm arc (BT-01); whether mirrors can be made
and proven to 0.04 nm (BT-02); whether mirror heating can be balanced to a tenth
or better (BT-03); whether static pattern shifts can be calibrated out (BT-06).

## Walls that reading and calculation did not get past

1. How mirrors of this accuracy are made and proven: makers report results, not
   recipes, and the best published absolute test (0.038 nm) is no finer than the
   tolerance it would have to verify.
2. Where the light goes: a factor of 1.4-3 between a reflection count and what
   real machines deliver is unexplained in public sources. This design allocates
   it to the illuminator's geometry; it does not explain it.
3. A high-NA (8 nm) design: the production form is anamorphic and free-form; no
   readable prescription was found and this dossier's tracer cannot follow one.
4. The machine's real error budgets and disturbance spectra: unpublished.

Work queue: `expedition/BLUEPRINT_PLAN.md`, "QUEUE 2", "QUEUE 3" and "LEFT AFTER CHAIN 2".
