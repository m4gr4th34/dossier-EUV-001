# Eleventh referee pass: version 1.6 of the 17 nm candidate

Date: 2026-12-11. Reviewer: a fresh AI session with its own code, read-only on the repository.
Document reviewed: `blueprint/BLUEPRINT.md` before `## History` (513 lines), with `blueprint/BUILD_TESTS.md`,
`claim_ledger.csv`, the scripts and results under `blueprint/`, and the four research notes of 2026-12-10 and 2026-12-11.
My code and its outputs are in `/tmp/ref11/` (see its README); every rebuilt figure is in `/tmp/b/r14/referee_figures.json`.

## Verdict

**P1 NOT MET. P2 NOT MET. P3 NOT MET. P4 NOT MET. P5 NOT MET. P6 MET.**
Version 1.6 is a candidate. It is not a proposed blueprint, and the words "I think I have a blueprint" may not be said.

20 findings: 7 major, 10 moderate, 3 minor.

It is the most honest version I was given to read. Its arithmetic is right almost everywhere I rebuilt it, it calls no
budget closed, and its own column of the proposal table claims nothing met. What fails is not candour. Four of the
figures it leans on do not survive a check against what is on file in the same repository: the light budget, the gap
at the per-wafer reading, the pass mark for the wafer table, and the pair of layers once its conditions are taken
together.

### The six conditions

| # | Score | Reasons |
|---|---|---|
| P1 Complete | **NOT MET** | None of the twelve things the claim rests on has a design a builder could start from; the document says so itself. The two "first designs by hand" are each one term of a tolerance calculation (finding 6). By my count at least 26 of the 36 build tests cannot be run with anything on file, not 24 (finding 7). |
| P2 Closes on paper | **NOT MET** | Dose has no budget. Light keeps its fifth only if the illuminator's 66% covers two losses at once; on the dossier's own five factors and its own reading of the maker's slides it passes 46-48%, below the 52.6% floor (finding 2). The pair of layers a chip uses keeps a fifth only under a requirement the drafter moved after two failures, by 0.021 nm at the upper end, and loses it when two of its own conditions sit at their stated limits together (findings 3, 4). Layers printed alike keep a fifth only through a reading whose one published figure, read as the ledger quotes it, puts them outside 1.4 nm (finding 1). |
| P3 One set of numbers | **NOT MET** | 19 contradictions between the claim, the sheets, the build tests and the ledger (finding 8). A figure that could have been checked against an independent answer was not: the wafer table's one-exposure error is 0.111 nm on 30 seeds and 0.127-0.134 nm on 60 to 240 (finding 5). Seven ledger labels are not true as a whole (finding 14). |
| P4 Feedback hooks | **NOT MET** | Two thirds of the hooks cannot be pulled, by the document's own count. The one family of marks rewritten for this version to carry a stated false-fail rate fails a conforming machine nine times in ten, not one in twenty (finding 5). BT-35's mark is below the accuracy of the instrument it names; BT-30 says the pair "then meets" a mark that its own pass conditions do not deliver (finding 7). |
| P5 No contradiction; majors only as named tests | **NOT MET** | Contradictions found (finding 8). Of the seven major findings, none is a named build test. |
| P6 Limits | **MET** | Stated at length and plainly: not the maker's design, a specification and tests only, twelve things not claimed, the competing forecast left to the author. To add: the seven conditions of the pair are necessary and were never shown sufficient together; the 0.43 nm is, in the words quoted, what is left after ten wafers are averaged; masks of a critical pair are scrap when the machine's optics are re-aligned or its heat state changes. |

## What I rebuilt and found to AGREE

All with my own code from the printed rows and constants, unless said.

