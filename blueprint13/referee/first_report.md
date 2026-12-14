# The first referee pass on Chapter 3, version 0.1 (2026-12-13)

A fresh AI session acting as a hostile referee, read-only on the repository, with its own code in a scratch folder. Its scratch
environment refused to write this report as a file, so the drafter copied it here from the referee's final message, unchanged in
substance. Its figures and scripts are kept beside this file (`first_figures.json`, `first_rebuild.py`, `first_heat2.py`,
`first_rows.py`). The drafter's reruns are `../review13.py` and `../review13.results.json`.

## Verdict

Version 0.1 FAILS the proposal test: P1-P5 NOT MET, P6 MET. 15 findings: 6 major, 7 moderate, 2 minor. Every printed figure the
referee rebuilt agrees; what fails is that the parts contradict each other.

## Findings

| # | Grade | Finding | P | What would fix it |
|---|---|---|---|---|
| 1 | major | The overlay rows are Chapter 2's rows at Chapter 2's light level, but `light13` says heat at the 13 nm ceiling is 1.483 times higher. Ten heat rows scaled by 1.483: layers alike 1.298 / 1.374 nm, common share 0.641 (not 0.655); the 16 rows that are not picked values give 0.694 / 0.891 nm, over 0.88 across the scan, so Y12(B) cannot be reached. Packages disagree: wafer pattern estimated 0.300 nm but allotted 0.127; the mask model must take out about 84% by one package, 89.7% by the overlay row. | P2, P3 | Scale every heat row to the 13 nm level before allotting; take every package from one heat state; print each gap. |
| 2 | major | One common share assumes every row shrinks with line width. The mask-height row goes as tan of the mask angle (x1.56 at 6 degrees, about 0.217 nm); with heat scaled too, the 16 non-picked rows give 0.788 / 0.906 nm. Rows named for 17 nm lines are carried unchanged. The pair's fixed difference (0.114 / 0.096 nm) is Chapter 2's for NA 0.25 mirrors, leaf poles and 54 nm contacts, yet sets the pair's share 0.620 and total 1.240-1.349 nm. | P2, P3 | Re-derive the geometric rows at 0.33 and 6 degrees with the models in hand. |
| 3 | major | The image bar's focus range is scaled to the wrong aperture: 140 nm x (0.25/0.30)^2 = 97 nm, taken as 100; at the 0.33 target the same rule gives 80 nm. At 80 nm, 13 nm lines pass with a 1.5 nm blur at every flare tried; the resist package, the ~2.20 threshold and the required mask contrasts rest on 100 nm. The stated rule misapplied, not a bar moved after a result. | P3, P2 | Put it to the author: 100 nm at any aperture, or 80 nm at 0.33. Print both until he rules. |
| 4 | major | The re-zeroing reading package: (a) 24 readings before the first wafer cover only the first wafer; from about wafer 11 the ten-wafer average gives 0.43 nm against 0.282 allotted. (b) If taken, `light13` did not count them: worst need 1.901-2.089 W, spare at 550 W 18.2%, about 562 W needed. (c) The scale row carries the same reading and needs 0.848 nm, not 0.891. (d) 1.36 nm a reading is 0.43 x sqrt(10), Chapter 2's own inference from a deep-UV mask-alignment abstract; the page and the card state it as what the source shows. | P2, P3 | One coherent requirement, steady state and start of lot, costed in light; the sqrt(10) in an OPEN-UNVERIFIED row of Chapter 3's own. |
| 5 | major | Build tests: marks not set on simulated tests (rule vi); each is just the package number. CT-15's mark cannot be measured on a machine. The 18 picked values have no individual test; the 16th package has no test. CT-03 (mask contrast at 26 nm pitch) is classed at a wall but actinic aerial-image tools exist (a search returns a 2025 Zeiss AIMS EUV press release; not read further): reading debt. CT-02 rests on two searches. CT-04 and CT-05 name no instrument. | P4 | A test or stated exemption for each allowance; marks set on simulated tests with false-fail rates; reclass CT-03; name instruments. |
| 6 | major | Two operating points: tables and page use the fresh-mirror speed 0.366 m/s; the dose window (3.05 ms, 153 pulses) is at the end-of-life speed 0.328 m/s. At 0.366 m/s it is 2.73 ms and 137 pulses. Whether scan speed or source power falls over mirror life is never stated. | P3 | One operating policy; dose at the shortest window. |
| 7 | moderate | 1.1 nm is the loosest reading the sources allow: a one-table figure can only be tighter than a matched one; the NXE:3400C's 1.4 / 1.5 ratio suggests about 1.0 nm. The 3600D pages give no overlay figure. The 1.7 nm 'on product' is a search excerpt only. That the requirement preceded any result cannot be verified from the clone (no git history). | P3 | Reword Y3; print a 1.0 nm case beside it. |
| 8 | moderate | Mirror heat scaled from a superseded Chapter 2 state (round spots, 38.1 W, 2.4 mW) rather than the leaf state (4.0 mW fresh, 3.7 mW and 40.7 W at end of life); scaled that way about 2.5-2.7 mW, not 1.62. Inverse scaling unchecked; end-of-life load ignored. | P3 | Scale from the leaf state at end of life, or run the leaf heat model. |
| 9 | moderate | 17 nm figures as 13 nm requirements: dose 0.35% is Chapter 2's line-width budget; tables on 60 seeds (Chapter 2's 1000-seed run found 60-seed figures ~15% low) and without the 100 ppm force allowance the overlay row includes; mask 0.65 and illuminator are Chapter 2's assumptions. | P2, P3 | Dose from a 13 nm line-width budget; tables on 1000 seeds with the allowance. |
| 10 | moderate | Low end of the inferred light share not printed: at 0.49% the worst case keeps 16.3%. | P2 | Print it beside every light figure. |
| 11 | moderate | The pair's fixed difference added in quadrature; as a bias at the 0.620 share the machine's part is 0.978 / 0.971 nm, over 0.88; the whole pair keeps a fifth by 0.011 nm. | P2 | Place-by-place method, or print the bias case. |
| 12 | moderate | Does not read on its own: overlay table and light chain rest on Chapter 2 ledger ids (U19, U26, G14, U16, U15, G4, G32, H5, E1, H1) with no cards. Three cards say more than their source (pmj2019, bilski2019, vankampen2016). | P3 | Self-contained summary; correct the cards. |
| 13 | moderate | '786 of 786' is true by construction; the checker does not notice changes to Chapter 2's imported modules or results and does not check ledger text against results. | P3 | Hash imports and Chapter 2's results; check ledger figures; describe the count for what it is. |
| 14 | minor | The mask-height row reads '11 nm, sourced' but carries Chapter 2's mapped 8.1 nm case, which needs a flatness map in the mask writer: no package or test here. | P3, P4 | Relabel; add the package. |
| 15 | minor | 'Impossible above 0.906' holds for a 50% binary mask in a two-beam image only; '1.34 against 1.4' quotes one direction; 130 of 170 is 76.5%, not 75%; the contacts' 2.49 is without lens error or jitter. | P3 | Reword. |

