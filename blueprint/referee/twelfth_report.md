# Twelfth referee pass - version 1.7 of blueprint/BLUEPRINT.md (current part, lines 1-486)

Referee: a fresh session with no part in the drafting. Read-only on the repository; all code and runs in `/tmp/referee12/`
(a scratch copy of the repository at `/tmp/referee12/repo/`). Date of the pass: 2026-12-11 (Pacific), 2026-12-12 (UTC).

I wrote nothing in the repository. During the pass two files appeared there that are not mine
(`blueprint/referee/BLUEPRINT.as_refereed_twelfth.md` and `BUILD_TESTS.as_refereed_twelfth.md`, 20:08 Pacific) and
`.git/config` changed (20:37); `BLUEPRINT.md`, `BUILD_TESTS.md`, the ledger and the chapter page are byte for byte what I
copied at the start (the ledger apart from line endings, which my tamper harness normalised in the scratch copy only).

## Verdict in three lines

1. **P1 NOT MET - P2 NOT MET - P3 NOT MET - P4 NOT MET - P5 NOT MET - P6 MET.**
2. **17 findings: 6 major, 7 moderate, 4 minor.**
3. **Wall: yes, for the bar as written.** P1, P4 and the overlay and dose parts of P2 rest on things nobody publishes or on
   rulings that are the author's; work within reach remains, but it would change only P3 (and the contradiction half of P5)
   and cannot change the verdict.

The document is candid: its own column already reads P1 and P2 as not met and claims nothing for P3 to P5. Most of what it
prints I could rebuild to the last digit. What fails is one figure it still calls "inside" (finding 4), a handful of
contradictions, and the same two conditions that the tenth and eleventh passes said cannot be met from public sources.

---

## What I rebuilt, and whether it agrees

All from the printed rows and constants with my own code (`/tmp/referee12/work/*.py`), not by calling the drafter's
functions, except where stated. Figures are in `twelfth_figures.json`.

| What | The document | Mine | Agree? |
|---|---|---|---|
| The 34 overlay rows: counts by kind | 18 picked, 12 computed, 1 simulated, 1 published, 1 model, 1 assumed noise | the same | yes |
| Each row's two-layer column from its typing (x 1.41, x 2, x 1, 0) | printed | every row within rounding | yes |
| Layers printed alike, 99.73% of a million differences, along / across | 1.295 / 1.343 nm | 1.290 / 1.342 nm (three seeds) | yes, to 0.005 nm |
| Layers unlike | 1.393 / 1.411 nm | 1.397 / 1.414 on the drafter's unrounded unlike rows; **1.404 / 1.420 by the rule as printed** | yes to 0.004 on the script's rows; see finding 17 |
| Slow states cycling / at their limits (alike) | 1.399 / 1.417; 1.635 / 1.619 (ledger) | 1.394 / 1.427; 1.632 / 1.622 | yes, to 0.01 |
| One reading a wafer, nothing averaged | 2.194 / 2.874 | 2.199 / 2.881 | yes |
| A fifth needs one reading at 0.61 nm, or frame bounds x 0.35 | 1.12 nm | 1.120 and 1.117 nm | yes |
| Pair, 90th-percentile machine, 17 places, along: machine's part / whole | 1.396-1.399 / 1.742-1.844 | 1.396-1.398 / 1.742-1.844 | yes (my drawing, my place-by-place sum, the cached machine profiles) |
| The same across the scan | 1.413-1.415 / 1.760-1.861 | 1.417-1.418 / 1.762-1.863 | yes, to 0.004 |
| Every stated condition at its limit, along / across (whole) | 1.982-1.984 / 1.983-1.985 | 1.981-1.983 / 1.985-1.986 | yes |
| Order 8; calibrated only; marks alone; fixed offset (along) | 1.444-1.483 / 1.787-1.925; 1.833-1.944 / 2.170-2.380; 2.238-2.473 / 2.571-2.903; 1.470-1.496 / 1.816-1.942 | 1.442-1.481 / 1.786-1.923; 1.832-1.943 / 2.170-2.378; 2.237-2.471 / 2.570-2.900; 1.470-1.496 / 1.817-1.943 | yes |
| No fixed difference at all | 1.393; 1.739-1.839 | 1.393; 1.740-1.840 | yes |
| "Every changing row at 0.82 (0.80)" for a fifth | 0.82 / 0.80 | 0.823 / 0.804 | yes |
| Scan length | 36.96 mm | 36.96 mm (arc radius 30 mm, chord 26 mm) | yes |
| Watts for 130 wafers an hour, lots falling well / worst listed case | 1.336-1.405 / 1.452-1.534 W | 1.3357-1.4048 / 1.4521-1.5342 W | yes, 4 digits |
| Ceiling, speed, share | 1.924 W, 0.370 m/s, 0.52% | 1.924 W, 0.370 m/s, 0.52% | yes |
| Spare, worst case, at the allotted share / low end / one point / both | +20.3 to +24.5 / +15.7 to +20.2 / +16.1 to +20.6 / +11.0 to +15.7% | +20.26 to +24.53 / +15.73 to +20.24 / +16.12 to +20.61 / +10.98 to +15.75% | yes |
| Illuminator for a fifth / bare need | 65.5% / 52.4% | 65.51% / 52.41% | yes |
| Wafers an hour at the ceiling, worst / well; at 1.30 W | 142.5-146.5 / 149.1-153.4; 125.2-128.2 | 142.54-146.48 / 149.08-153.40; 125.21-128.24 | yes |
| A layer at 30 / 50 mJ/cm2 at the ceiling | 124.4-127.4 / 93.4-95.1 (ledger) | 124.38-127.37 / 93.43-95.11 | yes |
| Pulses on a point, window | 135, 2.7 ms | 135.1, 2.70 ms | yes |
| Laser for 415 W | 35.7 kW | 35.69 kW | yes |
| Wavefront: root-sum-square of the ten rows (printed in v1.6's record; v1.7 prints only the total) | 0.2368 nm, +21.1% | 0.2368 nm, +21.07% | yes |
| Dose line: 0.283% to 0.539%, +43.4% to -7.7% | printed | 0.2828 / 0.5385, +43.4 / -7.7% | yes; but see finding 6 (0.35% gives 19.4%) |
| Cooling: Reynolds number, drop developed, drop while developing (end / mean), entry length, rise, channel drop, header, N x bore | 1611; 411-489 mK; 214 / 160 mK; 2.66 m; 27 mK; 75 Pa; 756 Pa; 129 mm | 1611; 411-489; 214 / 160; 2.66; 26.7; 75.1; 756; 129 | yes |
| Fine stage: 5000 N/m uses 100 ppm; left beside the motor; as a step | 5000; 840; 0.56-1.82 nm | 5000; 850 (at 83 ppm; 840 is 83.2 ppm); 0.56-1.82 | yes |
| Plates' gas, 2.5 mm plates | 0.06 to 0.50 Pa m3/s; 0.05 N | 0.062 to 0.50; 0.052 N | yes |
| Frame rows (0.56 of 0.162, 0.15, 0.10), plate reading, alignment at the edge | 0.090, 0.084, 0.056; 0.079; 0.289 | 0.0905, 0.084, 0.056; 0.0791; 0.2887 | yes |
| Light chain "without the illuminator's geometry at least 0.79%" | BT-04 | the listed factors give 0.873%; 0.79% needs an unlisted 0.90 | **no - finding 6** |

**Not rebuilt, and why.** The tables' statistics (0.128 / 0.130 / 0.070 nm, the rows 0.397 / 0.255, the marks and their
fail rates): they need the stage model; running the drafter's C kernel again would not be independent, and a model of my
own did not fit the time. The heat model (40.7 W, 3.7 mW, 0.47%, 52 mK, 40 um), the image model (2.17, 150 / 140 nm, 2.85,
2.53), the ray trace and the fixed difference between the pole settings on the mirror maps (I used the drafter's cached
machine profiles and rebuilt only what is done with them). The vibration sum (the ninth and eleventh referees rebuilt it).

