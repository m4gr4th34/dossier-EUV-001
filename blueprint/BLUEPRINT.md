# Chapter 2 (draft) — a proposed blueprint for a 17 nm EUV scanner — v0.7

**Status: NOT YET A PROPOSED BLUEPRINT.** This is the working document of the
dossier's second chapter. The author's direction (2026-12-09): one chapter per
machine - 17 nm lines first, kept open until it is a proposed blueprint that
engineers can build against and report back on; then 13 nm; then 8 nm.

It is drafted by an AI system from public sources and its own calculations. The
author has not reviewed it. It is this dossier's own design; nothing here is
ASML's budget or ASML's design. Every number carries the label of its row in
`claim_ledger.csv`. Four hostile-referee passes have been run on the work so far.

A blueprint at this level specifies what each part must do and how to prove
that it does. It does not contain suppliers' shop recipes (how a mirror is
polished or coated); it stops at specification and acceptance test, by design.
Out of scope altogether: software, reliability, cost, the factory.

## Two tests, and which one this chapter is working to

**The proposal test (P1-P6)** is the bar for saying "I have a proposed blueprint
for the 17 nm machine". A proposed blueprint is not a verified one: it is the
document an engineer needs before hardware work is worth starting.

| # | Condition | State 2026-12-09 |
|---|---|---|
| P1 | Complete: every subsystem has a design choice, numbers with tolerances, and an acceptance test with a pass mark a builder can run | PARTLY — every subsystem now has design values or specifications (source, illuminator, sensors, cooling plates, mask cooling included); the acceptance tests are not yet written |
| P2 | Closes on paper: wavefront, focus, overlay, light-and-throughput and dose-and-line-width budgets each add up with 20% to spare, every allowance counted as a specification on a named subsystem | PARTLY — wavefront 23%, focus 30-64%, overlay 35% (E16, in quadrature, at the rung's own 1.18 nm), dose 22%, line width 57% to spare; light and throughput have NO margin (136 wafers/hour against a floor of 135, and only if the illuminator's geometry passes 66%) |
| P3 | One set of numbers: no two rows disagree; every number has a ledger row and a true label; every calculation that can be checked against an independent answer has been | PARTLY |
| P4 | Feedback hooks: every OPEN-UNVERIFIED number and every allowance names a build test (what to measure, with what, and which result confirms or kills it) | FAIL — not started |
| P5 | A fresh hostile-referee pass finds no internal contradiction; a major finding may stay open only as a named build test | FAIL — not yet run on a complete draft |
| P6 | Limits: not ASML's design; specification and test only; whether it competes is the author's FORECAST | met |

**The verification test (A1-A12)** below is the higher bar: the design shown
correct on paper. It is kept and scored honestly, but it is no longer the bar
for the word "proposed". No A criterion passes.

## The acceptance test