## Scores

P1 NOT MET (no package has a design; one has no test). P2 NOT MET (image fails at the bar's blur; overlay a stand-in whose non-picked
rows exceed 0.88 nm across once heat is at the 13 nm level; dose open; focus and line width not computed; light a fifth only at the
allotted share, 16.3% at the low end, lost if the 24 readings are taken). P3 NOT MET (packages contradict each other; 17 nm figures
stand in for 13 nm conclusions). P4 NOT MET (11 of 15 tests at a wall, some misclassed; 18 allowances untested; one mark not
measurable). P5 NOT MET (at least six contradictions). P6 MET.

## Wall judgement

Not a genuine wall as a whole. P1, P4 and the resist, dose and instrument parts of P2 rest on what nobody publishes (a 0.33
prescription, resist blur, a source's dose loop, sensor and clamp repeatability, a real machine's budget). Findings 1-4, 6 and 8-15
and CT-03's classing can be answered with models in hand or more reading; none would make P1 or P4 MET, but P3 currently fails on
work the drafter could do.

## Rebuilt and agreeing

Light (share 0.5188%, need, ceiling, 550 W, spare, speeds, laser, illuminator floor, wafers an hour); the mask-contrast formula
(0.959, 0.885, 0.828, 0.816; at 1.5 nm blur 0.787 at 5% flare against the chapter's 0.775, flare unresolved); the binary limit;
the overlay figures (Chapter 2's rows 1.293 / 1.343 and 1.394 / 1.411 nm, share 0.6554, held rows 0.685 / 0.841, reading 0.282 nm,
24 readings, 0.891 nm, unlike 0.913 / 0.924, room 0.405 / 0.379, pair share 0.620, whole pair 1.241-1.349 nm). Not rebuilt: the
image model, the table simulations, the heat models, the ray trace, the first gate's Table 14 figures.