---

## Findings in full

### 1. MAJOR - No package has a design (P1)

The document says it: 12 of 12 packages without a design. I agree and add nothing to the count. The ten sheets each carry a
line called "Design choice", but for the things the claim rests on those lines name an architecture and stop: "seven
driven heater zones" with no heat source, optics or power reference; "an image read through the optics" with no sensor;
"an illuminator that steers without loss and passes 66%" with no facet layout; "hydrogen at about 5 Pa" with "how the
vacuum keeps to these figures has no design". For two packages (heaters; each mask's light zone by zone) nothing read
gives even one figure. A builder could not start from any of the twelve.

### 2. MAJOR - Most build tests cannot be run (P1, P4)

At least 26 of 36 by the document's count. I count at least 27: BT-33 is classed "Ordinary class" and its own text says
"The printed grid needs the position measurement of BT-30", which is behind the wall called Print. And the ten classed
ordinary each say "no figure on file": none of the 36 tests names an instrument whose performance is in the ledger. Two
further defects in the tests that can be stated without hardware:

- BT-21, the test of overlay as a whole, has the requirement itself (1.4 nm) as its mark, with 1.295 / 1.343 nm expected,
  over "at least 20 wafers". No false-fail rate is given. On the document's own rows, a machine that behaves exactly as
  the budget fails that mark in 44% (along) and 52% (across) of 20-wafer tests if its errors are common to a wafer, as
  the largest rows are (the averaged reading, wafer alignment, the frame, mask seating), and in 0% and 6.5% if every field
  were an independent draw (`work/bt21.py`). This is the defect the eleventh referee found in the table marks, now in the
  top test. And a 20-wafer test cannot give a ten-wafer running average to its first nine wafers (finding 4).
- BT-17 sets a dose mark of 0.4% "with the fifth this document asks of every budget", while the header of the same file
  says "No mark asks for a fifth that the budgets do not have" and the claim calls dose open. A source at BT-05's own mark
  (0.35%) with a sensor at its allowance (0.2%) gives 0.403% and fails BT-17.

### 3. MAJOR - Overlay has no fifth in any case, and "inside 1.4 nm" is a few percent deep on eighteen picked values (P2)

Stated by the document; confirmed. What I add is how thin "inside" is. With the 18 picked rows 10% larger: 1.372 / 1.416 nm
(outside across the scan). 25% larger: 1.502 / 1.534. With slow states cycling: 1.394 / 1.427 (the document prints this).
With mask clamping at the only measured figure the ledger holds for it (0.62 nm, finding 9): 1.69 / 1.66. So for layers
printed alike the statement that survives is "about 1.3 nm against 1.4 nm, on an allocation, and outside under several
single changes none of which is unlikely", not "inside".

### 4. MAJOR - The running average has no beginning: what happens after a mask is loaded is in no row, case, rule or test

