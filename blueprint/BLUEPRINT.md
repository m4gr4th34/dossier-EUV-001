# Blueprint v0.1 — first rung: a full-field EUV scanner for 17 nm lines

**Status: NOT YET A BLUEPRINT.** This is the consolidated state of a design study
drafted by an AI system from public sources (patents, conference slides, vendor
pages, one licensed paper) and its own calculations. The author has not reviewed
it. It is a reference design of this dossier's own; nothing here is ASML's
budget or ASML's design. Every number carries the label of its row in
`claim_ledger.csv`; most are OPEN-CAVEATED or OPEN-UNVERIFIED.

A system blueprint specifies what each part must do and how to prove that it
does. It does not contain the suppliers' shop recipes (how a mirror is polished,
how a multilayer is deposited). Those are unpublished craft; this document
stops at specification and acceptance test for each part, by design.

## The acceptance test (when may anyone say "this is a blueprint"?)

| # | Criterion | State 2026-12-09 |
|---|---|---|
| A1 | Every subsystem has a stated design with numbers | PARTLY — illuminator in outline only (G4): no facet count, no ray trace; sensors and source specified by requirement only |
| A2 | Imaging: a traced prescription meets its wavefront target, and a computed image of the target lines has usable contrast with the specified flare, aberration and vibration | PASS at estimate level only — prescription traced (D1); double-pass mask estimate with 20% dipole poles and 8.5% flare gives steepness 2.3 (E8, E10); absorber properties assumed; no rigorous electromagnetic or resist model |
| A3 | Light: source-to-wafer budget closes with no unexplained factor above 1.2 | FAIL — 0.50-0.58% delivered (H4); a reflection count with four illuminator mirrors gives 1.2-1.8%; a factor of 1.2-2.8 is unexplained (G4). The design adopts the fitted value empirically |
| A4 | Throughput: one model reproduces a real machine and gives the design 135 wph or more | PASS as conjecture (H2, H4) |
| A5 | Overlay: every term modelled or sourced (no bare allowances); total within target with 20% margin | PARTLY — 3 simulated, 5 sized, 3 allowances that now carry hardware specifications; 0.70 nm vs 0.9 if independent (22% margin), 2.0 nm as a plain sum (E6-E9) |
| A6 | Every critical part has public evidence that it has been made (D) or nearly (N); every unknown (X) is a named experiment | PARTLY — see table; mirrors are "reported by makers" |
| A7 | A fresh hostile-referee pass leaves no major finding open | FAIL — second pass 2026-12-08: 12 open, one major (light budget) partly answered by H4 |
| A8 | Each part has a specification and an acceptance test a supplier could be held to | PARTLY — mirrors, stages yes; source, illuminator, sensors no |

"I have a blueprint" requires A1-A8 all PASS for a rung. Even then it would be a
paper design: whether a machine built to it competes is a FORECAST that belongs
to the author, with a dated signpost, not a result this document can contain.

## The design, subsystem by subsystem (rung 1)

