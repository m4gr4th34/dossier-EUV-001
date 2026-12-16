# Second referee pass on Chapter 4, version 0.2 (2026-12-15)

A fresh AI session briefed as a hostile referee, read-only, with web access; it worked in a copy of the repository and changed nothing. Its final message is transcribed here; the JSON files beside this one hold its findings and figures exactly. One web fetch (the Zeiss patent page) waited on a permission prompt and was not answered in time; the referee noted the contradiction from the chapter's own text instead.

**Verdict: version 0.2 FAILED** - new findings: 2 major, 6 moderate, 3 minor.

## Scores

- P1: NOT MET
- P2: NOT MET
- P3: NOT MET
- P4: NOT MET
- P5: NOT MET
- P6: MET

## The first pass's 16 findings, as this pass judged them

1. PARTLY - time model calibrated, but the new source headline repeats the same mistake through the reading model; fit ill-conditioned
2. PARTLY - one rule stated; the scale row books its heat part with and without the share; 0.182 mW falsely precise
3. ANSWERED - 8g/32g used, 4g at the wafer
4. ANSWERED - sized on 0.622 nm; other-table score inconsistent with that reading (minor)
5. ANSWERED - UNDETERMINED; bar calibration caveat missing
6. ANSWERED - unlike vs 0.498 nm, no room
7. PARTLY - watts at the wafer; obscuration loss claimed as named but not in the text
8. ANSWERED - called the dossier's inference everywhere
9. ANSWERED - 37 nm, unscaled 80 nm, focus-budget package
10. ANSWERED - before a lot and at each wafer; counts wrong per new finding 1
11. PARTLY - six-mirror stand-in scaled by wafer power; 139.5 K out of range; end of life not computed
12. ANSWERED - edges marked; 'none in the grid' means below 0.5 nm
13. ANSWERED - limits per bar
14. ANSWERED - 6 of 14 from the Status column
15. PARTLY - bisection done; its point is set by the bookkeeping error
16. ANSWERED - card explains 80 nm; leans on another chapter's ruling

## New findings

1. **MAJOR.** Scale-row heat part shrunk by the share in the overlay total but not when readings are sized; consistent booking gives 70/7 readings and a 5.753 W ceiling at q=0.12, and solutions up to at least q=0.3; 0.12, 0.182, 78/8, 6.79 W, 1322 W, 3320 W are artifacts (bears on P2,P3,P5)
2. **MAJOR.** Source headline rests on the slowest reading time (0.84 s); at 0.16 s the ceiling is 3.40 W, below the maker's 3.51 W (~662 W of source); the reading model is contradicted by the maker's 3 s overhead (bears on P2,P3,P6)
3. **MODERATE.** Calibration ill-conditioned (220 wph at 95% of the model's 231 wph ceiling); 220+-10 -> 3.21-3.89 W, C 1.8-4.2 s; scan length 17.5-25 mm -> 3.05-4.01 W; at 20 mJ/cm2 no physical fit; roadmap target mixed with a spec; dose evidence both ways not discussed; EXE:5000 cross-check (1.84 W, 4.61 s) not run (bears on P2,P3)
4. **MODERATE.** Heat scaled by wafer power on six mirrors; eight mirrors need 2.23x more light per wafer watt; +139.5 K outside the model's range; end of life not computed; 1.0 mW input rounded to 0.1 mW (bears on P2,P3)
5. **MODERATE.** Section 7 says the obscuration loss is named in section 3; it is not (bears on P3)
6. **MODERATE.** Zeiss card says >7% overall reflectivity for eight mirrors; the chain uses 0.67^8 = 4.06% (at 7%: ~1,930 W instead of 3320 W) (bears on P3)
7. **MODERATE.** Bar 1.77 calibrated on a 30 nm CAR window with a metal-oxide 3.35 nm blur, the mixing Chapter 3's referee withdrew; not disclosed (bears on P2,P3)
8. **MODERATE.** dow2013 and pmj2019 cards lack authors; pmj2019 does not say the 0.43 nm figure is from a DUV scanner (bears on P3)
9. **MINOR.** Page says end-of-life loss raises the source further, but 1322/3320 W already include it (bears on P3)
10. **MINOR.** Design reads 0.7 nm as matched but scores the other table against 0.8 nm; no two-machine case (bears on P3)
11. **MINOR.** 'none in the grid' = below 0.5 nm; 'per watt' is per light scale; the Smeets card leans on another chapter's ruling (bears on P3)

## Figures

| Figure | Referee | Document |
|---|---|---|
| wafer_W | 3.509 | 3.51 |
| overhead_s | 3.006 | 3.0 |
| model_max_wph | 231.3 | None |
| ceiling_eol_W | 6.785 | 6.785 |
| ceiling_consistent_q012_W | 5.753 | 6.785 |
| readings_before_lot_consistent_q012 | 70 | 78 |
| readings_each_wafer_consistent_q012 | 7 | 8 |
| ceiling_at_0p16s_reading_W | 3.4 | None |
| fit_220_210_W | 3.89 | - |
| fit_220_230_W | 3.21 | - |
| fit_scan_17p5_W | 3.05 | - |
| fit_scan_25_W | 4.01 | - |
| exe5000_W | 1.84 | - |
| exe5000_overhead_s | 4.61 | - |
| chain_patent_source_W | 1930 | 3320 |
| focus_spare_37_pct | 21.6 | - |

## Wall judgement

Not a genuine wall as a whole. P1 and P4 (optics, resist, heaters, instruments, error budget) and the image part of P2 turn on unpublished data. The bookkeeping error, calibration sensitivity, reading-time reality check, heat scaling to eight mirrors, and the contradictions (P3, P5, and the light/overlay/heat parts of P2) are work within reach.

Scratch scripts kept: second_cal.py (calibration sensitivity), second_lp.py and second_fixed.out (the loop with consistent booking).