The position taken is that the image is placed from "a running average of the last 10 wafers' readings". The reading is
the mask's image read through the optics. When a mask is loaded (the design changes mask and pole setting "between lots")
the image sits somewhere new: the new mask's own marks and its seating on the clamp. Readings taken through the previous
mask say nothing about that. So the average starts again, and wafer k of a lot has k readings, not ten. Nothing in the
current part, the sheets, BT-09, BT-21, BT-26 or BT-28 says what the machine does for those wafers. I computed it with
the document's own rows and convention (`work/lotstart.py`, `work/lotstart_pair.py`); with one reading it reproduces the
document's own 2.194 / 2.874 nm (mine 2.199 / 2.881):

| Readings in the average in both layers | Alike, along / across (nm) |
|---|---|
| 1 | 2.20 / 2.88 |
| 2 | 1.71 / 2.13 |
| 3 | 1.52 / 1.82 |
| 5 | 1.37 / 1.54 |
| 10 (the document's case) | 1.295 / 1.347 |
| **A whole lot of 25, the average restarted at the lot's start, each layer's wafer anywhere in its lot** | **1.44 / 1.71** (0.33% and 0.94% of differences beyond 1.4 nm, where 0.27% is allowed) |

For the pair of layers, the same restart gives changing errors of 1.52 / 1.75 nm (the document: 1.393 / 1.411) and, with no
fixed difference at all, a whole pair of 1.86-1.96 nm along the scan and 2.08-2.18 nm across it: outside 2.0 nm across.

The same hole shows as a contradiction in the rows. The overlay table has a row "mask alignment - the mask alignment
sensor - PICKED VALUE - 0.100", the mask sheet says "alignment 0.4 nm at the mask (G6)", and BT-15's mark is "0.4 nm at
the mask, as repeatability through the optics". That is 0.1 nm at the wafer for reading the mask's image through the
optics. The document's position for exactly that kind of reading is "one reading is then about 1.36 nm" (0.43 nm after ten
wafers), and the source it takes the figure from is about reticle alignment. Either the row is the same measurement as the
per-wafer reading (then it is counted twice and the sheet and BT-15 are wrong), or it is the alignment of a newly loaded
mask (then it is 4 to 14 times finer than the one published figure the design says it uses "as published"). With that row
at 0.43 nm: 1.418 / 1.469 nm, outside.

Ways out exist on paper - ten readings before the first wafer of a lot (a few seconds; whether readings a fraction of a
second apart are independent is, by the document's own words, not shown), or lots of one mask run back to back as a rule -
but none is in the design, and each needs a row and a test. Until then "inside the 1.4 nm required" does not hold for the
first nine wafers after every mask load, and the claim's item 3, the status and the public page say it without that
condition.

### 5. MAJOR - How the pair of layers is scored, and what 130 means, wait on the author (P2)

U13 is unchanged since the eleventh pass: 1.4 nm, then 2.5 nm, then 2.0 nm, set by the party under test. The document
carries both scorings and counts the pair toward nothing; that is the right holding position and I do not rule on it. On
the figures: the machine's part is at or outside 1.4 nm (+0.3% to -1.1%), the whole pair +7% to +13% inside 2.0 nm, and
+0.7% to +0.9% with the stated conditions at their limits; with finding 4 it is outside across the scan. By the author's
ruling of 2026-12-09 16:21 the pair is what "useful" means, so P2 cannot be met before he rules and the pair then has a
fifth. The drafter's reading of 130 wafers an hour as "a rating at 20 mJ/cm2" (U13 d) also waits on him: at the ceiling a
contact layer at 30 or 50 mJ/cm2 makes 124-127 or 93-95 wafers an hour, and contacts are half of the pair. (The maker's
own page rates the NXE:3400B at 125 wafers an hour at 20 mJ/cm2, 96 fields - read for this pass - which supports rating at
that dose and says nothing on what the author meant.)

### 6. MAJOR - Light has its fifth only at an allotted share whose make-up the document misstates; dose is open (P2)

Stated by the document: the fifth holds only if the illuminator passes 66%, and at the low end of the inferred share it is
+15.7% to +20.2%. Confirmed to the digit. Three things it does not state:

- **The share has an unlisted factor.** 0.52% is 0.67^10 x 0.65 (mask) x 0.80 (colour) x 0.97 (gas) x 0.95 (scatter) x
  **0.90 "held back for dose control"** x 0.66 (`light/budget.py`, line 60). BT-04's pass mark lists the factors without
  the 0.90 and gives "product without the illuminator's geometry at least 0.79%"; the listed factors multiply to 0.873%.
  The 0.90 appears nowhere in the current part.
- **It may be counted twice.** The source sheet and BT-05 say the dose loop's hold-back is "counted inside the 415 W".
  If so the chain's 0.90 is a second count and the wafer gets 0.576%, not 0.52% (the illuminator would then need 59% for
  a fifth, not 65.5%). If not, the sheet and BT-05 are wrong. One of the two is.
- **Judgement 9 is not what the chain does.** "The illuminator's 66% is one allocation covering every loss between the
  source's doorway and the mask that is not a mirror's reflectivity." The chain carries four other such factors.

