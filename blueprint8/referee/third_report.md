# Third referee pass on Chapter 4, version 0.3 (2026-12-15)

A fresh AI session briefed as a hostile referee, read-only, worked in a copy of the repository and changed nothing. Its final message is transcribed here; the JSON files beside this one hold its findings and figures exactly.

**Verdict: version 0.3 FAILED** - new findings: 1 major, 3 moderate, 6 minor.

## Scores

- P1: NOT MET
- P2: NOT MET
- P3: NOT MET
- P4: NOT MET
- P5: NOT MET
- P6: MET

## The second pass's 11 findings, as this pass judged them

1. ANSWERED - consistent booking; rerun 0.46 -> 6.869 W, 80/8; no solution at 0.47-0.70
2. PARTLY - three reading costs; clash with maker's overhead settled by an assumed zero-cost case
3. PARTLY - sensitivity printed but cross-scan step omitted; no-fit at 20 mJ is a model artifact; roadmap vs spec not discussed
4. ANSWERED - two loads, range, EOL stated; status then overgeneralises
5. ANSWERED - obscuration loss named
6. ANSWERED - 7% column and card
7. ANSWERED - mixed calibration disclosed
8. ANSWERED - author lists verified externally
9. ANSWERED - EOL included said
10. PARTLY - vanschoot2023 card still calls 0.8 nm the matched requirement
11. PARTLY - ledger V9 still says none in the blur grid

## New findings

1. **MAJOR.** Time model omits the 26 mm cross-scan step at 8g (36.4 ms > 13.8-19.5 ms reversal); with it the fit gives 4.98 W (4.26-5.75), 220 wph at 20 mJ fits (4.89 W), design ceilings 4.09/4.59/9.90 W; chain/patent sources and heat load rise 30-45%; step requirement unused (bears on P2,P3)
2. **MODERATE.** Wavefront 'exceeds 0.30 nm in every case' computed at 0.84 s only; lower load gives 0.242/0.245 nm at the faster cases; allowance 0.30 is Chapter 2's while chapter's optics use 0.21 nm (bears on P2,P3)
3. **MODERATE.** Headline zero-cost-readings case justified by 'as the maker's machine suggests', an unsupported inference; readings sized against a target 29% tighter than the maker's (bears on P2,P3)
4. **MINOR.** imec2024 cited for the 8 nm print (card says 10/16 nm lines); 175 wph attributed to product page which shows no number (bears on P3)
5. **MINOR.** vanschoot2023 card and ledger V9 out of date (bears on P3)
6. **MINOR.** Mask-height factor 0.779 applied across the scan where 4x reduction gives 1.558 (bears on P2)
7. **MINOR.** Design point sits at a feasibility cliff (no solution at 0.47); unstated (bears on P3,P6)
8. **MODERATE.** Running-average reading scheme and its slow-frame condition not explained; dose package has no number (bears on P4,P6)
9. **MINOR.** 26 mm slit, 1 mm strip, lot of 25, 0.316 nm not stated; 0.48 nm and 0.35 share hold only at 0.84 s; 'OR one reading' omits readings before a lot (bears on P3,P6)
10. **MINOR.** Page lead: 'answers every finding' and 'calibrated on the maker's machine' stated flatly (bears on P5)

## Figures

| Figure | Referee | Document |
|---|---|---|
| wafer_W | 3.512 | 3.51 |
| overhead_s | 3.0 | 3.0 |
| ceiling_eol_inside_W | 3.09 | 3.09 |
| ceiling_eol_016_W | 3.4 | 3.39 |
| ceiling_eol_084_W | 6.869 | 6.87 |
| source_share_084_W | 1338 | 1338 |
| readings_084 | 80 | 80 |
| unlike_along_nm | 0.522 | 0.522 |
| wafer_W_with_step | 4.98 | 3.51 |
| fit_220_at_20mJ_with_step_W | 4.89 | None |
| wavefront_lower_inside_nm | 0.242 | None |
| wavefront_lower_016_nm | 0.245 | None |
| wavefront_084_nm | 0.352 | 0.35 |
| mask_height_across_factor | 1.558 | 0.779 |

## Wall judgement

Not a genuine wall as a whole: P1, P4 and the image rest on unpublished data; P3 and the time, light, heat and overlay parts of P2 are work within reach.

Scratch scripts kept: third_fit_step.py (the calibration with the step), third_heat_low.py (the stand-in at the faster cases' light), third_loopq.py / third_loopq.json (the loop near the design point), third_rows.py.