| What | Mine | Theirs |
|---|---|---|
| 34 overlay rows, layers alike, along / across (2 million draws) | 0.919 / 0.782 nm (second seed 0.917 / 0.781) | 0.917 / 0.782 |
| The same, unlike layers (needs three unlike rows the document does not print; I took them from a run of the drafter's functions on a copy) | 1.057 / 0.892 | 1.056 / 0.890 |
| Image re-zeroed once a lot | 1.296 | 1.300 |
| Tables' row doubled; and once a lot | 1.150 / 0.857; 1.480 | 1.148 / 0.856; 1.482 |
| Reading at 0.43 nm, as the drafter changed the rows | 1.103 / 0.988 | 1.098 / 0.988 |
| Reading at 1.36 nm | 2.132 / 2.074 | 2.130 / 2.075 |
| Other wafer table | 0.971 / 0.843 | 0.970 / 0.843 |
| Pair of layers, along, A to E | 2.024-2.457; 1.908-2.158; 1.732-1.972; 1.448-1.580; 1.416-1.518 | 2.026-2.460; 1.907-2.162; 1.732-1.974; 1.449-1.579; 1.416-1.518 |
| Pair, across, B, D, E | 1.939-2.197; 1.285-1.420; 1.260-1.363 | 1.943-2.193; 1.284-1.418; 1.260-1.363 |
| Spare under 2.0 and 1.9 nm for each | as printed, within 0.2 points | |
| Scan length | 36.963 mm | 36.96 |
| Watts for 130 wafers an hour at 20 mJ/cm2 | 1.336-1.405; 1.452-1.534 with a slot idling | the same |
| Wafers an hour at 1.30 W; at 1.924 W | 125.2-128.2 (120.6-123.4); 149.1-153.4 (142.5-146.5) | the same |
| Margins, (ceiling - needed) / ceiling | +20.3 to +24.5%; +27.0 to +30.6% | the same |
| End of life: 0.99^11; ceiling; margin with 370 W; source | 0.8953; 1.723 W; +10.9 to +15.7%; 413.3 W, rounded 415 | 0.8953; 1.723; +11.0 to +15.7%; 415 |
| Drive laser; illuminator floor; pellicle | 35.7 kW; 52.6%; 1.325 W | the same |
| A layer at 30 / 50 mJ/cm2 at the ceiling | 124.4-127.4 / 93.4-95.1 | the same |
| Wavefront sum; room inside the fifth | 0.2368 nm; 0.0032 nm | the same |
| Dose: pulses, window, what the source may take, at 0.2% and 0.5%, raw pulses at 3% | 135.1; 2.70 ms; 0.346%; 0.283% and 0.539%; 0.774% | 135; 2.7; 0.35; 0.283 and 0.539; 0.78 |
| Cooling under the first mirror | 10.84 W; 5.76 l/min; rise 27.0 mK; Reynolds number 1527 (3053 in 8 channels) | 10.8; 5.8; 27; 1527 (3053) |
| Fine stage | 83.2 ppm; magnets 0.083 K and 0.286 K | 83 ppm; 0.08 and 0.29 K |
| Table yaw, tilt, frame scale | 0.0067-0.0068; 0.0354; 0.0024 nm | 0.0067; 0.035; 0.0024 |
| Isolation, 0.5 Hz corner, damping Q 3 / 5 / 10; 1.5 Hz corner | 634 / 723 / 947 Hz; 1393 Hz | 947 (634); 1393 |
| Particle test | 96.8% and 7.0% | the same |
| The two tables between two layers, with drift (the drafter's function on a copy, 30 / 60 / 120 / 240 seeds) | 0.389 / 0.386 / 0.395 / 0.398 nm | 0.397 |
| The checker on single changes | 77 of 77 in the current part of BLUEPRINT.md; 16 of 16 in BUILD_TESTS.md | 302 of 302; 72 of 72 |

Not rebuilt: the heat models, the image models, the fixed term between the two pole settings on the mirror maps, the
ray trace. I took their outputs as printed.

## Findings

### Major

**1. The gap at the per-wafer reading is eight times, not two and a half, on the words the ledger itself quotes; with
that figure layers printed alike are outside 1.4 nm and the pair is outside 2.0 nm.** The claim says the one published
figure "is some two and a half times too coarse for the pair of layers, and may be ten wafers' average". Ledger row U26
and the research note quote the abstract as "the reproducibility of the reticle alignment of the scanner (~0.43-nm
after 10 wafers averaging)". The work-package table in the same document says plainly "averaged over ten wafers". If
0.43 nm is what ten wafers leave, one reading is 1.36 nm: 8.1 times the 0.167 nm the pair needs and 30 times the
0.045 nm the budget carries. Then layers alike are 2.13 nm (the document prints this) and the pair is 2.54-2.66 nm
along the scan (the document does not print this). Without the reading at every wafer, layers alike are 1.300 nm,
+7.1%. So on what is on file the headline +34.5% is supported neither with the reading nor without it. Two more
things make it worse. (a) The same sensor also reads the scale across the scan, and that row keeps a sensor of
0.035 nm while the reading row is set to 0.43 nm; with both changed, layers alike across the scan are 1.158 nm
(+17.3%, no fifth) where the document prints 0.988 nm (+29.4%). (b) The alignment sensor reads the plate's mark at
every wafer at a picked 0.05 nm. The only figure on file for that sensor is 1.0 nm a mark, on weak wafer marks; a
clean mark on a plate will read better, and nothing read says how much. At 1.0 nm a reading layers alike are
1.686 nm, outside, and sixteen readings must be averaged to get back to +29.8% (the pair then keeps +18.5 to
+25.0%). I did not read the abstract myself (I confirmed only the paper's title, authors and venue), so this
rests on the drafter's own quotation.
*What would answer it:* a budget in which the reading is carried at 1.36 nm a reading with the number of readings
averaged and their time counted against throughput (66 readings at three places is about 14 s a wafer: 97 wafers an
hour at the ceiling); or a design that does not need the reading below about 0.4 nm.

**2. The light budget spends the illuminator's 66% twice.** Ledger row G16 reaches 66% from five factors: "all light
steered into the two poles 1.00; facet fill 0.90; light inside the strip 0.88; evening-out blades 0.95; openings and
shadows 0.95; product 0.715". The section on walls says the same 66% is where "a factor of 1.4-3 between a reflection
count and what real machines deliver" is allocated. Version 1.6 now calls the 66% "SOURCED BY INFERENCE": the maker's
newer illuminator is free of loss down to a pupil fill of 20%, this design fills 13.3% and 12.9%, and "switching off
in proportion gives 67% and 65%". That reading removes the first factor of G16 (steering 1.00 becomes 0.665 and
0.645). The other four factors do not go away. On the dossier's own figures the illuminator then passes 0.715 x 0.665
= 47.5% for lines and 46.1% for contacts, below the 52.6% floor. The ceiling at the wafer falls from 1.924 W to
1.34-1.39 W, against 1.452-1.534 W needed in the worst listed case and 1.336-1.405 W when lots fall well. Set against
the share a real machine's throughputs imply (0.49-0.64%, row H4), the pole-fill loss leaves 0.32-0.43%, which is
1.17-1.58 W with all of a 415 W source at the end of the mirrors' life. So "+20.3% to +24.5% in the worst listed
case" does not hold, and the rating of 130 wafers an hour is not shown at any listed case. There is a second, smaller
doubt: the 10.5% for the mirrors' life takes "1% of reflectivity" as relative. If it is one point of reflectivity (67
to 66), the factor is 0.847, the source would be 437 W, and 415 W keeps +16.1 to +20.6%. The note read does not say
which.
*What would answer it:* a ray-traced facet illuminator for both pole settings (the dossier has a tracer), or poles
that fill 20% with the image recomputed; then the ceiling and the source re-derived once.