None of this rescues the fifth across the range: the low-end figure comes from a real machine's whole share (0.49%) and
does not depend on the breakdown. Dose: the requirement of 0.35% with the 0.2% sensor is 0.403% of 0.5%, which leaves
19.4%, not a fifth (a fifth needs 0.346%). What I read for this pass (Fomenkov and others, Advanced Optical Technologies
2017, on the publisher's open page, as a paraphrase by the fetch tool): sources "capable of <0.5% dose error", and 210 W
shown for an hour against a dose stability target of under +-0.5% (3 sigma). So the published figures nearest the power
asked are at the level that exceeds the budget (0.54% of 0.5%); the 0.2% figures are at 40 to 87 W. "Neither meets nor
misses" is the kindest reading of that.

### 7. MODERATE - The 0.43 nm is taken as three standard deviations of the image's position; the source says neither

Ledger U26 quotes "the reproducibility of the reticle alignment of the scanner (~0.43-nm after 10 wafers averaging)" from
an abstract on intra-field mask-to-mask overlay. BT-28 writes "the ten-wafer average repeats to 0.43 nm (three standard
deviations), the one figure published". The statistic is not in the quotation; the drawing treats every noise row as
three standard deviations. If the figure were one standard deviation, layers alike are 2.16 / 2.79 nm. Nor is it shown
that the figure is a translation of the image and equally its scale across the scan (the budget uses it for both rows,
0.608 and 0.630 nm between layers, the two largest), or that the noise averages as the square root of the number of wafers
(G33 says this is not shown; the claim section does not). I could not read the abstract: the index page could not be
fetched and the publisher's page asked for a permission nobody answered; I did not retry.

### 8. MODERATE - The trim to the zero-expansion temperature is 20 to 30 times finer than what the dossier itself read

Claim 11: "the glass trimmed to 52 mK of its zero-expansion temperature ... Nothing read gives a figure for any of
these." The walls list in the same document (Hot) gives figures: the temperature "resolved to 0.14 K", "the error of that
method against direct measurement at 1 to 2 K", and "a blank called extremely even still varied by 1.6 K". That entry
still judges feasibility against "known to 1 K over the used area" and concludes "1 K is at the edge of what is
reported"; the requirement is 52 mK. A blank whose zero-expansion temperature varies by 1.6 K across it has no one
temperature to be trimmed to within 52 mK. The heat model's own figure is 0.353 nm of wavefront per kelvin (six mirrors);
the wavefront row for this is 0.035 nm and the whole budget keeps its fifth by 0.0032 nm. No row or case says what a
variation of a kelvin across a mirror does. (It may be fixed and polished out with the mirror hot; the document does not
say so, and then the trim would need restating.)

### 9. MODERATE - One published figure is adopted "as published", another is set aside, and the current part does not say so

For the image sensor the design takes the one published figure although it is "for another kind of machine". For mask
clamping the ledger (U16) holds the only measurements found: 0.62-0.66 nm, 0.8 nm and under 1.9 nm, on tools of 2009-2011;
the row carries a picked 0.10 nm. With 0.62 nm in the row layers alike are 1.69 / 1.66 nm; the row may be at most about
0.24 nm before 1.4 nm is passed (my runs: 0.25 gives 1.381 / 1.405). The earlier version printed this "old tool" case;
the current part prints only "PICKED VALUE". A reader of the current part cannot see that the one row with a measurement
on file contradicts its picked value by six times and takes the headline outside.

### 10. MODERATE - Three budget lines are carried, not worked, and one requirement line has no figure at all

Focus (46 of 70 nm) and line width (0.155 of 0.34 nm) are "carried from version 1.6 and not worked again", every row a
picked value of an earlier version; the two focus rows of the overlay table (0.030 and 0.054 nm, E13 / E14 / E22) were
computed for the old poles and the table's footnote names only the mirror-heat rows as old. The requirement's second line
("the same when the wafer table or the machine differs: 2.0 nm") has no figure in the current document: "not worked again
for this position". All disclosed; but of the five budget families P2 names, only wavefront was computed for the present
design point and has a fifth, by 0.0032 nm, on a substrate figure nothing published can test.

### 11. MODERATE - Contradictions (P3, P5)

Twelve, listed with both sides in the section "Contradictions" below. Fewer and smaller than the eleventh pass's
nineteen. Two bear on results (the mask-alignment figure, finding 4; the light chain, finding 6).

### 12. MODERATE - The checker guards the two documents completely and the public page and ledger thinly

Measured (202 single changes, `twelfth_tamper.json`): every one of 80 changes to the current part of BLUEPRINT.md and
every one of 34 to BUILD_TESTS.md was noticed; so were results files changed alone (6 of 6) and scripts changed and not
re-run (4 of 4). On the public page: 5 of 10 numbers in "Where it stands now", 6 of 10 in the chain-10 paragraphs, none
of 10 in older paragraphs, none of 3 reversed phrases ("it now calls itself a proposed blueprint" passes). In the ledger:
3 of 12 numbers in the newest rows, none of 10 in older rows, 12 of 14 status labels. The document says the page and the
ledger's prose are guarded "for a minority of their numbers"; that is accurate. What the checker cannot notice in
principle is listed below. It checks that text agrees with scripts; it found none of findings 4, 6, 7, 8 or 9, and could
not have.

### 13. MODERATE - The joint case is not the worst case, and is worded as if it were

"With every stated condition at its limit together the whole pair is 1.982-1.984 nm." The conditions put at their limits
are four (the 90th-percentile machine, slow states cycling, the writer at 1.19 nm, the device measurement at 0.4 nm). Not
in it: any picked row above its value (18 of 34), the reading at anything but a full ten-wafer average (finding 4), the
frame faster than four lots, the 0.43 nm as other than three standard deviations. With the picked rows 10% larger the
unlike changing errors alone pass 1.47 nm. The sentence is true as arithmetic and reads as a bound; it is not one.

