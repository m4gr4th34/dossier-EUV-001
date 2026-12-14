# The second referee pass on Chapter 3, version 0.2 (2026-12-14)

A fresh AI session acting as a hostile referee, read-only on the repository, with its own code in a scratch copy. It wrote only a
pointer file in its scratch folder, so the drafter copied the report here from its final message, unchanged in substance. Its
figures and scripts are kept beside this file (`second_figures.json`, `second_cal.py`, `second_cal.json`, `second_selfcons.json`,
`second_ov.py`, `second_lt.py`, `second_ct.py`; their paths point at the referee's scratch copy). The drafter's reruns are
`../second13.py` and `../second13.results.json`.

## A. Verdict

Version 0.2 FAILS the proposal test: P1-P5 NOT MET, P6 MET. 18 findings: 5 major, 9 moderate, 4 minor. Most figures the referee
rebuilt agree; what fails is the image result (the new bar's calibration does not support it once done consistently), the
reading and light packages (they understate their own requirement), and the consistency of the parts (heat states, ledger, cards,
the '0.575 of Chapter 2's' wording).

## B. Findings

| # | Grade | Finding | P | What would fix it |
|---|---|---|---|---|
| 1 | major | The 14 nm image pass is manufactured by the calibration, not supported by it. The bar 1.8 is calibrated on the 212 nm window at 3.35 nm blur and 5% flare, then applied at 3.0 nm blur and at 2% flare. Recalibrated with the SAME blur and flare for the anchor and the requirement (0.025 bar steps): bars reproducing 212 nm are 1.919 / 1.860 at 3.0 nm (2% / 5% flare), 1.835 / 1.772 at 3.35, 1.670 / 1.620 at 4.0, 1.410 / 1.360 at 5.0; at those bars 14 nm lines at the same blur hold 37 / 38, 18 / 14, 0 / 0, 0 / 0 nm against 80 needed - they FAIL in every consistent case. It also flips: if the anchor's chemically amplified resist is given 4 nm (inside the document's own 3-5 nm) while the requirement keeps 3 nm, 14 nm lines hold 172 nm and 13 nm lines PASS at 82 nm (5 nm: 166 nm). So both '14 nm passes at 3 nm' and '13 nm fails at every blur' hang on an unsourced choice: a metal-oxide contact-hole blur (3.35 nm) given to the anchor's chemically amplified resist. | P2, P3 | Calibrate with a stated blur for the anchor's own resist; score the requirement against 'the same resist as the anchor'; print the cases above; until then the image result is undetermined. |
| 2 | major | The second anchor contradicts the calibrated model. Smeets 2016: 13 nm lines, about 150 nm of focus, in a chemically amplified and a non-chemically-amplified resist. The calibrated model gives 0 nm there and would need a bar of about 1.33 (3.35 nm, 5%), not 1.8: the two anchors disagree by about 0.45 in bar. Ledger Y18 records the disagreement; SPEC section 3 omits it; the page dismisses it; the smeets2016 card calls it 'one of two measurements the image model is checked against' without saying the model fails it. | P3, P5 | State the disagreement in SPEC section 3 and on the page; treat the bar as undetermined between about 1.3 and 1.9. |
| 3 | major | The requirement was moved after the failure, exactly in the ways the pass needs: a widened tolerance in substance. The pass needs all three changes together: 14 nm at bar 2.0 over 80 nm gives 0 nm; at 1.8 over 100 nm, 90 < 100 (fails at 5% flare); 13 nm at 1.8 over 80 nm gives 0. The one tightening (overlay 1.1 -> 1.0 nm) falls on a budget that already fails. The author's direction delegated research, not a pass. Even on its own terms the image keeps (90 - 80) / 90 = 11.1%, NOT a fifth; SPEC's P2 line does not say so. | P2, P3 | Put the re-read to the author with finding 1's numbers as the facts against it, before building on it; score both requirements; state the image spare. |
| 4 | major | The re-zeroing reading and its light are understated by the document's own logic. The binding reading is the scale row: 0.645 nm, 2.11 times finer than the published 1.36 nm, not 1.74. At the start of a lot the scale row's reading part allotted is 0.204 nm: 45 readings before the first wafer, not 31. With 45: worst need 1.918-2.205 W, exact source 593.3 W, so 600 W; at 580 W the worst-case spare is 18.2% (not a fifth), 13.3% at the low share. And the 31 readings are sized on the published 1.36 nm sensor the same package says is too coarse; a sensor meeting its own 0.645 nm needs only 10 readings. | P2, P3 | Size the readings before a lot on the binding row and on the sensor the package requires; re-size the source. |
| 5 | major | No designs, and tests that cannot run. None of 16 packages has a design (admitted). Of 16 tests, 10 at a wall, 4 'runnable in the drafter's judgement' with no instrument named; no mark set on simulated tests (rule vi). Several marks are not pass marks: CT-05 mixes requirement and result ('keeps 16.4%'); CT-09 'about 1.6 times Chapter 2's 14,800 W/m2'; CT-10 'no more than Chapter 2's model leaves' (no number); CT-13 'about 0.57 of what Chapter 2 allotted' (no number). CT-16 is one test for 18 rows. The 16 non-picked rows alone give 0.788 / 0.907 nm against 0.80, so the overlay allocation cannot close across the scan even with every picked row at zero (stated). | P1, P4, P2 | Every mark a number, with an instrument and a false-fail rate; one test per picked row. As in Chapter 2, part of this is a wall. |
| 6 | moderate | Two heat states in use. Overlay heat rows scaled x1.483 (version 0.1's 550 W fresh state); heaters, plates and mask use x1.564 (580 W fresh) applied to Chapter 2's END-OF-LIFE state, i.e. end-of-life mirrors at about 649 W, a state that never occurs. Consistent: fresh 59.6 W, 2.56 mW; end of life 580/415 = 1.398 -> 56.9 W, 2.64 mW (the document: 63.7 W, 2.37 mW, the conservative side). At x1.564 the overlay is 1.378 / 1.399 nm alike, 1.525 / 1.479 unlike, share 0.572, non-picked 0.790 / 0.917: small. The mask-model row still says '71% taken out' while 1.42 nm raw needs 85.9%. The wafer-pattern row is 0.287 nm while light13 states 0.300. | P3 | One heat state: the 580 W operating point, fresh and end of life. |
| 7 | moderate | 'Every row must be 0.575 of Chapter 2's' is false for the scaled rows (status, section 5 in bold, the page's '0.57 of what the 17 nm design reached'): the allotment is 0.575 of the SCALED value, 0.853 of Chapter 2's for the heat rows and 0.896 for mask height. 'Ten heat rows' (SPEC and Y20): nine are scaled. | P3, P5 | Reword to match the table and the package row. |
| 8 | moderate | Ledger Y18 swaps the two anchors' figures: for 32 nm pitch it prints 0 / 110 / 240 and 0 / 90 / 230 nm, which are the 13 nm lines' figures; the 32 nm pitch results are 110 / 310 / 320 and 30 / 300 / 320. check13 does not read ledger text, so it let this through. | P3, P5 | Correct Y18; have the checker compare ledger figures with results. |
| 9 | moderate | The anchor misread. Y18, Y19 and the mack2022 card say its resist was not stated; Mack et al. state a 30 nm chemically amplified resist and a source optimised for 32 nm pitch, and the 212 nm is a PROBABILISTIC process window (99.73% of features in spec, line-width roughness included), not a +-10% mean-width window - so '10% latitude <=> NILS 1.0' is not the criterion measured. | P3 | Re-read the source; restate the anchor. |
| 10 | moderate | '14 nm lines are the production single exposure' is an inference labelled REPORTED (Y17, semianalysis2022 card); the research notes call it an inference. SemiAnalysis gives N5's 28 nm M0 pitch but not that it is a single EUV exposure, and lists contacts among N3's double-exposed layers (left out). imec's 2021 28 nm pitch result was billed as the tool's 'extreme limits'. | P3 | Move the inference to an OPEN-UNVERIFIED row; correct the card. |
| 11 | moderate | Contacts 'pass with every allowance', but contacts() applies no lens error and no jitter, a thin mask, a fixed 3 nm blur and bar 2.0 at +-50 nm (not the lines' 1.8 over 80 nm). 36 nm pitch at +-50 nm: 2.257 / 2.181 / 2.024 at 3.0 / 3.35 / 4.0 nm blur. First finding 15, repeated. | P3 | Apply the allowances or drop 'every allowance'. |
| 12 | moderate | Stale cards: fomenkov2019 'no source of 550 W' (now 580); smeets2022 'this chapter's overlay requirement, 1.1 nm' (one table is now 1.0); asml3400c 'where this chapter's 13 nm line width comes from' (now 14); smeets2016 (finding 2). | P5 | Regenerate the cards from version 0.2. |
| 13 | moderate | The checker is still true by construction: no hash of Chapter 2's imported modules or results; no reading of ledger text (finding 8 got through). First finding 13 not answered. | P3 | Add both. |
| 14 | moderate | Requirements without a budget: matched overlay 1.1 nm has no allocation; focus, line width and lens-error movement are not computed; dose 0.35% is Chapter 2's; tables at Chapter 2's 30 mm arc and 0.370 m/s, not 26 mm and 0.386 m/s. Stated, but P2 cannot be scored. | P2 | Compute them, or name them open with numbers. |
| 15 | minor | The model's '320 nm' at NILS 1.0 is the focus grid's ceiling (+-160 nm): a lower bound. | P3 | Say 'at least 320'. |
| 16 | minor | Section 4 of version 0.2 does not list the eight light factors in words (rule iv); it points to version 0.1. The product 0.5188% is right and each factor is counted once. | P3 | List them. |
| 17 | minor | The pass sits inside the calibration's own uncertainty: at 3.0 nm and 5% flare a bar 0.025 higher (1.825) gives 70 nm and fails; the calibration's tolerance (+-20 nm on 212) and the 2% / 5% flare choice move the bar by 0.03-0.07. | P2 | Report the sensitivity. |
| 18 | minor | The title '13 nm-class' sits beside a model in which 13 nm lines fail. | P6 | A note under the title. |

## C. The first referee's 15 findings

1 PARTLY (heat rows at v0.1's x1.483, not the x1.564 the other packages use; mask-model and wafer-pattern rows still disagree).
2 PARTLY (mask height x1.558; 17 nm-named rows and the pair's fixed term stay Chapter 2's stand-ins). 3 ANSWERED (80 nm, decided by
the drafter, not ruled by the author). 4 PARTLY (steady state stated, readings counted in light; but the binding scale row needs 45
readings and 600 W, gap 2.11x; Y16 is its own row). 5 PARTLY (CT-03 reclassed, a 16th test; marks not simulated, no instruments).
6 ANSWERED for dose; heat still mixes states. 7 ANSWERED (1.0 nm). 8 PARTLY (leaf state, wrong ratio; inverse scaling unchecked).
9 PARTLY (1000 seeds with 100 ppm, but at Chapter 2's speed and arc; dose still Chapter 2's). 10 ANSWERED (16.4%). 11 ANSWERED (bias
share 0.452). 12 PARTLY (three cards corrected, four stale or overstated; tests stated as fractions of Chapter 2's). 13 NOT
ANSWERED. 14 ANSWERED. 15 PARTLY (contacts still without lens error and jitter).

## D. Wall judgement

Not a genuine wall as a whole. Findings 1-4 and 6-17 are work within reach with the models and sources in hand (a consistent
calibration; re-reading Mack, already in hand; re-sizing readings and source; one heat state; ledger and cards; hashes in the
checker; allowances on the contacts). P1 and P4 (finding 5) rest, as in Chapter 2, on what nobody publishes (a 0.33 design, sensor
and clamp repeatability, the source's dose loop). The calibrated blur of the anchor's chemically amplified resist may also be
unpublished, which would make the image result undetermined rather than a pass.

## E. Rebuilt and agreeing; not rebuilt

Agreeing: image (anchor at 1.8 = 200 nm; 14 nm lines 90 / 120 / 60 / 0 nm; in-focus 1.895 / 1.955 / 1.849 / 1.792; 13 nm 0
everywhere); overlay (alike 1.377 / 1.391, unlike 1.516 / 1.471, share 0.5749, non-picked 0.788 / 0.907, reading 0.247 nm, 31
readings, 0.782 nm, 1.74x, scale row 0.645 against 0.644); pair (bias share 0.4524, whole pair 1.186 nm); light (share 0.5188%, need
1.763-1.949 and 1.906-2.126 W, ceiling 2.658 W, source 572.2 W -> 580, ceilings 2.694 / 3.009 W, spare 21.1-29.2%, low share 16.4%,
speeds 0.386 / 0.345 m/s, window 2.59 ms / 130 pulses, laser 49.9 kW); contacts 2.26 / 2.36. Not rebuilt: Chapter 2's models (mask
solver, stage simulations, heat models, ray trace), the leaf heater figures, the two-beam NILS 1.0016 (algebra accepted), the Table
14 trace.

## G. What may not be said

- That the production pair 'passes the image bar at a 3 nm blur' as a calibrated result (it passes only when the bar is calibrated
  at 3.35 nm and applied at 3.0; with the anchor's resist, 14 nm lines hold 14-38 nm against 80).
- That 13 nm lines 'fail at every blur reported', or that 'the resist is the binding part' (it depends on the anchor's blur).
- That the image model was 'checked against two measurements' (it fails the 2016 one).
- That the anchor's resist was not stated (Mack et al. state a chemically amplified resist and a probabilistic window).
- That the image keeps a fifth (11.1% at best on the document's own figures).
- That the re-read requirement only tightened overlay (it eased lines, bar and focus, all three needed for the pass).
- That one reading must be 1.74x finer than published, or that 31 readings and 580 W keep a fifth (2.11x, 45 readings, about
  600 W; 18.2% at 580 W).
- 'Every row must be 0.575 of Chapter 2's' or '0.57 of what the 17 nm design reached'.
- 'Ten heat rows'.
- That the heat figures (63.7 W, 2.37 mW) describe one operating state.
- That the contacts pass 'with every allowance'.
- That 28 nm pitch is the reported production single-exposure floor (an inference).
- Any figure from ledger Y18 as written.
- That the checker guards anything but text against results.