**3. The pair of layers a chip uses keeps its fifth under one requirement only, by 0.021 nm, and not when its own
conditions are taken together.** Under 2.0 nm, case D is 1.449-1.579 nm against a mark of 1.600. (a) Conditions (2)
and (5) are stated as limits, "1.19 nm or better" and "0.167 nm or better". Each limit was computed with the other at
its nominal value (`packages17.py`). With both at their limits the pair is 1.493-1.623 nm: +18.8% at the upper end.
The sentence "only if every one of the following holds" lists conditions that are each necessary and are not
sufficient together. (b) The fifth is lost at the upper end when the 17 picked rows are 1.2% larger; at 5% larger the
pair is 1.474-1.605 nm. (c) With slow states that cycle between their limits, as a temperature under control does,
1.528-1.658 nm (+17.1%). (d) With a slow state covering half of its lot bound inside one wafer and not a fifth,
1.535-1.665 nm (+16.8%). (e) With the fixed term between the two settings counted as what it is for one machine, a
bias at a field point, 1.694-1.904 nm (+4.8% to +15.3%); the drafter already counts the calibration error that way.
(f) Under 1.9 nm, +16.9%. (g) Under the 1.4 nm the pair was first scored against, no case.
*What would answer it:* one joint budget with every condition at its limit; the fixed term stated for one machine (a
bias, at the ninetieth percentile of machines, as BT-06 already does for lines); and the author's ruling on the
requirement (finding 4).

**4. Ruling U13 is a change of test after a failure, made by the party under test, and its figure is sourced as a
number and not as a scope.** The pair was scored against 1.4 nm in versions 1.4 and 1.5 and failed; then against
2.5 nm, struck as a widened tolerance; now against 2.0 nm. The 2.0 nm is the maker's matched-machine figure. What was
read of the maker's test (U17) says it is mark to mark, on a test mask, read by the machine's own alignment sensor.
The maker's product page, which I read, gives "a dedicated chuck overlay of 1.4 nm and a matched-machine overlay of
2 nm" and "measured over the whole field and over the whole wafer", and says nothing of masks, illumination settings
or device patterns. So neither of the maker's figures contains a term for two masks, two pole settings or the
distance from mark to device, and neither can be the source of a requirement on a quantity made of those terms. In
fairness: this ruling is tighter than the one it replaces, the number came from the tenth referee, the quantity it is
applied to is charged more than the maker's test holds, and the document says all of this in "The guard". I do not
call it dishonest. I do say it cannot count toward P2 until the author rules. U17 helps the scope of U9 (alike means
marks printed twice) and hurts U13 (it removes the basis for reading 2.0 nm as covering unlike layers).
*What I would hold the pair to, until a sourced split of on-product overlay is read:* two tests, both printed. The
machine's part (changing errors between unlike layers and the residual fixed term, no masks, no calibration offset)
against the one-machine 1.4 nm with a fifth: 1.093-1.126 nm for D (+19.6% to +21.9%, not a fifth throughout),
1.058-1.061 nm for E (+24.2%). The whole pair against 2.0 nm with 1.9 beside it, as now. The only figures on file
about the quantity itself are on-product (3.5 nm, one trade report), and the dossier models no process, so no share
can be derived from them.

**5. The pass marks "a machine behaving as the model fails one time in twenty" are false under the model itself.**
BT-10: "no more than 0.118 nm along the scan (the model expects 0.111 nm ...)". The 0.111 nm is the mean plus three
standard deviations of a skewed statistic (the largest error of an exposure) estimated from 30 seeds. The drafter's
own function, run on a copy with more seeds, gives 0.127 nm (60), 0.134 (120), 0.129 (240); 200 exposures drawn my
way give 0.133 (median 0.078, skewness 1.35). Resampling 40-exposure tests from those 200, a machine behaving exactly
as the model fails the 0.118 nm mark in 91% of tests. Of eight tests whose 40 exposures share one calibration, as one
lot would, five fail. Even a mark rebuilt by the drafter's formula from the 200 exposures (0.144 nm) is failed in 13%
of tests, because the normal approximation understates the scatter of a skewed statistic. The design-point row "One
exposure, wafer table ... 0.111 ... nm" is low by about a fifth. The two-layer row of the overlay budget is not
affected: 0.386-0.398 nm against 0.397. The ninth referee found the same defect (22% and 34%); chain 9 run 6 reported
it repaired.
*What would answer it:* at least 200 seeds; marks set by resampling the model's own exposures, with the false-fail
rate measured and not approximated; the test's exposures drawn as the test would draw them (one calibration a lot).