### 14. MINOR - Rows computed for the old poles or old loads, not all marked

Marked: the mirror-heat rows, the mask's-light row, the placement test of the finest lines (BT-06 and the projection
optics sheet, which still say 6.5 nm per nm of trefoil where the leaf gives 5.0, and whose coma figure would be 2.7 times
larger). Not marked: the two focus rows and the pole-balance row.

### 15. MINOR - Labels

Of the rows cited in the current part I found one whose label is not true by the doctrine and by the standard the eleventh
pass applied to B2 and B6: **B3** (OPEN-CAVEATED; "floor vibration ... through a 0.5 Hz mount leaves 0.12 nm"). It hinges
on an assumed floor and an ideal mount, and the dossier's own later work (G17) found the simple transmission understates
the image motion several times over. It should be OPEN-UNVERIFIED, with "what holds: the arithmetic". Two REPORTED rows
carry the drafter's own inference inside them (U26 and U33: "the most one alignment can be", "one alignment lies between
0.43 and 1.36 nm"); an inference is the author's claim and belongs in its own OPEN-UNVERIFIED row. The other labels I
checked (see "Labels" below) are true.

### 16. MINOR - Stale lines in the current part

The sheets' header says "Regenerated from results on 2026-12-11 (chain 9, run 6) for the design point of chain 9; no
referee has read them" over sheets that describe chain 10's design. The walls section ends "Work queue: ... QUEUE 11
(chain 9), whose last run is the eleventh referee pass". BT-33's "If it fails" quotes a pair figure of chain 9
("1.552-1.654 nm at best") and says without the map the pair "does not keep its fifth", which implies that with it the
pair does.

### 17. MINOR - The unlike total cannot be rebuilt from the table as printed

