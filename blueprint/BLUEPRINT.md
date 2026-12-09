# Blueprint v0.3 — first rung: a full-field EUV scanner for 17 nm lines

**Status: NOT A BLUEPRINT.** This is the consolidated state of a design study
drafted by an AI system from public sources and its own calculations. The author
has not reviewed it. It is this dossier's own reference design; nothing here is
ASML's budget or ASML's design. Every number carries the label of its row in
`claim_ledger.csv`; most are OPEN-UNVERIFIED. Four hostile-referee passes have
been run on it. The third (2026-12-09) withdrew several conclusions of v0.1; the
fourth (2026-12-09, 14 findings, 5 major) withdrew three conclusions of v0.2 - one
of them a "wall" that turned out not to be one - and lowered two more scores.
No criterion below passes. The self-scheduled work that produced this document
has ended; what remains is listed at the bottom.

A system blueprint specifies what each part must do and how to prove that it
does. It does not contain suppliers' shop recipes (how a mirror is polished or
coated); this document stops at specification and acceptance test, by design.
Out of scope altogether: software, reliability, cost, the factory.

## The acceptance test

| # | Criterion | State 2026-12-09 |
|---|---|---|
| A1 | Every subsystem has a stated design with numbers | PARTLY — illuminator in outline only; source, sensors, cooling hood and mask cooling are requirements without designs |
| A2 | Imaging: a traced prescription meets its wavefront target, and a computed image of the target lines has usable contrast with the specified flare, aberration and vibration | FAIL — first clause: the published 1999 design's residual (0.16-0.39 nm) is too large over its 2 mm strip, but re-optimised for a 1 mm strip it reaches 0.04-0.10 nm, confirmed by two ray tracers (D7); that prescription is untoleranced and the narrower strip's cost in throughput is unbudgeted. Second clause NOT met: the validated mask calculation gives a steepness of 2.2-2.6 at 4 degrees (E10) with flare only — one polarisation, perfect optics, no vibration, no resist |
| A3 | Light: source-to-wafer budget closes with no unexplained factor above 1.2 | FAIL — a reflection count gives 1.2-1.8%; the throughputs imply 0.49-0.64%; a factor of 1.4-3 is unexplained (G4, H4) |
| A4 | Throughput: one model reproduces a real machine and gives the design 135 wph or more | PARTLY — two parameters fitted to two published numbers of a different machine; depends on A3 |
| A5 | Overlay: every term modelled or sourced; total within target with 20% margin | FAIL — three terms simulated (two stages at 0.19 nm, wafer heat 0.30 nm with an undesigned hood), eight allowances; 0.90 nm against 0.9, no margin; static image shifts unbudgeted (E9) |
| A6 | Every critical part has public evidence that it has been made, or nearly; every unknown is a named experiment | PARTLY — mirrors 'reported by makers', sizes unknown |
| A7 | A fresh hostile-referee pass leaves no major finding open | FAIL — fourth pass: 14 findings, 5 major; one major stays open (focus feeds overlay through pitch and the budget has no term); the corrections to the others are unreviewed |
| A8 | Each part has a specification and an acceptance test a supplier could be held to | PARTLY — stages yes; mirrors no (the best published absolute test, 0.038 nm, equals the tolerance it would have to verify); source, illuminator, sensors no |
| A9 | Focus: a budget for levelling, mask flatness and image tilt against the depth of focus | FAIL — no budget. A depth of focus for an ideal image exists (E11: 290 nm with matched poles; 150 nm with broad poles, but 90-200 nm depending on where the bar is set); it is not comparable with a machine's focus control. Wafer flatness, levelling and mask flatness unsourced; the design's aberrations, the second polarisation and resist absent |
| A10 | Line-width uniformity and dose control: a budget from source noise, slit uniformity, flare and resist | FAIL — not started |
| A11 | Heat in the mirrors, contamination and optics lifetime | FAIL — in-band power absorbed per element is counted two ways (H5: first projection mirror 3-12 W, mask 5.5-41 W, first illuminator mirror 20-83 W), and those ranges hold only if the unexplained light is lost elsewhere (155-206 W on the first illuminator mirror if it is lost there); no thermal or deformation model; contamination and lifetime not started |
| A12 | Measurement architecture: what is measured against what, how it is calibrated, with sourced disturbance spectra | FAIL — not started |

"I have a blueprint" requires every criterion to PASS for a rung. Even then it
would be a paper design: whether a machine built to it competes is a FORECAST
that belongs to the author, with a dated signpost.

## The design, subsystem by subsystem (rung 1)

| Subsystem | Design value | Ledger | Standing |
|---|---|---|---|
| Projection optics | Six mirrors, ring field, NA 0.25, 4x; first embodiment of US 6,033,079; largest mirror from a 0.72 m parent. As published: residual 0.16-0.39 nm over a 2 mm strip. Re-optimised here for a 1 mm strip (hudyma_reopt_na025_ring1mm.json): 0.04-0.10 nm | D1, D2, D7 | traced by two independent tracers; the 1 mm prescription is untoleranced and halves the strip (throughput cost unbudgeted) |
| Mirror figure and finish | figure of order 0.05 nm RMS per mirror or better (no firm number: E8's 0.04 was withdrawn); mid-scale 0.13 nm (8.5% flare); fine roughness 0.10 nm | J3-J6 | reported by two makers, sizes unknown; no test of proven absolute accuracy |
| Mirror stability | tilt 0.12 nrad, position 0.08 nm, curvature 1.1 ppb each during a scan | B5, D2, E6 | derived requirement; no model of how to meet it |
| Illuminator | collector 5 sr, about 52% reflective; field-facet mirror with tiltable facets; pupil-facet mirror; two transfer mirrors; dipole poles formed by steering | G4 | outline from patents and vendor reports; no ray trace |
| Source | tin laser-produced plasma, 250 W in band at the doorway | G1 | REPORTED by its maker |
| Light at wafer | about 0.5% of source power (1.2-1.6 W) | H4, G4 | empirical, from a real machine's throughputs; cannot be decomposed |
| Wafer stage | 20 kg fine stage; 0.24-0.31 m/s; 15-30 m/s2; 300 Hz loop at 20 kHz; feedforward 1.5 samples early; mass known to 0.01-0.1%; resonances known to 1-2% | E2, E4 | one-axis simulation; sensitivity peak 2.7 is poor |
| Mask stage | as wafer stage at 4x speed and acceleration | E4 | simulation only |
| Wafer heating | cooled plates a few mm long either side of the slit, gas at several hundred Pa or more; per-field correction to cubic terms | E5 | one-field simulation; hood not designed |
| Mask heating | must be cooled through its back; 5.5-41 W absorbed depending on pattern and on where the unexplained light is lost | H5 | not designed |
| Sensor frame | low-expansion material, temperature held to millikelvins between alignments | E9, B3 | requirement only |
| Alignment | 0.09 nm per mark; photons are not the limit | G2, E7 | process effects unmodelled |
| Vacuum | hydrogen at about 5 Pa | H1 | REPORTED practice |
| Throughput | 135-170 wafers/hour at 30-20 mJ/cm2 | H2, H4 | fitted |
| Overlay | 0.90 nm against 0.9: does not close | E9 | three simulated terms, eight allowances |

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