**6. P1: nothing the claim rests on has a design, and the two "first designs by hand" are not designs.** The document
counts 10 of 12 without a design. I count 12 of 12, and it agrees in one place ("None of the twelve is a design a
builder could start from"). *Cooling:* the arithmetic is right (10.8 W, 5.8 l/min, 27 mK, Reynolds number 1527). It
is one heat balance. It leaves out the temperature drop from glass to water, which in laminar flow in a 5 mm channel
is about 0.17 K (flow still developing thermally, as it is over metres at this Reynolds number) to 0.5 K (developed),
for channels I took as 0.2 m long: three to nine times the 54 mK trim, and it moves with flow and load; the split of
flow among 16 parallel channels; that at 22 C the Reynolds number is about 1600, and bends and inlets trip flow below
2,000; and the print-through at the ceiling's flux. *Fine stage:* 83 ppm is right for a force that falls as the square of the distance from centre.
It is one term. Any stiffness between the coarse and the fine stage (cables, hoses, a gravity compensator) of
5,000 N/m uses all of the 100 ppm over the same 8 micrometres, and ledger row B2 itself prices 0.02 N of stray force
at 0.28-0.9 nm. If the force falls linearly from centre the figure is 400 ppm. The magnets' 0.08 K sits beside coils
that carry the scan's force. *"Sourced" packages overstated:* the illuminator (finding 2); the instrument for device
patterns (one abstract, "under 0.4 nm", on other patterns, with nothing on absolute accuracy between unlike patterns);
contamination (two reported numbers taken as requirements, with the ambiguity of finding 2). Subsystems outside the
twelve also have a requirement and no design: the wafer exchange in 4 s, the alignment sensor, the level sensor, the
plates 17-33 K colder than the wafer at 400 Pa a tenth of a millimetre above it (the gas load on optics at 5 Pa is
"a mark proposed here, not computed").

**7. P4: the hooks cannot be pulled, and three marks are wrong as written.** 24 of 36 tests stop at a metrology wall,
by the document's count. Add at least two. BT-35 asks that a mirror lose "no more than a tenth of that [1%] in the
first 3,000 hours" and names "a reflectometer at wavelength good to about 0.2% of reflectivity": the mark is half
the instrument's accuracy. BT-36 is classed ordinary, but its own text says the print-through mark "meets the wall of
BT-03", and its 0.03 nm of image motion needs the image sensor of BT-26. BT-30 ends "The pair then meets BT-21's mark
of 1.6 nm in both directions": its pass conditions bound the fixed term and the masks only, and the pair also needs
changing errors of 1.056 nm that BT-30 does not test. BT-10's mark is finding 5. BT-21's marks (1.12 and 1.6 nm) need
overlay read to 0.1 nm where the best figure on file is 0.3 nm on dedicated marks: the test that would confirm the
claim is itself behind a wall.

### Moderate

**8. Nineteen contradictions between the claim, the sheets, the build tests and the ledger.** Listed with both
quotations in the table below. The largest: the source's acceptance test is still "8 hours at 360 W" against a
requirement of 415 W; the mask writer is "1.0 nm" in the sheet and BT-30 and "1.19 nm or better" in the claim; the
per-wafer sensor is 0.035, 0.04, 0.045, 0.05 and 0.167 nm in five places; zone light is 0.45% in the claim and 0.7%
in the wall and BT-27's instrument; BT-01 and BT-04 still call a source reserve "this budget's only margin" where
the claim says "there is no separate reserve"; BT-06 and BT-29 score against 1.18 nm and "the strict target", which
the requirement says nothing is scored against.

**9. The fixed term between the two pole settings cannot carry the weight put on it.** It comes from a thin-mask
image model on mirror maps drawn from two assumed polishing spectra, at a mirror figure of 0.04 nm that no test on
file can verify (the wall "figure": 0.20 nm absolute against 0.012 nm needed). It scales with that figure. "3 sigma"
is three times a root mean square pooled over 40-60 machines and 33 field points; the claim is for one machine, for
which the profile is fixed, and BT-06 already shows the spread between machines for lines (median 0.17-0.18 nm, one
machine in ten above 0.28). No rigorous two-dimensional mask calculation exists, so mask-topography shifts of contacts
under four poles, and their slide with focus along the scan, are absent (the thin-mask model "expects none").
Nothing shows the profile holds over time: it depends on mirror figure in the hot state, and the masks carry it.

**10. Two judgements of the budget, refused, take the pair's fifth; one takes layers alike to the edge.** Judgement
6 (slow states spread evenly): cycling, layers alike 0.979 nm (+30.1%), pair 1.528-1.658 nm; at their limits, layers
alike 1.116 nm (+20.3%), pair 1.716-1.842 nm. Judgement 5 (a fifth of the lot bound inside a wafer, a picked value):
half, 1.022 nm and pair 1.535-1.665 nm; whole, 1.287 nm (+8.0%) and pair 1.770-1.895 nm. Judgement 4 (mask model
error of one sign): either sign, 1.007 nm. Judgement 2 (the wafer's heating pattern cancels): half not repeating,
0.935 nm. Judgements 7 to 10 are finding 3, 9 and 12.

**11. "Generated from results" carries stale or wrong inputs the checker cannot see.** (a) The cooling plates' "2.1%"
is called computed. It was derived at 0.30 m/s as the mismatch that keeps one exposure inside 0.20 nm; at the ceiling
the matched pattern alone is 0.202 nm and `light17.py`'s own derivation returns 0.0%. (b) The new row "the frame's
scale across the wafer between alignments" multiplies the frame's expansion by 0.8 mK, which is the bound on
temperature differences; a scale change follows the mean temperature, bounded at 15 mK in the same sheet: 0.045 nm,
not 0.0024. (c) The focus budget is printed under "at the ceiling" with rows unchanged since version 1.2 (`budgets17.py`:
"Mask height (11 nm at the mask)", "Heat" 15 nm at the old load). (d) The mask-height row at 0.140 nm against its own
0.136 (the drafter's catch). (e) Zone light computed for 0.69% against a requirement of 0.45% (stated). (f) The
lot-by-lot figures "computed at the state of run 2". (g) The one-exposure table figures on 30 seeds (finding 5). (h)
At the edge of the wafer the alignment model gives 0.289 nm, not the 0.224 nm carried: 0.953 nm for layers alike.
(i) The mask's non-correctable flatness (0.31 and 0.29 nm at the wafer in the source) is halved to a bound of 8.1 nm
with no statement of what statistic the source's figures are.

**12. The seven conditions describe a way of working no one has shown.** Measuring lines against contacts on device
patterns after etch at 17 places in two directions needs line ends for the direction along the lines; an absolute
distance between unlike patterns at different depths, where beam tilt times depth and edge-profile asymmetry are
errors of the same size as the 0.3-0.4 nm allowed; and an etch whose own placement signature across the field is
stable, since it is written into the mask with the rest. The correction costs a mask re-write for each machine, pair
of settings and pair of masks, after wafers have been printed, etched and measured with the uncorrected masks. The
masks are then tied to one machine in one optical state. The document says the last; it does not say the first three.

**13. The source requirement was derived honestly and is still difficulty moved onto a supplier.** 300, 360, 370,
415 W in two days, each after a margin failed. The arithmetic to 415 W is right under the dossier's convention. On
the precedent cited (250 W class since 2018, above 500 W in 2024, 600 W in 2026; none read in full) 415 W is a
reasonable thing to buy in 2026. It is 1.66 times the source of the machine the requirement is modelled on, for the
same rating; the real machine reaches its rating with quicker per-wafer and per-field times, where this model reads
11% to 24% low out of sample. The 415 W includes the tenth held back for dose control, so about 374 W is usable. Not
recomputed at the ceiling or at the end of life: the mirror-heat transient (steps overshoot by a fifth to a half,
H10); the heat upstream (the first illuminator mirror sees about 12% more at the end of life, and the heater zones
hold a state sized for fresh mirrors); the mask (a model with no model must remove 77%); the gas load of the cooling
plates; and finding 2 changes the ceiling itself.

**14. Labels.** I read all 31 OPEN-CAVEATED rows of the chapter, and G31 and E57. Not true as a whole: **D8** (its
last sentences say "the current tolerances are 0.70 of the figures here"; version 1.6 uses D8's own figures again);
**B2** (rests on E2, lowered to OPEN-UNVERIFIED at the tenth pass); **B6** (its second half rests on E5,
OPEN-UNVERIFIED); **D4** (its clearance of 10.7 mm was contradicted by the second referee, 9.6 mm, and "not
re-derived by the drafter"); **E3** (the conclusion hinges on an assumed clamp conductance; the tenth referee called
it borderline and I would lower it); **J2** (a CITE row whose "bibliographic details ... [are] incomplete": the
doctrine's first requirement for CITE); **G2** (carries a conclusion the second referee withdrew). Also **U26**
(REPORTED) says "whether it is one wafer's figure or what averaging ten leaves is not clear from the abstract" beside
a quotation that says "after 10 wafers averaging". True as labelled: B1, B3-B5, B7-B9, C1-C5, D1-D3, D7, E10, E11,
E13, E20, E23, H9, J5, J7. **G31** and **E57** are labelled truly (E57 conservatively: its arithmetic agrees with
mine).

**15. Wording above the label.** Sheet, wafer clamp: "the heating pattern left, 0.202 nm at its largest, repeats
between layers printed alike (E48)": E48 is OPEN-UNVERIFIED and this is judgement 2. Sheet, vacuum: "which the 415 W
source covers". BT-10 and BT-11: "Marks set this way are failed one time in twenty". BT-30: "The pair then meets".
BT-17: "the focus budget no longer closes" (it is not called closed anywhere else). Design point: "0.111 / 0.074 nm
at the mean plus three standard deviations" with no word of expectation. The answer to the tenth referee, "every
sentence and every cell says 'expected'": the sentence on the other wafer table (0.970 / 0.843 nm) does not.

**16. Dose.** Open, and said to be. P2 fails on it alone. The maker's 0.2% is for exposures of 2 seconds at 40 W and
says nothing about a window of 2.7 ms; the 0.5% of 2017 is "capable of". BT-17 still passes dose at the full 0.5%,
where BT-21 puts its marks a fifth inside the requirement: the marks do not follow one convention.

**17. What the checker is.** It caught every single change I made to the two documents: 77 of 77 in the current part
of BLUEPRINT.md, 16 of 16 in BUILD_TESTS.md, by section in the table below. It also caught a results file changed
alone (3 of 3), a results file and the document changed together, a generator and its output changed together (2 of
2), a model's input constant changed, five of five changes to a ledger status, and two of three changes made to the
kept copy and the document together. It missed: the tenth referee's P6 wording changed in both copies; a number in a
ledger row's prose; a figure in History; a figure in a research note that a requirement rests on. It does not read
`editions/chapter-2.source.html`, the public page. More to the point, findings 1, 2, 5 and 11 all pass it. It
guards the text against the scripts. It cannot guard the scripts against the world, and the document's phrase "a
number cannot be changed in one place and left standing in another" is true only of the generated blocks.

### Minor

**18.** The walls block cites "ledger G12" for the count of tests at a wall; the claim cites G15, which superseded
G12's counts. The coverage list still says of U10 "tests are scored against it".

**19.** `sourced17.once_a_lot` multiplies every row of the cause "frame temperature" by five, the new frame-scale
row included, which was never a fifth of a lot bound (1.296 against 1.285 nm; nothing turns on it).

**20.** The public chapter page gives the sensor as "0.43 nm" without "after ten wafers are averaged", and says
the mask writer positions "to about 1.2 nm or better" where the sheet asks 1.0 nm.

## The findings in one table

| # | Severity | Finding | Evidence |
|---|---|---|---|
| 1 | major | The per-wafer reading: the gap is 8 times; layers alike and the pair are outside with the published figure; the same sensor is left at 0.035 nm in the scale row; the plate mark is read at 0.05 nm by a sensor carried at 1.0 nm | U26 quotes "(~0.43-nm after 10 wafers averaging)"; one reading 1.36 nm; alike 2.13 nm, pair 2.54-2.66 nm; across 1.158 nm (theirs 0.988); plate at 1.0 nm: 1.686 nm |
| 2 | major | The illuminator's 66% is spent twice; light has no fifth and the rating is not shown | G16's five factors with steering 0.665 / 0.645: 47.5% / 46.1% against a floor of 52.6%; ceiling 1.34-1.39 W against 1.452-1.534 W needed |
| 3 | major | The pair's fifth is 0.021 nm deep and its conditions are not sufficient together | Both limits: 1.493-1.623 nm; picked rows +1.2%; cycling states 1.528-1.658; fixed term as a bias 1.694-1.904 |
| 4 | major | U13 is a change of test after a failure and its 2.0 nm is not sourced for unlike layers | 1.4, then 2.5, then 2.0 nm; U17 and the maker's page: mark to mark, no masks or settings |
| 5 | major | "Fails one time in twenty" is false under the model | 0.111 nm on 30 seeds; 0.127 / 0.134 / 0.129 on 60 / 120 / 240; 91% of tests fail the 0.118 nm mark |
| 6 | major | P1: 12 of 12 packages without a design; the two first designs are single terms | Film drop 0.4-0.5 K against a 54 mK trim; 5,000 N/m of parasitic stiffness uses the 100 ppm |
| 7 | major | P4: at least 26 of 36 tests cannot be run; three marks wrong as written | BT-35 (0.1% with a 0.2% instrument); BT-36 (two marks at walls); BT-30 ("then meets") |
| 8 | moderate | 19 contradictions | Table below |
| 9 | moderate | The fixed term: thin mask, assumed spectra, a population statistic for one machine, no stability in time | E39, E50; BT-06's own spread between machines |
| 10 | moderate | Judgements 5 and 6 refused take the pair's fifth | 1.535-1.665 and 1.528-1.658 nm |
| 11 | moderate | Stale or wrong inputs behind generated rows | 2.1% (derivation gives 0.0% at the ceiling); frame scale 0.045 not 0.0024 nm; focus rows of version 1.2 |
| 12 | moderate | The measure-and-rewrite-the-mask route is not shown to work | Line ends, depth, etch signature, a re-write per machine and mask pair |
| 13 | moderate | The source: honest arithmetic, difficulty moved, knock-on effects not recomputed | 300 to 415 W; 1.66 times the reference machine's source |
| 14 | moderate | Seven labels not true as a whole | D8, B2, B6, D4, E3, J2, G2; U26's note |
| 15 | moderate | Wording above label in seven places | Quoted in the finding |
| 16 | moderate | Dose open; marks on two conventions | BT-17 at 0.5%, BT-21 a fifth inside |
| 17 | moderate | The checker guards text against scripts, not scripts against the world | 77 of 77 and 16 of 16; four kinds of change missed; findings 1, 2, 5, 11 pass it |
| 18 | minor | G12 cited where G15 superseded it; U10 still "scored against" | Walls block; coverage list |
| 19 | minor | once_a_lot multiplies the frame-scale row by five | 1.296 against 1.285 nm |
| 20 | minor | The chapter page drops "after ten wafers" and gives 1.2 nm for the writer | `editions/chapter-2.source.html` |

## The contradictions (finding 8)

BP = BLUEPRINT.md (line), BT = BUILD_TESTS.md (test).

| # | One place | The other |
|---|---|---|
| 1 | BP 393, Source sheet: "Maker's acceptance run of 8 hours at 360 W" | BP 52: "415 W, of which a fresh machine uses 370 W"; BT-05: "415 W in band at the doorway for 8 hours" |
| 2 | BP 406, Mask sheet: "each mask placed by its writer to 1.0 nm at the mask"; BT-30 the same | BP 86: "the writer places patterns to 1.19 nm or better at the mask"; BP 231 the same |
| 3 | BP 375: "0.045 nm in one reading ... 10 times the need" | BP 109: "some two and a half times too coarse for the pair of layers"; BP 86: "0.167 nm or better" |
| 4 | BP 109: "may be ten wafers' average" | BP 375: "0.43 nm, for mask alignment on a deep-ultraviolet machine, averaged over ten wafers" |
| 5 | BP 473 and BT-26 instrument: a sensor "to 0.05 nm"; BT-29: "the image sensor of BT-26 at 0.05 nm" | BT-26 pass: "a sensor repeating to 0.035 nm"; BP 304: 0.045 / 0.050 nm; BT-28: "0.167 nm" |
| 6 | BP 96, 239, 420: zone light "0.45%" | BP 476 and BT-27 instrument: "read at the wafer to 0.7% for each mask" |
| 7 | BP 420 and BT-08 pass: "each position sensor steady to 6 pm" | BP 472 and BT-08 instrument: "steady to 4 pm"; BT-09 instrument: "The mounts' 5.6 pm" against a pass of 8 pm |
| 8 | BT-11 pass: "within 8.1 nm" | BT-11 instrument: "The height of the patterned surface to 11 nm" |
| 9 | BT-01: "The 20% source reserve is this budget's only margin ... a geometry of 55% spends all of it"; BT-04 the same | BP 92: "there is no separate reserve, so the illuminator may pass no less than 52.6%" |
| 10 | BT-05 instrument: "a sum of 200 pulses", "the reserve is 20%" | BT-05 pass: "the 135 pulses that land on a point"; no reserve |
| 11 | BT-06: "two machines are then expected at 1.16 to 1.22 nm against 1.18"; BT-29: "nothing to spare against the strict target ... from 1.079 to 1.091 nm" | BP 60: "kept as a comparison only; nothing is scored against them" |
| 12 | BT-12 article: "a heat load equal to 20 mJ/cm2 at 0.30 m/s" | BT-12 pass: "At the ceiling each plate removes 14800 W/m2" (0.370 m/s) |
| 13 | BP 434: "the heating pattern left, 0.202 nm at its largest" | BP 322: "0.194 / 0.071" for the same pattern |
| 14 | BP 465: "(ledger G12, OPEN-UNVERIFIED: the classing is the drafter's)" | BP 102: "(G15)" |
| 15 | BT coverage: "U10: ... tests are scored against it" | BP 49: "U10, is struck" |
| 16 | Ledger D8: "the current tolerances are 0.70 of the figures here" | BP 420 and BT-08: "D8's own figures, since the mirror-drift row is 0.28 nm again" |
| 17 | BP 371: 66% "SOURCED BY INFERENCE ... switching off in proportion gives 67% and 65%" | BP 489-491: the factor of 1.4-3 "This design allocates it to the illuminator's geometry"; ledger G16: steering 1.00 among five factors |
| 18 | BT-17 pass: "Dose repeats to 0.5% (3 sigma)" | BP 54: "0.35% (3 sigma) over 2.7 ms"; BT-21's marks a fifth inside their requirement |
| 19 | BT-02: "the sharpness budget keeps 8% instead of 22%"; BT-17: "the focus budget no longer closes" | BP 98: wavefront "+21.1%"; BP 20: "It closes no budget" |

## The checker, by section (finding 17)

One number or one status word changed on one line of a copy; `consistency.py` run after each; the file restored.

| Section | Caught / tried |
|---|---|
| Status | 6 / 6 |
| Requirement (table and prose) | 8 / 8 |
| Claim, judgements, the tenth referee's list answered | 14 / 14 |
| Proposal table: the v1.6 column; the tenth, ninth, seventh and sixth referees' columns | 5 / 5 |
| "Two tests", by hand | 3 / 3 |
| Acceptance table | 3 / 3 |
| Design point | 6 / 6 |
| Budgets | 6 / 6 |
| Overlay rows and tables | 8 / 8 |
| Work packages | 4 / 4 |
| Sheets | 6 / 6 |
| Metrology walls; walls by hand | 4 / 4 |
| Rung 2; introduction | 4 / 4 |
| **BLUEPRINT.md, current part** | **77 / 77** |
| BUILD_TESTS.md: pass marks (regenerated and not), other prose, coverage | **16 / 16** |
| A results file alone (`claim16`, `rows17`, `light17`) | 3 / 3 |
| A results file and the document together | 1 / 1 |
| The kept copy `v16.handwritten.md` and the document together | 2 / 3 (missed: wording of the tenth referee's P6) |
| A ledger row's status (E54, U9, E53, H19, U26) | 5 / 5 |
| A number in a ledger row's prose (E54, 0.917 to 0.817) | 0 / 1 |
| `build_tests.py` and its output together | 2 / 2 |
| A model's input constant alone (`budgets17.py`) | 1 / 1 |
| History: a figure of the tenth findings; a past verdict word | 1 / 2 |
| A research note's figure (0.43 to 0.13 nm) | 0 / 1 |
| The public chapter page | not read by the checker (my change found no matching text: the page rounds) |

## What the drafter may NOT say about this document

- That it is a proposed blueprint, or that any of P1 to P5 is met in any part.
- That light keeps a fifth, with or without "if a 415 W source is delivered", until the illuminator's 66% is shown to
  cover the pole-fill loss and the other four factors together.
- That 130 wafers an hour is shown at any listed case.
- That the per-wafer reading is "two and a half times" from what is published, or that 0.43 nm "may be" a ten-wafer
  average, while the ledger quotes "after 10 wafers averaging".
- "+34.5%" or "+44.1%" for layers printed alike without, in the same sentence, 2.13 nm at the published reading and
  1.300 nm without the reading.
- That the pair of layers is expected to keep a fifth "if every one of the following holds": with conditions (2) and
  (5) at the limits stated it does not.
- That 2.0 nm is the maker's figure for unlike layers, or that the requirement for the pair is sourced.
- That a machine behaving as the model fails a table mark one time in twenty; or "the model expects 0.111 nm".
- That the cooling and the fine stage have a first design. They have a first number each.
- That the illuminator's 66% is sourced, by inference or otherwise.
- That 24 of 36 tests stop at a wall, as a full count.
- That "a number cannot be changed in one place and left standing in another", of anything but the generated blocks.
- That the sheets and build tests are written from the same results as the claim, while BT-01, 02, 04, 05, 06, 08,
  09, 11, 12, 17 and 29 carry text of earlier versions.

## What I read on the web, and what I could not

Read: ASML's product page for the TWINSCAN NXE:3400B (asml.com, a stored copy): dedicated chuck overlay 1.4 nm,
matched-machine overlay 2 nm, measured over the whole field and wafer; at least 125 wafers an hour at 20 mJ/cm2 for
96 shots of 26 x 33 mm; nothing on which masks, layers or settings the overlay figures hold for. The imec
publications record of Proc. SPIE 11178, 111780R (Photomask Japan 2019): title, authors (van Haren, Steinert,
Mouraille, D'have, Van Dijk, Hermans, Beyer), venue; the record shows no abstract.
Tried and not read: the AnandTech article behind U8 (the address now redirects to a forum front page; I did not
follow it); the abstract of the Photomask Japan paper (two searches returned links and no text; I did not open the
PDF). Not tried: any SPIE Digital Library page. Three web searches were run; they returned links only.
So the quotation in finding 1 and the figures of U8 are the drafter's readings, not mine.

## Is this a genuine wall?

Not by the definition on file, and I would still tell the author something close to it.

Not a wall, because four of the seven majors can be answered by work in reach and by an honest re-scoping that has
not been tried: the illuminator can be ray-traced with the dossier's own tracer (finding 2); the table marks need
more seeds and a resampled mark (finding 5); the pair needs one joint budget and a per-machine statistic (finding
3); the reading can be traded against throughput or designed out (finding 1); and the requirement for the pair needs
the author's ruling, not more reading (finding 4).

But P1 and P4 as written cannot be met from public sources, and two consecutive passes now say so. Twenty-four or
more of the build tests wait on instruments only the makers have (absolute mirror figure near 0.012 nm, wavefront in
the machine to 0.02 nm, printed position to 0.05-0.1 nm, picometre sensing over a lot). Seventeen of the 34 overlay
rows are a real machine's error budget, which nobody publishes. No further chain will turn those into "MET". What is
left to try there is re-scoping, and that is the author's: either P1 and P4 are amended so that a named requirement
with an unproven instrument counts, or the deliverable is named for what version 1.6 nearly is, an allocation
specification with open work packages and a test list, and not a proposed blueprint.

Most promising next moves, in order:

1. Put two things to the author with the facts against each: the requirement for the pair (finding 4), and whether P1
   and P4 stand as written.
2. Ray-trace an illuminator for both pole settings, or widen the poles to a 20% fill and recompute the image; then
   re-derive the ceiling and the source once (finding 2).
3. Rebuild the overlay budget so that layers alike keep a fifth with the reading at 1.36 nm a reading and its
   averaging time counted, or without the reading; the frame and mirror-mount rows are what the reading buys back
   (finding 1).
4. Re-run the tables with 200 or more seeds; restate the one-exposure rows; set marks by resampling (finding 5).
5. State the pair as one joint budget at the limits of its conditions, with the fixed term for one machine at the
   ninetieth percentile (finding 3); a rigorous two-dimensional mask calculation for the contacts if it can be had
   (finding 9).
6. Sweep the nineteen contradictions and regenerate the eleven tests that still carry earlier text; correct D8, B2, B6,
   D4, E3, J2, G2 and U26 in the ledger (findings 8, 14).