| # | Criterion | State 2026-12-09 |
|---|---|---|
| A1 | Every subsystem has a stated design with numbers | PARTLY — illuminator in outline only; source, sensors, cooling hood and mask cooling are requirements without designs |
| A2 | Imaging: a traced prescription meets its wavefront target, and a computed image of the target lines has usable contrast with the specified flare, aberration and vibration | PARTLY — a prescription re-optimised for a 1 mm strip reaches 0.04-0.10 nm (D7, two tracers; first-order tolerances D8). The image with both polarisations, that design's own wavefront and flare has a steepness of 2.46 with matched poles and stays above 2 over 250 nm of focus (E13); vibration not folded in (1 nm of jitter costs 1.7%); resist is an assumed blur; one pattern only |
| A3 | Light: source-to-wafer budget closes with no unexplained factor above 1.2 | FAIL — a reflection count gives 1.2-1.8%; the throughputs imply 0.49-0.64%; a factor of 1.4-3 is unexplained (G4, H4) |
| A4 | Throughput: one model reproduces a real machine and gives the design 135 wph or more | PARTLY — two parameters fitted to two published numbers of a different machine; depends on A3 |
| A5 | Overlay: every term modelled or sourced; total within target with 20% margin | PARTLY — at the rung's own 1.18 nm target twelve rows give 0.77 nm in quadrature, 35% to spare (E16); but only three rows are simulated and two computed; seven are allowances (58% of the variance); a plain sum is 2.2 times the target |
| A6 | Every critical part has public evidence that it has been made, or nearly; every unknown is a named experiment | PARTLY — mirrors 'reported by makers', sizes unknown |
| A7 | A fresh hostile-referee pass leaves no major finding open | FAIL — fourth pass: 14 findings, 5 major; one major stays open (focus feeds overlay through pitch and the budget has no term); the corrections to the others are unreviewed |
| A8 | Each part has a specification and an acceptance test a supplier could be held to | PARTLY — stages yes; mirrors no (the best published absolute test, 0.038 nm, equals the tolerance it would have to verify); source, illuminator, sensors no |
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
| Mirror figure and finish | figure of order 0.05 nm RMS per mirror or better (no firm number: E8's 0.04 was withdrawn); mid-scale 0.13 nm (8.5% flare); fine roughness 0.10 nm | J3-J6 | reported by two makers, sizes unknown; no test of proven absolute accuracy |
| Mirror stability | between calibrations, per mirror: tilt 0.06-0.23 nrad, sideways 0.03-0.5 nm, along the axis 0.4-5.6 nm, radius 0.4-7.7 ppb (set by overlay; image sharpness alone would allow about 100 to 1,000 times more) | D8, B5 | derived requirement; no mount or sensor designed |
| Illuminator | field-facet mirror with tiltable facets; pupil-facet mirror; two transfer mirrors; two poles matched to the pattern (13% of the pupil); fills a 26 x 1 mm arc; geometric efficiency at least 66%; evenness along the strip 0.5%; pole balance 5% | G4, G5, E15 | outline plus specifications; no ray trace; whether 66% is achievable is unknown |
| Source | tin laser-produced plasma, 250 W in band at the doorway, 50 kHz, plasma no larger than 0.2 mm, pulse-to-pulse energy noise 1.5% (1 sigma), a tenth of the output held back for dose control | G1, G5, E15 | power REPORTED by its maker; the rest are specifications |
| Light at wafer | 1.30 W (0.52% of source power), allocated element by element | G5, H4 | an allocation, not an explanation: a real machine's throughputs imply 0.49-0.64% |
| Wafer stage | 20 kg fine stage; 0.24-0.31 m/s; 15-30 m/s2; 300 Hz loop at 20 kHz; feedforward 1.5 samples early; mass known to 0.01-0.1%; resonances known to 1-2% | E2, E4 | one-axis simulation; sensitivity peak 2.7 is poor |
| Mask stage | as wafer stage at 4x speed and acceleration | E4 | simulation only |
| Wafer heating | two cooled plates 2.5 mm long either side of the 1 mm strip, 5.6 K below the wafer, 0.1 mm gap with gas at several hundred Pa; per-field correction; residual 0.20 nm | E5, E15, H6 | one-field simulation; plates specified, not designed |
| Mask heating | cooled through its back; 5-20 W on average; front 2-7 K warmer than back; substrate 5 ppb/K; a temperature model corrects the uniform part; residual 0.20 nm | H5, H6 | specification; no clamp or model designed |
| Sensor frame | low-expansion material (20 ppb/K), 0.5 m, held to 15 mK between alignments; carries the optics' reference and every position sensor | G6, B3 | design choice; no dynamics modelled |
| Alignment and sensors | tables to 0.06 nm at 20 kHz; mirrors to 0.01 nm in six axes; alignment 0.28 nm; mask alignment 0.4 nm at the mask; level sensor 20 nm; in-machine wavefront sensor repeatable to 0.02 nm | G2, G6 | specifications; process effects on marks unmodelled |
| Vacuum | hydrogen at about 5 Pa | H1 | REPORTED practice |
| Throughput | 136 wafers/hour at 20 mJ/cm2 (0.25 m/s), 109 at 30; 150 if 0.64% of the light arrived | G5, H2 | conjecture; 80% of the published figure for ASML's 2019 machine |
| Overlay | 0.77 nm in quadrature against 1.18 (35% to spare); 2.57 nm as a plain sum | E16 | three rows simulated, two computed, seven allowances |

## Budgets (rung 1), as proposed

Illumination: two poles matched to the pattern (about 13% of the pupil). Poles
filling a fifth of the pupil do not leave a usable focus range once resist blur
is counted (E13).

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

Focus (nm, added in quadrature; half-range 125 nm for the aerial image, 65 nm
after a 3 nm resist blur):

| Term | Allowance | Specification on |
|---|---|---|
| Wafer height measurement | 20 | level sensor |
| Wafer flatness on its table within the 26 x 1 mm strip | 30 | wafer table and clamp |
| Table vertical following | 15 | wafer stage |
| Mask height (16 nm at the mask) | 1 | mask clamp and stage |
| Mirror drift | 10 | mirror mounts |
| Heat | 15 | mirror and mask cooling |
| Setting best focus | 15 | image sensor and calibration |
| **Total** | **46** (36% of 125; 70% of 65) | |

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

Dose (3 sigma): 200 pulses per point; pulse noise 1.5% -> 0.33%; energy sensor
0.2%; total 0.39% of an allowed 0.5%.

Line width of 17 nm lines (3 sigma, nm; allowance 0.34 = 2%): dose 0.081,
evenness along the strip 0.081, flare variation 0.081, focus 0.044, jitter
0.014 -> 0.15 (43% used). Outside the machine's budget: mask line-width errors
and photon counting (0.29 nm per 17 nm of edge, 1 sigma, if a fifth of the
light is absorbed).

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

## What stands between this and something a team could build from

(from the third and fourth referee passes)
1. One imaging, focus and line-width budget from a rigorous mask and resist
   calculation (both polarisations) on the re-optimised prescription with its
   own aberrations, toleranced, with the mirrors' heat load.
2. A ray-traced collector and illuminator with a light budget that closes;
   throughput, the usable strip width and every heat load scale from it.
3. A measurement architecture with sourced disturbance spectra, six-axis
   dynamics, and supplier tests more accurate than the tolerances they check.

## What a team could take from this today, and what it could not

Could take, because each has passed a check against an independent answer:
- a one-polarisation rigorous mask solver (`blueprint/imaging/rcwa.py`), five
  validations including a weak-grating limit, re-derived by the fourth referee;
- a traced six-mirror NA 0.25 prescription reaching 0.04-0.10 nm over a 1 mm
  strip, agreed by two independently written ray tracers on rays the optimiser
  never saw (`blueprint/optics/`);
- sizes for the stage control loop from a one-axis simulation, with its known
  weaknesses listed (E2, E4);
- the list of what failed, in the audit trail.

Could not take: a verdict on rung 2 or 3, a focus or overlay budget, heat
loads, a light budget, or tolerances a mirror supplier could be held to.

## Walls that reading and calculation did not get past

1. How mirrors of this accuracy are made and proven: makers report results, not
   recipes, and the best published absolute test (0.038 nm) is no finer than the
   tolerance it would have to verify.
2. Where the light goes: a factor of 1.4-3 between a reflection count and what
   real machines deliver is unexplained in public sources.
3. A high-NA (8 nm) design: the production form is anamorphic and free-form; no
   readable prescription was found and this dossier's tracer cannot follow one.
4. The machine's real error budgets and disturbance spectra: unpublished.

Not a wall after all: a well-corrected rung-1 prescription (see A2).

Work queue: `expedition/BLUEPRINT_PLAN.md`, "QUEUE 2", "QUEUE 3" and "LEFT AFTER CHAIN 2".
