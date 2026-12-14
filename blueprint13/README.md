# blueprint13/ - Chapter 3, the 13 nm machine

Scripts, results files and (from chain 11, run 5) the document of Chapter 3 of Dossier EUV-001. The models themselves stay in
`../blueprint/` and are not edited: a script here imports them, passes its own line width, aperture and angles in, and writes a
`*.results.json` that carries its own script hash and nothing that changes from one run to the next. Never edit a results file;
re-run the script.

Not a blueprint, and not a design of a machine: the first gate (below) failed. Chapter 3 states what a 13 nm machine would have
to be, top-down, and how far what is public is from it. Ledger rows of this chapter carry the prefix `Y`.

| File | What it is | Ledger |
|---|---|---|
| `gate13.py`, `gate13.results.json` | The first gate: can 13 nm lines be printed, to the image bar fixed beforehand, with the optics in hand (the six-mirror design of US 7,375,798 Table 14 as recovered and traced) - and what perfect optics of the maker's aperture would give with the same mask and resist. Five checks, a few minutes. | Y4, Y5, Y6 |
| `image13.py`, `image13.results.json` | The image at the target (aperture 0.33, mask at 6 degrees, perfect optics plus lens error): which resist blur, flare and lens error let 13 nm and 14 nm lines pass the bar; the mask contrast each blur needs; the absorber's height. Three checks, about two minutes. | Y7, Y8, Y9 |
| `light13.py`, `light13.results.json` | Light, speed and heat for 120 wafers an hour at 30 mJ/cm2: the chain with every factor named once, the watts from the start of a lot, the source for a fifth to spare at the end of the mirrors' life, the tables at that speed, and heat scaled from Chapter 2. Four checks, about three minutes. | Y10, Y11 |
| `overlay13.py`, `overlay13.results.json` | The overlay allocation against 1.1 nm with a fifth, on Chapter 2's 34 rows as a stand-in: the common share, the picked rows squeezed, the readings needed from the first wafer, the room for the pair's fixed difference, the rows at a wall. Four checks, about two minutes. | Y12, Y13 |
| `doc13.py`, `SPEC13.md`, `../editions/chapter-3.source.html` | The chapter's working document, version 0.1, and its living page, both GENERATED from the four results files and the ledger. Never edit them by hand. | Y14 |
| `review13.py`, `review13.results.json`, `referee/` | The first referee pass (report, findings, figures, scripts, kept whole) and the drafter's reruns of its figures. | Y15, Y16 |
| `anchor13.py`, `anchor13.results.json` | The image model and its bar checked against the two published windows; the bar that reproduces the measured one. | Y18 |
| `fix13.py`, `fix13.results.json` | Version 0.2's figures: the re-read requirement, rows at this machine's heat and mask angle, readings counted in light, one operating point, heat from Chapter 2's end-of-life state. | Y20 |
| `second13.py`, `second13.results.json`, `referee/second_*` | The second referee pass, on version 0.2 (report, findings, figures, scripts, kept whole) and the drafter's reruns of its figures (28 of 28 reproduced). Version 0.2 FAILED; kept as refereed. | Y22, Y23 |
| `ruling13.py`, `ruling13.results.json` | The author's ruling of 2026-12-14 (13 nm lines, judged at the best published resist) and the repairs it asked for: the image with the measured resist's blur swept, the source iterated with readings on the binding row (610 W), heat on one state. Unreviewed. | Y24, Y25 |
| `blur13.py`, `blur13.results.json` | Published blurs of chemically amplified EUV resists run through ruling13's threshold: every measured or fitted figure lies above it; 13 nm lines expected to pass, not shown. Unreviewed. | Y26, Y27 |
| `check13.py` | The checker: results valid and newer than their scripts; both generated files equal to `doc13.render()` whole; ledger labels; citation cards. `--measure` changes every number in turn. Run it before any commit that touches Chapter 3. | Y14 |

`../blueprint/consistency.py` does not read this folder; `check13.py` is Chapter 3's checker.