| Subsystem | Design value | Basis (ledger) | Evidence | What would close it |
|---|---|---|---|---|
| Projection optics | Six mirrors, ring field, NA 0.25, 4x; first embodiment of US 6,033,079; largest mirror cut from a 0.72 m parent | D1, D2 | prescription traced independently; hardware of this class reported by Nikon (J1) | image simulation; tolerance run with all six degrees of freedom |
| Resolution | 17 nm lines at k1 = 0.31 | arithmetic | — | resist and mask model |
| Mirror figure / finish | 0.04 nm RMS figure per mirror (0.20 nm system) — 0.10 nm moves lines by 0.9 nm (E8); mid-scale 0.13 nm (8.5% flare); fine roughness 0.10 nm | J3-J6, E8 | reported by two makers, sizes unknown | absolute-accuracy test of an off-axis asphere at size |
| Mirror stability | tilt 0.12 nrad, position 0.08 nm, curvature 1.1 ppb each, during a scan | B5, D2, E6 | none public | mirror servo simulation with frame flexibility |
| Sensor frame | glass-ceramic class (20 ppb/K), held to 5 mK; not metal | E9, B3 | hand formula | thermal model of the frame |
| Mirror servo | 190 Hz or more, or acceleration feedforward; sensors below 5 pm/rtHz | E7 | assumed floor and mounts | sourced floor spectrum; six-axis model |
| Source | tin laser-produced plasma, 250 W in band at the doorway | S-rows, G1 | REPORTED by its maker | independent source budget; collector lifetime |
| Illuminator, collector | collector 5 sr, about 52% reflective; field-facet mirror with individually tiltable facets; pupil-facet mirror; at most one grazing mirror; dipole poles at 0.6-1.0 of the aperture formed by steering (plasma etendue fits 9 times over) | G4, E8 | architecture from patents; collector REPORTED by its maker | facet count and ray trace; a published transmission |
| Light at wafer | 1.2-1.45 W (0.50-0.58% of 250 W) | H4 | fitted to two vendor throughputs | published transmission |
| Wafer stage | 20 kg fine stage; 0.24-0.28 m/s; 15 m/s2 or more; 300 Hz loop at 20 kHz; feedforward 1.5 samples early; mass known to 0.01-0.1%; resonances known to 1-2%, none near 500 Hz | E2, E4 | one-axis simulation; architecture from Heertjes et al. 2020 | six axes, many modes, measured dynamics |
| Mask stage | as wafer stage at 4x speed and acceleration | E4 | simulation only | motor force and heat (600 N class) |
| Wafer heating | cooled plates a few mm long either side of the slit, local hydrogen near 400 Pa; per-field correction to cubic terms | E3, E5, K6 | one-field simulation; vendor reports 10x and 6x reductions | many fields, bending, real gas flow, clamp friction |
| Mask heating | about 6 W absorbed; backside gas near 60 Pa | E7, H1 | hand formula | thermal model of a clamped mask |
| Alignment | 0.09 nm per mark; photons are not the limit | G2, E7 | hand formula | model of process-induced mark asymmetry |
| Vacuum | hydrogen at about 5 Pa | H1 | REPORTED practice | contamination and transmission model |
| Throughput | 140-170 wafers/hour at 30-20 mJ/cm2 | H2, H4 | one fitted parameter | independent timing data |
| Overlay roll-up | 0.70 nm (independent; eleven terms) vs 0.9 target; 2.0 nm as a plain sum; three terms are allowances with specifications: clamp burls matched to 3.7 nm over 5 mm, mask height to 16 nm, alignment to 0.28 nm | E6, E7 | mixed | models for alignment, frame drift, clamp, mask height |

## Ranked unknowns (the drafter's ranking, H3)

1. A full set of six mirrors at size, with a test of proven absolute accuracy.
2. The illuminator and collector, and the light that goes missing (factor 1.2-2.1).
3. Five overlay terms without models; the addition rule (M5).
4. Many-field wafer heating with a real cooling hood.
5. Stage dynamics in six axes.

## Work still queued

See `expedition/BLUEPRINT_PLAN.md`, "QUEUE 2".

## Rung 2 (13-14 nm lines): what changes

Same machine, different projection optics: the recovered six-mirror NA 0.30
design of US 7,375,798 (D3, D4; traced, 0.21-0.25 nm after refocus). Only the
differences are listed. Nothing here has been through the acceptance test.

| Item | Rung 1 | Rung 2 | Basis |
|---|---|---|---|
| Lines and image steepness (thick mask, 20% poles, 8.5% flare) | 17 nm at 4 degrees: 2.3 | 14.4 nm at 9.3 degrees: 2.0; 13 nm: 1.2 (does not print well) — so this rung is a 14 nm machine | E10 |
| Line shift from 0.20 nm of wavefront error | 0.34 nm | 0.31-0.33 nm | E8 |
| Mirror tilt / position for a third of a share | 0.12 nrad / 0.08 nm | 0.18 nrad / 0.08 nm | D4, E6 |
| Angle of light on the mask | 4 degrees | 9.3 degrees (production machines: 6) | D4 |
| Mask height for one share | 16 nm | 7 nm | D4 |
| Mask shadowing and coating fall-off | baseline | about 1.5 times worse | D5 (conjecture) |
| Clearance between beams and mirrors | 7.5 mm | 9.6-10.7 mm | D2, D4 |

The steep mask angle is this rung's own risk: no rigorous mask simulation has
been done at 9.3 degrees.