The table says patterns that repeat are "counted whole for unlike layers". Doing that with the printed rows gives 1.404 /
1.420 nm, not 1.393 / 1.411: the script's unlike list carries the wafer pattern at 0.2025 / 0.0605 nm (printed: 0.194 /
0.071) and drops the row "what does not repeat of that pattern". 0.8%, in the unfavourable direction. And the mask-height
row is carried at 0.140 nm where BT-33 and its own conversion give 0.136 (the drafter's known catch, still open).

---

## The findings in one table

| # | Grade | Finding | Bears on | Answerable by |
|---|---|---|---|---|
| 1 | MAJOR | 12 of 12 packages have no design | P1 | mostly data and craft nobody publishes; partly paper designs within reach, which would not change the score |
| 2 | MAJOR | At least 27 of 36 tests cannot be run; BT-21's mark fails a conforming machine about half the time; BT-17 asks a fifth dose does not have | P1, P4 | instruments nobody publishes; the two marks by drafting |
| 3 | MAJOR | Overlay: no fifth anywhere; "inside 1.4 nm" is lost with picked rows 10% larger | P2 | a real machine's error budget, unpublished |
| 4 | MAJOR | The running average after a mask load: 1.44 / 1.71 nm over a lot, outside 1.4; the mask-alignment row contradicts the sensor figure | P2, P3 | work within reach to state and budget; it does not improve any score |
| 5 | MAJOR | The pair's scoring (U13) and the reading of 130 wait on the author | P2 | the author's ruling |
| 6 | MAJOR | Light: a fifth only at an allotted share, whose make-up is misstated (an unlisted 0.90, perhaps counted twice); dose open, 19.4% at its own requirement | P2, P3 | a traced illuminator (within reach) and the source maker's dose figure (unpublished) |
| 7 | MODERATE | 0.43 nm taken as 3 sigma of position and of scale; not in the source | P2 | reading the paper; an EUV figure nobody publishes |
| 8 | MODERATE | Trim of 52 mK against 1-2 K and 1.6 K read; the walls list still says 1 K | P1, P3 | drafting; a case within reach |
| 9 | MODERATE | Mask clamping: the only measured figures (0.62 nm and up) put layers alike at 1.69 nm; not printed in the current part | P2 | drafting; newer figures unpublished |
| 10 | MODERATE | Focus and line width carried; other table and two machines have no figure | P2 | work within reach |
| 11 | MODERATE | Twelve contradictions | P3, P5 | drafting |
| 12 | MODERATE | Checker: 114 of 114 on the two documents; 11 of 33 on the page; 3 of 22 on ledger text | P3 | drafting |
| 13 | MODERATE | "Every stated condition at its limit" is four conditions, not a bound | P2 | drafting |
| 14 | MINOR | Old-pole rows not all marked | P3 | drafting |
| 15 | MINOR | Label of B3; inferences inside REPORTED rows U26, U33 | P3 | drafting |
| 16 | MINOR | Stale header of the sheets, stale work queue, stale BT-33 line | P3 | drafting |
| 17 | MINOR | Unlike total not reproducible from the printed rule; mask-height row 0.140 against 0.136 | P3 | drafting |

---

## Contradictions, both sides quoted

Line numbers are of `blueprint/BLUEPRINT.md` (B) and `blueprint/BUILD_TESTS.md` (T).

1. **Reading the mask's image through the optics.** B 379 (mask sheet): "alignment 0.4 nm at the mask (G6)"; T 165
   (BT-15): "0.4 nm at the mask, as repeatability through the optics"; B 274: "the mask alignment sensor | PICKED VALUE |
   0.100". Against B 446 (walls, Image): "0.43 nm after ten wafers are averaged, for mask alignment on a deep-ultraviolet
   machine (U26, G33); one reading is then about 1.36 nm" and T 282 (BT-28).
2. **The light chain.** T 66 (BT-04): "Mirrors 67% each, mask clear area 65%, colour factor 0.80, scatter 0.95, gas 0.97:
   product without the illuminator's geometry at least 0.79%" (the factors give 0.873%). `light/budget.py` line 60: "held
   back for dose control", 0.90. Against B 365 (source sheet): "the power the loop holds back counted inside the
   requirement" and T 75 (BT-05): "with whatever power the loop holds back counted inside the 415 W".
3. **What the 66% covers.** B 102 (judgement 9): "one allocation covering every loss between the source's doorway and the
   mask that is not a mirror's reflectivity". Against the chain's own colour, gas, scatter and hold-back factors (item 2).
4. **Zero-expansion temperature.** B 77: "the glass trimmed to 52 mK ... Nothing read gives a figure for any of these".
   Against B 441: "known to 1 K over the used area ... resolved to 0.14 K ... 1 to 2 K ... varied by 1.6 K. So 1 K is at
   the edge of what is reported".
5. **Which sheets these are.** B 359: "Regenerated from results on 2026-12-11 (chain 9, run 6) for the design point of
   chain 9; no referee has read them." Against B 13 (status): "The specification sheets and the build tests were written
   again from these results", and the sheets' own content (leaf dipole, running average); the eleventh referee did read
   chain 9's sheets.
6. **Which queue.** B 470: "QUEUE 11 (chain 9), whose last run is the eleventh referee pass." Against B 4: "the twelfth
   pass is the next step" (the plan's QUEUE 12, chain 10).
7. **Marks and fifths.** T 9: "No mark asks for a fifth that the budgets do not have." Against T 183 (BT-17): "with the
   fifth this document asks of every budget the mark for this test is 0.4%", and B 78: "Dose. OPEN."
8. **Dose, two tests.** T 75 (BT-05) passes the source at 0.35%; T 183 (BT-17) allows 0.4% in all with the sensor at 0.2%;
   0.35 and 0.2 make 0.403.
9. **The pair and its fifth.** T 329 (BT-33): "Without the map ... the pair of layers a chip uses does not keep its fifth
   along the scan (1.552-1.654 nm at best; E54)." Against B 71: "There is NO fifth under either scoring" and 1.742-1.844 nm.
10. **Line width.** B 79 and B 236: "0.155 nm of 0.34 nm". Against B 428 (sheet): "line width 0.15 of 0.34 nm (E15)".
11. **Depth of the cooled plane.** B 217: "heat removed 15 mm down"; B 392: "the heat taken away 15 mm under the surface".
    Against B 393, the same sheet: "heat removed about 14 mm under the surface".
12. **The best absolute test of a mirror.** B 461: "the best published absolute test (0.038 nm)"; B 344: "the best
    published absolute test read is no finer than that [0.035 nm]". Against B 440: 0.038 nm is "for a whole optic's
    wavefront inside a small aperture", and for such mirrors "a maker's own estimate of the absolute accuracy of its test
    ... 0.20 nm RMS ... Nothing read comes within eight times of 0.012 nm".

Also, in T 15 and T 21 (the header's record paragraphs): a paragraph about chain 5 run 4 now reads "26 of the 36 tests"
(that run found 15 of 26), and a paragraph of 2026-12-10 says in the present tense "every overlay mark still quotes the
comparison figure of 1.05 nm ... and is to be regenerated". The header says these are figures of their day; the first is
not. Public page: the paragraph on the heaters gives "the 57 by which the glass may be off" where the document's
requirement is 52 mK (it explains the end-of-life sizing two sentences later); "Where it stands now" agrees with the
document on every figure I compared.

---

## The checker, by kind of place

One change at a time in the scratch copy, `python3 consistency.py` after each (baseline: ALL CONSISTENT, 684 ok lines).

| Place | Noticed |
|---|---|
| BLUEPRINT.md current part, generated blocks: claim, status, requirement | 15 of 15 |
| ... design point, budgets, overlay rows, packages, acceptance | 16 of 16 |
| ... specification sheets | 8 of 8 |
| ... metrology walls list | 4 of 4 |
| ... hand-written prose (intro, proposal section, walls, rung 2) | 12 of 12 |
| ... proposal table, all columns | 6 of 6 |
| ... a phrase reversed or a label swapped (title, "No budget is called closed", a P score, an A score, a ledger id, a label) | 19 of 19 |
| BLUEPRINT.md History | 5 of 6 |
| BUILD_TESTS.md: pass marks | 12 of 12 |
| ... other fields of a test | 10 of 10 |
| ... header prose, coverage tables, phrases | 12 of 12 |
| Chapter page: "Where it stands now", numbers | 5 of 10 |
| ... the chain-10 "Since that review" paragraphs, numbers | 6 of 10 |
| ... older "Since that review" paragraphs and other paragraphs, numbers | 0 of 10 |
| ... a phrase reversed | 0 of 3 |
| Ledger: claim text, newest rows (E59-E67, G32-G38, H20, H21) | 3 of 12 |
| ... claim text, older rows | 0 of 10 |
| ... a status label changed (rows the current part cites) | 8 of 8 |
| ... a status label changed (other rows) | 4 of 6 |
| ... a row deleted | 2 of 2 |
| ... verifier text | 0 of 1 |
| A results file changed alone | 6 of 6 |
| A model script changed and not re-run | 4 of 4 |
| **All** | **157 of 202** |

**What it cannot notice in principle.** A change made to a generator, a results file or a kept copy together with the
text it guards. Whether a script computes the right thing (findings 4 and 6 pass it). Whether a source says what the
ledger says it says. Whether a condition stated with a figure is met. Any change of meaning on the public page, and most
numbers there and in the ledger's prose. Whether a row belongs in the budget or is missing from it.

---

## Labels

Rows cited in the current part: 8 OPEN-CAVEATED (B3, D3, D7, E10, E13, E20, J7; "P2" in the text is the proposal
condition, not the ledger row), 70 OPEN-UNVERIFIED, 19 REPORTED. I read in full: U9, U13, U6, U8, U15, U16, U17, U21, U23,
U26 to U30, U32 to U34, G6, G24, G28, G30, G32 to G38, E9, E59 to E67 (E59 in part), H21, B2, B3, B6, D3, D7, E10, E13,
E20, J7.

- **Not true: B3** (OPEN-CAVEATED). Should be OPEN-UNVERIFIED; reason in finding 15.
- **Mixed: U26, U33** (REPORTED). The reported parts are rightly labelled; the drafter's inferences inside them should be
  moved to an OPEN-UNVERIFIED row.
- **True as far as I can tell:** every OPEN-UNVERIFIED row I read says what it hinges on; the rulings U9 and U13 are
  labelled OPEN-UNVERIFIED and typed as estimates, which is harmless though a ruling has no truth value to verify. D7
  (two tracers), E20 (four checks of the wafer model within its scope) and J7 keep OPEN-CAVEATED fairly. E10 and E13 keep
  it within their scope (their optical constants are "recalled ... and not re-read", which more verification work could
  close); note that E13's scope is the old poles and the current overlay table cites it for the new ones (finding 14). D3
  keeps it on the strength of the diameters matching the patent's column.

---

## What may not be said

1. That any of P1 to P5 is met, in whole or in part; that this is a blueprint, a proposed blueprint or a candidate.
2. That two layers printed alike are "inside the 1.4 nm required" without "from the tenth wafer after a mask is loaded; over
   a whole lot with the average started afresh, 1.44 / 1.71 nm" - until the start of a lot is designed, budgeted and tested.
3. That the design "uses the published figure as published" while a row, a sheet and a test ask 0.1 nm of the same kind of
   reading.
4. That 0.43 nm is three standard deviations, or a figure for the image's position and its scale, as something published.
5. That "nothing read gives a figure" for the trim to the zero-expansion temperature.
6. That the illuminator's 66% covers every loss that is not a mirror's reflectivity; that the factors listed in BT-04 give
   0.79%; that light has a fifth, without "at the design's allotted share, whose factors have no source; less at the low
   end of the inferred range".
7. That 130 wafers an hour is shown; that a contact layer needing more dose "is not held to 130" as anything but the
   drafter's reading awaiting the author.
8. That the dose figures published "neither meet nor miss" the requirement, without saying that those at 200 W and more are
   at the 0.5% level; that 0.35% leaves a fifth.
9. "With every stated condition at its limit" as if it were a bound on the pair.
10. "No mark asks for a fifth that the budgets do not have"; that the overlay test's mark would be passed by a machine that
    behaves as the model.
11. That ten tests are runnable: none has an instrument on file; "at least 26" is a floor and 27 are named by the text itself.
12. That the pair of layers counts toward P2, or that 2.0 nm has a source as a figure for unlike layers.
13. That the checker guards the public page or the ledger's prose (it guards a minority of their numbers and none of their
    meaning); that agreement between text and scripts says anything about the scripts.
14. That only "what nobody publishes" stands between this document and the test: three rulings that are the author's stand
    there too (P1 / P4 as written; U13; the reading of 130), and so do findings 4 and 6, which are the document's own.

---

## What I read on the web, and what I could not

Read (through the fetch tool, which returns a paraphrase, from stored copies):
- ASML's product page for the TWINSCAN NXE:3400B (asml.com): a dedicated-chuck overlay of 1.4 nm and a matched-machine
  overlay of 2 nm; overlay measured across the whole field and the whole wafer; wafer alignment by the machine's own
  alignment sensors; throughput target at least 125 wafers an hour at 20 mJ/cm2, 26 x 33 mm, 96 shots. No pupil fill and
  no illuminator loss on the page. This agrees with ledger U6 and settles nothing on unlike layers: the page does not say
  what is printed or how the layers differ.
- Fomenkov and others, "Light sources for high-volume manufacturing EUV lithography", Advanced Optical Technologies 2017
  (doi 10.1515/aot-2017-0029, the publisher's page, first 100,000 characters of 111,487): sources "capable of <0.5% dose
  error"; 210 W shown with a dose stability target under +-0.5% (3 sigma) over an hour; about 30% dose overhead at 50 W in
  2013. No window for the dose error, no pulse-to-pulse figure. I read only that part of the page.

Search results only, nothing opened: a search for an illuminator's transmission returned the makers' papers already in
the ledger and no figure in the excerpts; a search for dose stability at 250 W returned the 2017 paper above and the 2019
workshop slides already in the ledger.

Could not read:
- The abstract behind U26 (Proc. SPIE 11178, 111780R). The index page at ui.adsabs.harvard.edu could not be fetched (the
  site's rules for automated access could not be read). The publisher's page asked for a permission that nobody answered;
  I did not retry and made no further fetch. I should not have tried a publisher address that no search had returned.
  So whether 0.43 nm is one, two or three standard deviations, and of what quantity, is not settled by this pass.
- Any figure for an EUV machine's image sensor, an illuminator's transmission, or dose stability at 370 to 415 W over
  milliseconds. I found none; I do not say none exists.

---

## The wall question, condition by condition

**P1 (complete: a design choice, numbers with tolerances, and a test a builder can run, for every subsystem) - NOT MET.**
Mostly (2), with a ruling (3) behind it. Work within reach exists and I name it: trace a facet illuminator for the leaf
and the four poles (it would turn the 66% from an allotment into a computed figure and say whether facet images can fill
a leaf); a three-dimensional model of the cooled first mirror; a force map of a Lorentz motor by magnetostatics; an
isolation layout against a published floor criterion; a photon-noise budget for a grating sensor on the wafer table.
Each would give one package a first design on paper. **None would change the score.** The condition also asks for a test
a builder can run, and the tests wait on: an absolute test of mirror figure near 0.012 nm; a wavefront sensor in the
machine to 0.02 nm; displacement steady to picometres over a lot; the repeatability of an image sensor on an EUV machine;
a surface test on a heated mirror; the light in each part of the pupil to half a percent; overlay on device patterns to a
tenth of a nanometre. Those are the makers' instruments; their performance is not published. And for the heaters and the
knowledge of each mask's light, nothing published gives any figure a design could be checked against. Whether P1 should
ask for less is the author's to rule.

**P2 (five budgets each with a fifth to spare, every allowance a specification on a named subsystem) - NOT MET.**
- Overlay: (2) and (3). The fifth needs a reading 2.2 times finer than the one published figure or a frame three times
  steadier than specified; 18 of 34 rows are a real machine's error budget that nobody publishes. I considered the work
  within reach the document names as not tried, a trend fitted to the readings in place of a plain average, and tried
  it on the printed rows (`work/trend.py`): a straight line through the last N readings follows a slow state better and
  carries more noise, and its best window (30 wafers) gives about 1.28 / 1.38 nm, no better than the plain average
  (1.295 / 1.343); and the start of a lot (finding 4) pulls the other way. Tightening picked rows until the sum passes would be
  arithmetic, not a result, and the last two referees refused it; so do I, where the tightened figure is contradicted by
  the only published one. The pair waits on the author (U13) as well.
- Light: (1) in part. A traced illuminator and a corrected chain are within reach and could make light close on a computed
  figure. That would not change P2 while overlay and dose stand.
- Dose: (2). The source maker's figure at this power over 2.7 ms.
- Wavefront has its fifth on paper by 0.0032 nm; focus and line width are carried.

**P3 (one set of numbers; true labels; every checkable calculation checked) - NOT MET.** (1). Twelve contradictions, one
label, numbers on the public page and in the ledger that nothing guards, and three calculations that could have been
checked and were not (the start of a lot; the light chain's product; the top test's false-fail rate). All of it is
drafting and computing within reach, and the count has fallen pass by pass (22, 19, 12). **This is the one score that
work within reach could change**, by removing the twelve, relabelling B3, budgeting the start of a lot, and either
guarding or cutting the unguarded numbers. I think one careful run could do it. It would not change the verdict.

**P4 (every unverified number and allowance names a build test that can confirm or kill it) - NOT MET.** (2) and (3). In
form every row names a test. A test nobody can run confirms and kills nothing; the instruments are those listed under P1.
The two defective marks (BT-21, BT-17) are within reach to repair and would not change the score.

**P5 (no internal contradiction; a major finding open only as a named build test) - NOT MET.** The contradictions are (1).
The majors are not: findings 1, 2, 3 and 5 cannot be turned into named build tests, because they are the absence of
designs, of instruments, of a published budget and of a ruling. P5 follows P1, P2 and P4.

**P6 (limits) - MET.** The title, the status, fourteen things not claimed and ten judgements. To add to the limits: the
figures for layers alike hold from the tenth wafer after a mask load; the 0.43 nm is assumed to be three standard
deviations; the share of light contains a factor the document does not list.

**Is this a genuine wall?** The definition asks for two consecutive passes whose major findings can be answered only by
data nobody publishes, with no design change, sourced figure or honest re-scoping of the claim left to try. The
eleventh pass had four majors answerable by work and said so; chain 10 did that work. Of my six majors, three (1, 2, 3)
rest on data, craft and instruments nobody publishes, one (5) is the author's, and two (4 and part of 6) can be answered
by work within reach. So by its strict letter the definition is not met for those two. But answering them changes no
score: finding 4 answered makes the overlay figure worse or adds a requirement, and finding 6 answered could at best
close light, which leaves P2 where it is. The claim has already been re-scoped as far as the drafter may: the document no
longer calls itself a blueprint. What re-scoping remains is of the bar, and that is the author's.

**My judgement: yes, the project has reached a genuine wall for the bar it was given.** No further chain can bring P1 or
P4 to MET, nor P2 while overlay and dose stand, and P5 follows them; a thirteenth pass would score them as the tenth,
eleventh and twelfth did. Work within reach remains - the start of a lot, the light chain, a traced illuminator, the
twelve contradictions - and it could change P3 alone. That work is worth one housekeeping run for the record's sake; it
is not a reason to spin another cycle toward "I think I have a blueprint", which the public record cannot support.

What the author is left to decide: (a) whether P1 and P4 are re-scoped, or the deliverable stays what version 1.7 calls
itself, a requirement, an allocation and open work packages; (b) how the pair of unlike layers is scored (U13); (c)
whether 130 wafers an hour is a rating at 20 mJ/cm2 or binds every layer of the pair.
