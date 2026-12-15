# First referee pass on Chapter 4, version 0.1 (2026-12-14)

A fresh AI session briefed as a hostile referee, read-only, with web access. Its final message is transcribed here; the JSON files beside this one hold its findings and figures exactly. It reran gate8.py in a copy of the repository and found its results file identical.

**Verdict: version 0.1 FAILED** - 4 major, 7 moderate, 5 minor.

In the referee's words, in summary: the arithmetic holds up and every printed figure checked follows from the results files and scripts; what fails is that the light and time model contradicts the maker's own machine, the heat requirement is stated as something other than what the budget uses, a cited source gives stage accelerations the ledger says were not found, and the overlay requirement is called the tighter reading when it is the looser.

## Scores

- P1: NOT MET
- P2: NOT MET
- P3: NOT MET
- P4: NOT MET
- P5: NOT MET
- P6: MET

## Findings

1. **MAJOR.** The chapter's own time and light model, applied to the maker's reported EXE:5200B (175 wph at 50 mJ/cm2), needs 11.25 W at the wafer (about 4.8 kW of source, no margin); at 1000 W it gives 94 wph. The 4690 W / 403 kW requirement is an artifact of the stand-ins (192 x 62 ms steps, 4 s exchange, 0.233% chain); no reality check is run. (bears on P2, P3)
2. **MAJOR.** The budget shrinks heat rows by 0.15 and again by the share 0.422 (0.063 per watt, rows 0.360 of Chapter 2's), but the document demands 0.15 per watt, prints 'heat rows 2.398' (no 0.15) and zones 0.70 mW by a third rule. (bears on P3, P2)
3. **MAJOR.** V1 and the notes say stage accelerations NOT FOUND, but the cited ASML '5 things' story gives wafer 8g and reticle 32g; the 640 m/s2 mask-table requirement is about twice the maker's reticle stage, and the model ties scan and step accelerations. (bears on P3)
4. **MAJOR.** Reading 0.7 nm as one-table overlay is called 'the tighter reading' but is the looser one (one-table overlay is tighter than matched); no matched-machine budget is scored. (bears on P2, P3)
5. **MODERATE.** The image verdict uses a blur and bar calibrated at 60 nm and 32 nm pitch, a combination that forbids imec's actual 8 nm print; it is undetermined, not 'fails'. Only the 8x orientation is modelled. (bears on P2)
6. **MODERATE.** Unlike layers at 0.590 nm already exceed the 0.56 nm fifth; '0.377 nm left' is computed against 0.7 nm without the fifth. (bears on P2, P3)
7. **MODERATE.** The page states the light spare 20.1-42.7% without the 15.4% at the low share; the obscuration's light loss is not counted. (bears on P2)
8. **MODERATE.** 1.36 nm is called 'published'; it is the dossier's inference (0.43 x sqrt 10), labelled OPEN-UNVERIFIED elsewhere. (bears on P3)
9. **MODERATE.** The 29 nm focus need scales a machine focus-control figure by NA^2, which eases the image test and asks an unstated 29 nm focus budget; 36 nm gives 19.4%, not a fifth. (bears on P2, P4)
10. **MODERATE.** The readings package prints two alternatives (74 readings at 1.36 nm, or one reading at 0.50 nm in a ten-average) as joint requirements; steady state is untreated. (bears on P3)
11. **MODERATE.** Heat is only scaled (x5.677, zone figure inverted and unchecked); no heat budget exists at this load. (bears on P2)
12. **MINOR.** 'Blur for a fifth 4.00 nm' and '160 nm' are grid edges printed as limits. (bears on P3)
13. **MINOR.** 'About 2 nm or less' and 'twice as sharp' overstate; at the middle bar 1.25 nm is needed. (bears on P3)
14. **MINOR.** '6 of 13 at a wall' is a hand-set flag that disagrees with the table's Status column for three packages. (bears on P3)
15. **MINOR.** The 0.15 requirement is set by a coarse grid (0.20 also has no fixed point); the stated 'heat' reason is where the iteration stopped. (bears on P3)
16. **MINOR.** The Smeets card says 80 nm 'rests on' focus-control figures under 60 and 70 nm without saying how. (bears on P3)

## Figures the referee rebuilt independently

| Figure | Referee | Document (0 = not computed) |
|---|---|---|
| focus_need_nm | 28.8 | 29 |
| focus_fifth_spare_percent_at_36nm | 19.4 | 20 |
| steepness_in_focus_3p35 | 0.92 | 0.91 |
| needed_worst_high_W | 7.67 | 7.656 |
| chain_percent | 0.2329 | 0.2329 |
| ceiling_fresh_W | 10.923 | 10.923 |
| low_share_spare_percent | 15.4 | 15.4 |
| laser_kW | 403.3 | 403.3 |
| mask_accel_m_s2_vs_maker_32g | 314 | 640 |
| step_s | 0.0621 | 0.0621 |
| mask_height_factor | 0.779 | 0.779 |
| readings_gap | 2.72 | 2.72 |
| fixed_term_room_nm_vs_fifth | 0.0 | 0.377 |
| heat_rows_of_chapter2 | 0.36 | 2.398 |
| heat_per_watt_required | 0.063 | 0.15 |
| model_wafer_W_for_maker_175wph | 11.25 | 0 |
| model_wph_at_1000W | 93.7 | 0 |

## Wall judgement

Not a genuine wall as a whole: findings 1-4 and 6-10 are work within reach (calibrate the time and light model against the maker's throughput figures, fix the heat bookkeeping, read the article already cited, state the overlay reading honestly and score a matched case, apply the fifth to the pair). P1 and P4 rest on what nobody publishes (optics, resist, heaters, the makers' instruments), as in Chapters 2 and 3; resolving the findings would not change those two scores.

Scratch scripts kept: first_t1.py (throughput reality check), first_t2.py and first_q15.out / first_q20.out (one step of the loop at heat factors 0.15 and 0.20).
