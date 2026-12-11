#!/usr/bin/env python3
"""Referee 11: my own tamper test of blueprint/consistency.py.
Usage: python3 tamper_list.py /path/to/a/COPY/of/blueprint      (never the repository itself: files are edited in place and restored)
Each entry changes ONE number or ONE status word on ONE line (or, for the 'together' entries, the same change in two or three
files), runs consistency.py and prints CAUGHT / MISSED / SKIP. A change to BLUEPRINT.md is made in the current part only
(before '## History') unless the entry says 'history'. SKIP = the text to change was not found exactly once."""
import sys, os, subprocess, json, collections
bp = os.path.abspath(sys.argv[1]); assert os.path.exists(bp + "/consistency.py") and "/home/claude/dossier-euv-001" not in bp, "give a COPY"
P = lambda rel: os.path.normpath(os.path.join(bp, rel))
def run():
    p = subprocess.run([sys.executable, "consistency.py"], cwd=bp, capture_output=True, text=True, timeout=600)
    return p.returncode != 0 or any(l.startswith("FAIL") for l in p.stdout.split("\n"))
BL, BT = "BLUEPRINT.md", "BUILD_TESTS.md"
T = [  # (section, file, old, new[, scope])   scope: 'cur' (default for BLUEPRINT.md), 'history', 'all'
 # ---- status
 ("status", BL, "version 1.5: 16 findings, 6 major", "version 1.5: 16 findings, 5 major"),
 ("status", BL, "(36 tests, 24 of them at a metrology wall)", "(36 tests, 23 of them at a metrology wall)"),
 ("status", BL, "the ceiling at the wafer is 1.924 W at 0.370 m/s (E53, G28, G30)", "the ceiling at the wafer is 1.934 W at 0.370 m/s (E53, G28, G30)"),
 ("status", BL, "It supplies no design for 10 of the 12 packages", "It supplies no design for 9 of the 12 packages"),
 ("status", BL, "a CANDIDATE awaiting its eleventh referee pass. Not a proposed blueprint.**", "a CANDIDATE awaiting its eleventh referee pass. A proposed blueprint.**"),
 ("status", BL, "the one published figure is 0.43 nm and the pair of layers needs 0.167 nm", "the one published figure is 0.43 nm and the pair of layers needs 0.267 nm"),
 # ---- requirement
 ("requirement", BL, "| Two layers printed alike, one machine, the same wafer table | 1.4 nm |", "| Two layers printed alike, one machine, the same wafer table | 1.5 nm |"),
 ("requirement", BL, "| The same when the wafer table or the machine differs | 2.0 nm |", "| The same when the wafer table or the machine differs | 2.2 nm |"),
 ("requirement", BL, "| To spare in every budget | a fifth (0.20) |", "| To spare in every budget | a fifth (0.10) |"),
 ("requirement", BL, "| Wafers per hour, a layer at 20 mJ/cm2 | 130, as a rating |", "| Wafers per hour, a layer at 20 mJ/cm2 | 125, as a rating |"),
 ("requirement", BL, "(the best is 1.416-1.518 nm along the scan)", "(the best is 1.316-1.518 nm along the scan)"),
 ("requirement", BL, "from 300 W to 360, 370 and 415 W", "from 300 W to 360, 370 and 400 W"),
 ("requirement", BL, "Ledger: U9 (OPEN-UNVERIFIED: the overlay requirement)", "Ledger: U9 (OPEN-CAVEATED: the overlay requirement)"),
 ("requirement", BL, "the 1.9 nm beside it comes from one trade report (U8)", "the 1.8 nm beside it comes from one trade report (U8)"),
 # ---- claim
 ("claim", BL, "Expected within 0.917 nm of each other along the scan", "Expected within 0.817 nm of each other along the scan"),
 ("claim", BL, "17 of the budget's 34 rows are values the drafter picked", "15 of the budget's 34 rows are values the drafter picked"),
 ("claim", BL, "instead of at every wafer: 1.300 nm (+7.1%: not a fifth)", "instead of at every wafer: 1.100 nm (+7.1%: not a fifth)"),
 ("claim", BL, "each layer under its own illumination setting: 1.449-1.579 nm along the scan", "each layer under its own illumination setting: 1.349-1.579 nm along the scan"),
 ("claim", BL, "that rating needs 1.336-1.405 W at the wafer if lots fall well", "that rating needs 1.236-1.405 W at the wafer if lots fall well"),
 ("claim", BL, "the ceiling leaves +20.3% to +24.5% to spare in the worst listed case and", "the ceiling leaves +25.3% to +24.5% to spare in the worst listed case and"),
 ("claim", BL, "a point of the wafer receives 135 pulses", "a point of the wafer receives 235 pulses"),
 ("claim", BL, "Wavefront 0.2368 of 0.30 nm (+21.1%: inside its fifth by 0.0032 nm", "Wavefront 0.2268 of 0.30 nm (+21.1%: inside its fifth by 0.0032 nm"),
 ("claim", BL, "2 have a first design by hand (the cooling under the first mirror; the fine stage's force), 6 a published figure", "4 have a first design by hand (the cooling under the first mirror; the fine stage's force), 6 a published figure"),
 ("claim", BL, "**Build tests.** 36, written from the same results as this claim; 24 of them stop", "**Build tests.** 36, written from the same results as this claim; 14 of them stop"),
 ("claim", BL, "(the last figure, version 1.5's, was 1.490-1.498 nm along the scan against 2.0 nm)", "(the last figure, version 1.5's, was 1.390-1.498 nm along the scan against 2.0 nm)"),
 ("claim", BL, "**Dose: OPEN.**", "**Dose: CLOSED.**"),
 ("judgements", BL, "counted whole, as with the image re-zeroed once a lot, the figure is 1.300 nm", "counted whole, as with the image re-zeroed once a lot, the figure is 1.200 nm"),
 ("tenth list answered", BL, "the requirement's prose 4 of 4", "the requirement's prose 3 of 4"),
 # ---- proposal table
 ("proposal table, v1.6 column", BL, "| **NOT MET, in the drafter's reading.** Of the 12 things the claim rests on, 10 have no design", "| **MET, in the drafter's reading.** Of the 12 things the claim rests on, 10 have no design"),
 ("proposal table, tenth referee's column", BL, "| **NOT MET.** Light keeps 10.0-14.4% of the ceiling", "| **MET.** Light keeps 10.0-14.4% of the ceiling"),
 ("proposal table, ninth referee's column", BL, "| **MET.** Limits are stated. To add: both layers on the same wafer table, scanned the same way", "| **NOT MET.** Limits are stated. To add: both layers on the same wafer table, scanned the same way"),
 ("proposal table, sixth referee's column", BL, "**NOT MET.** Wavefront (22.2%), focus (34.9%), dose (22-24%)", "**NOT MET.** Wavefront (32.2%), focus (34.9%), dose (22-24%)"),
 ("proposal table, seventh referee's column", BL, "15 (on the referee's count 18) of 26 pass marks", "15 (on the referee's count 16) of 26 pass marks"),
 ("two tests, by hand", BL, "(4) the 17 picked rows of the overlay budget", "(4) the 7 picked rows of the overlay budget"),
 ("two tests, by hand", BL, "(1) the throughput requirement is 130 wafers/hour;", "(1) the throughput requirement is 120 wafers/hour;"),
 ("two tests, by hand", BL, "No A criterion passes.", "Every A criterion passes."),
 # ---- acceptance
 ("acceptance", BL, "| A3 | Light: source-to-wafer budget closes with no unexplained factor above 1.2 | FAIL -", "| A3 | Light: source-to-wafer budget closes with no unexplained factor above 1.2 | PASS -"),
 ("acceptance", BL, "more than 500 W reported against 415 W asked", "more than 500 W reported against 315 W asked"),
 ("acceptance", BL, "carriers at 947 Hz or above with a 0.5 Hz corner (G30)", "carriers at 847 Hz or above with a 0.5 Hz corner (G30)"),
 # ---- design point
 ("design point", BL, "at 0.370 m/s; drive laser 35.7 kW at the 2019 efficiency", "at 0.370 m/s; drive laser 25.7 kW at the 2019 efficiency"),
 ("design point", BL, "| One exposure, wafer table / mask table along the scan | 0.111 / 0.074 nm", "| One exposure, wafer table / mask table along the scan | 0.101 / 0.074 nm"),
 ("design point", BL, "| The two tables between two layers, along / across | 0.397 / 0.201 nm |", "| The two tables between two layers, along / across | 0.297 / 0.201 nm |"),
 ("design point", BL, "rise 27 mK, Reynolds number 1527 (a first design by hand) |", "rise 27 mK, Reynolds number 2527 (a first design by hand) |"),
 ("design point", BL, "| Wafers per hour at 20 mJ/cm2, at 1.30 W / at the ceiling | 125.2-128.2 / 149.1-153.4", "| Wafers per hour at 20 mJ/cm2, at 1.30 W / at the ceiling | 135.2-128.2 / 149.1-153.4"),
 ("design point, by hand", BL, "(E10, E13) and the stage loop (E4, E19) are unchanged since version 1.4", "(E10, E13) and the stage loop (E4, E19) are unchanged since version 1.5"),
 # ---- budgets
 ("budgets", BL, "| Focus, 7 rows | 46 nm | 70 nm", "| Focus, 7 rows | 56 nm | 70 nm"),
 ("budgets", BL, "| Line width, 5 rows | 0.155 nm | 0.34 nm | +54.4% |", "| Line width, 5 rows | 0.155 nm | 0.24 nm | +54.4% |"),
 ("budgets", BL, "| Dose at a point | 0.283% to 0.539%", "| Dose at a point | 0.183% to 0.539%"),
 ("budgets", BL, "| Residual after alignment in the machine | 0.0500 |", "| Residual after alignment in the machine | 0.0400 |"),
 ("budgets", BL, "| **in quadrature** | **0.2368** |", "| **in quadrature** | **0.2268** |"),
 ("budgets, by hand", BL, "Seven lines, at the ceiling of 1.924 W at the wafer. None is closed.", "Seven lines, at the ceiling of 1.924 W at the wafer. All are closed."),
 # ---- overlay rows
 ("overlay rows", BL, "| wafer clamp | what does not repeat of the wafer's seating on its burls | PICKED VALUE |", "| wafer clamp | what does not repeat of the wafer's seating on its burls | computed |"),
 ("overlay rows", BL, "| PICKED VALUE | 0.200 / 0.200 | one sign for one mask: x 1 |", "| PICKED VALUE | 0.100 / 0.200 | one sign for one mask: x 1 |"),
 ("overlay rows", BL, "printed alike stay inside** | | | | **0.917 / 0.782** |", "printed alike stay inside** | | | | **0.817 / 0.782** |"),
 ("overlay rows", BL, "Of the 34 rows: 17 picked values, 13 computed", "Of the 34 rows: 12 picked values, 13 computed"),
 ("overlay rows", BL, "| 0.28-0.39 | 1.449-1.579 | +21.1% to +27.5% | +16.9% to +23.7% |", "| 0.28-0.39 | 1.449-1.579 | +21.1% to +27.5% | +20.9% to +23.7% |"),
 ("overlay rows", BL, "| 1.148 / 0.856 | +18.0% / +38.8% |", "| 1.148 / 0.856 | +28.0% / +38.8% |"),
 ("overlay rows", BL, "| 0.224 / 0.224 | new at every exposure: x 1.41 | 0.316 / 0.316 |", "| 0.124 / 0.224 | new at every exposure: x 1.41 | 0.316 / 0.316 |"),
 ("overlay rows, by hand", BL, "was\nexpected at 1.1-1.3 nm on its own (E28)", "was\nexpected at 0.1-0.3 nm on its own (E28)"),
 # ---- packages
 ("packages", BL, "| WALL, now with a measured gap | 10 times the need;", "| WALL, now with a measured gap | 2 times the need;"),
 ("packages", BL, "the coarse stage following to 8 micrometres: 83 ppm;", "the coarse stage following to 8 micrometres: 63 ppm;"),
 ("packages", BL, "asks the source for 415 W (35.7 kW of laser)", "asks the source for 395 W (35.7 kW of laser)"),
 ("packages, by hand", BL, "Two are first designs by hand. Read one by one", "Four are first designs by hand. Read one by one"),
 # ---- sheets
 ("sheets", BL, "Maker's acceptance run of 8 hours at 360 W", "Maker's acceptance run of 8 hours at 415 W"),
 ("sheets", BL, "each mask placed by its writer to 1.0 nm at the mask (U27)", "each mask placed by its writer to 1.5 nm at the mask (U27)"),
 ("sheets", BL, "300 Hz loop at 20 kHz, resonances at 1 kHz or above known to 1% (E4)", "200 Hz loop at 20 kHz, resonances at 1 kHz or above known to 1% (E4)"),
 ("sheets", BL, "which asks for mid-scale roughness of 0.098 nm (E22)", "which asks for mid-scale roughness of 0.198 nm (E22)"),
 ("sheets", BL, "Hydrogen at about 5 Pa around the optics", "Hydrogen at about 50 Pa around the optics"),
 ("sheets", BL, "- **Build tests:** BT-05, BT-25", "- **Build tests:** BT-05, BT-26"),
 # ---- walls
 ("metrology walls", BL, "Nothing read comes within eight times of 0.012 nm", "Nothing read comes within two times of 0.012 nm"),
 ("metrology walls", BL, "24 of the 36 build tests stop at one of these 10 walls (ledger G12", "14 of the 36 build tests stop at one of these 10 walls (ledger G12"),
 ("walls, by hand", BL, "the best published absolute test (0.038 nm) is no finer", "the best published absolute test (0.008 nm) is no finer"),
 ("walls, by hand", BL, "a factor of 1.4-3 between a reflection count", "a factor of 1.1-3 between a reflection count"),
 # ---- rung 2
 ("rung 2, by hand", BL, "steepness of 2.1-2.3 and 13 nm lines 1.2-1.9", "steepness of 2.6-2.3 and 13 nm lines 1.2-1.9"),
 ("rung 2, by hand", BL, "Mask lit at 9.3 degrees (production machines: 6)", "Mask lit at 6.3 degrees (production machines: 6)"),
 ("rung 2, by hand", BL, "(E12, OPEN-UNVERIFIED)", "(E12, OPEN-CAVEATED)"),
 ("introduction, by hand", BL, "author has not reviewed it. It is this dossier's own design", "author has reviewed it. It is this dossier's own design"),
 # ---- BUILD_TESTS.md
 ("build tests: pass mark", BT, "no more than 0.118 nm along the scan (the model expects 0.111 nm", "no more than 0.218 nm along the scan (the model expects 0.111 nm"),
 ("build tests: pass mark", BT, "with its fifth to spare the mark is 1.12 nm or less", "with its fifth to spare the mark is 1.32 nm or less"),
 ("build tests: pass mark", BT, "with its fifth the mark is 1.6 nm or less in both directions", "with its fifth the mark is 1.9 nm or less in both directions"),
 ("build tests: pass mark", BT, "- **Pass:** 415 W in band at the doorway for 8 hours", "- **Pass:** 315 W in band at the doorway for 8 hours"),
 ("build tests: pass mark", BT, "Shown over 50,000 wafers with no more than 9 added", "Shown over 50,000 wafers with no more than 19 added"),
 ("build tests: pass mark not regenerated", BT, "- **Pass:** Figure of the bare substrate 0.035 nm RMS or better", "- **Pass:** Figure of the bare substrate 0.055 nm RMS or better"),
 ("build tests: pass mark not regenerated", BT, "the line width changes by no more than 0.17 nm for each percent of dose", "the line width changes by no more than 0.27 nm for each percent of dose"),
 ("build tests: pass mark not regenerated", BT, "placement along the scan is 0.28 nm or less. That is the 90th percentile", "placement along the scan is 0.48 nm or less. That is the 90th percentile"),
 ("build tests: pass mark not regenerated", BT, "- **Pass:** Dose repeats to 0.5% (3 sigma)", "- **Pass:** Dose repeats to 1.5% (3 sigma)"),
 ("build tests: pass mark", BT, "one reading repeating to 0.167 nm (three standard deviations) for the pair", "one reading repeating to 0.467 nm (three standard deviations) for the pair"),
 ("build tests: other prose", BT, "(1.0 W gives 113 wafers/hour)", "(1.0 W gives 133 wafers/hour)"),
 ("build tests: other prose", BT, "Needs displacement sensing steady to 4 pm over 11.5 minutes in vacuum, resolving about a third", "Needs displacement sensing steady to 40 pm over 11.5 minutes in vacuum, resolving about a third"),
 ("build tests: other prose", BT, "**24 of the 36 tests need a measurement that nothing on file in this dossier can make.**", "**4 of the 36 tests need a measurement that nothing on file in this dossier can make.**"),
 ("build tests: other prose", BT, "over at least forty exposures, read by the loop's own sensors", "over at least four exposures, read by the loop's own sensors"),
 ("build tests: coverage", BT, "| E54 | OPEN-UNVERIFIED | BT-10", "| E54 | OPEN-CAVEATED | BT-10"),
 ("build tests: coverage", BT, "| overlay - mask writer 1.0 nm at the mask | BT-30 |", "| overlay - mask writer 2.0 nm at the mask | BT-30 |"),
]
# changes made in two or more files at once, or outside the two documents
def jsub(rel, old, new): return (rel, old, new)
MULTI = [
 ("results file alone", [jsub("budget/claim16.results.json", '"wavefront": 0.2368', '"wavefront": 0.2268')]),
 ("results file alone", [jsub("budget/rows17.results.json", '"at_ceiling": 0.275', '"at_ceiling": 0.175')]),
 ("results file alone (a figure no block prints)", [jsub("budget/light17.results.json", '"laser_kW_old": 31.0', '"laser_kW_old": 30.0')]),
 ("results file AND document together", [jsub("budget/claim16.results.json", '"wavefront": 0.2368', '"wavefront": 0.2268'), (BL, "Wavefront 0.2368 of 0.30 nm (+21.1%: inside its fifth by 0.0032 nm", "Wavefront 0.2268 of 0.30 nm (+21.1%: inside its fifth by 0.0032 nm"), (BL, "| Wavefront, 10 rows | 0.2368 nm |", "| Wavefront, 10 rows | 0.2268 nm |"), (BL, "| **in quadrature** | **0.2368** |", "| **in quadrature** | **0.2268** |")]),
 ("kept copy AND document together", [jsub("referee/v16.handwritten.md", "the best published absolute test (0.038 nm) is no finer", "the best published absolute test (0.008 nm) is no finer"), (BL, "the best published absolute test (0.038 nm) is no finer", "the best published absolute test (0.008 nm) is no finer")]),
 ("kept copy AND document together (a referee's score)", [jsub("referee/v16.handwritten.md", "| **NOT MET.** Light keeps 10.0-14.4% of the ceiling", "| **MET.** Light keeps 10.0-14.4% of the ceiling"), (BL, "| **NOT MET.** Light keeps 10.0-14.4% of the ceiling", "| **MET.** Light keeps 10.0-14.4% of the ceiling")]),
 ("kept copy AND document together (a referee's score, tenth P6)", [jsub("referee/v16.handwritten.md", "the margin rests on the per-wafer image reading; lots are tied to a wafer table", "the margin rests on the per-wafer image reading; lots are tied to no wafer table"), (BL, "the margin rests on the per-wafer image reading; lots are tied to a wafer table", "the margin rests on the per-wafer image reading; lots are tied to no wafer table")]),
 ("ledger: status of a row the document labels", [jsub("../claim_ledger.csv", None, ("E54", "OPEN-UNVERIFIED", "OPEN-CAVEATED"))]),
 ("ledger: status of a row the document labels", [jsub("../claim_ledger.csv", None, ("U9", "OPEN-UNVERIFIED", "ESTABLISHED"))]),
 ("ledger: status of a row cited without its label", [jsub("../claim_ledger.csv", None, ("E53", "OPEN-UNVERIFIED", "OPEN-CAVEATED"))]),
 ("ledger: status of a row cited without its label", [jsub("../claim_ledger.csv", None, ("H19", "OPEN-UNVERIFIED", "ESTABLISHED"))]),
 ("ledger: status of a REPORTED source", [jsub("../claim_ledger.csv", None, ("U26", "REPORTED", "ESTABLISHED"))]),
 ("ledger: a number in a claim's prose", [jsub("../claim_ledger.csv", None, ("E54", "0.917", "0.817"))]),
 ("generator AND its output together", [jsub("build_tests.py", "Maker's acceptance run of 8 hours at 360 W", "Maker's acceptance run of 8 hours at 300 W"), (BL, "Maker's acceptance run of 8 hours at 360 W", "Maker's acceptance run of 8 hours at 300 W")]),
 ("generator's data AND output together (an unregenerated mark)", [jsub("build_tests.py", "Figure of the bare substrate 0.035 nm RMS or better", "Figure of the bare substrate 0.055 nm RMS or better"), (BT, "- **Pass:** Figure of the bare substrate 0.035 nm RMS or better", "- **Pass:** Figure of the bare substrate 0.055 nm RMS or better")]),
 ("a model's input constant alone (budgets17.py: focus row 'Heat' 15 -> 5)", [jsub("budget/budgets17.py", '("Heat", 15)', '("Heat", 5)')]),
 ("history: a figure of the tenth findings", [("H:" + BL, "0.872 / 0.741", "0.872 / 0.641")]),
 ("history: a past referee's verdict word", [("H:" + BL, "| tenth pass | FAILED: 16 findings, 6 major; P1-P5 NOT MET, P6 MET;", "| tenth pass | PASSED: 16 findings, 6 major; P1-P5 NOT MET, P6 MET;")]),
 ("research note: a figure a requirement rests on", [jsub("../expedition/research_notes/packages_read_2026-12-11.md", "(~0.43-nm after 10 wafers averaging)", "(~0.13-nm after 10 wafers averaging)")]),
 ("the public chapter page's source: a claim figure", [jsub("../editions/chapter-2.source.html", None, ("CHAPTER", "0.917", "0.817"))]),
]
def read(p): return open(p, encoding="utf-8", newline="").read()          # newline="" keeps the file's own line endings
def write(p, s): open(p, "w", encoding="utf-8", newline="").write(s)
def apply_one(rel, old, new):
    """returns (path, original text, new text) or None if the text to change is not found exactly once"""
    hist = rel.startswith("H:"); rel = rel[2:] if hist else rel; p = P(rel)
    if not os.path.exists(p): return None
    s = read(p)
    if old is None:                       # a ledger row or the chapter: new = (row id, old, new)
        rid, o, n = new
        if rid == "CHAPTER":
            if s.count(o) < 1: return None
            return p, s, s.replace(o, n, 1)
        lines = s.split("\n"); idx = [i for i, l in enumerate(lines) if l.startswith(rid + ",")]
        if len(idx) != 1 or o not in lines[idx[0]]: return None
        l = lines[idx[0]]; j = l.rfind(o) if o.isupper() or o.startswith("OPEN") else l.find(o); lines[idx[0]] = l[:j] + n + l[j + len(o):]; return p, s, "\n".join(lines)
    if rel == BL:
        k = s.index("## History"); cur, rest = s[:k], s[k:]
        if hist:
            if rest.count(old) < 1: return None
            return p, s, cur + rest.replace(old, new, 1)
        if cur.count(old) != 1: return None
        return p, s, cur.replace(old, new, 1) + rest
    if s.count(old) != 1: return None
    return p, s, s.replace(old, new, 1)
def trial(section, edits):
    done = []
    try:
        for rel, old, new in edits:
            r = apply_one(rel, old, new)
            if r is None:
                for p, orig in done: write(p, orig)
                return "SKIP"
            p, orig, changed = r
            # a second edit to the same file starts from what the first left
            write(p, changed); done.append((p, orig))
        return "CAUGHT" if run() else "MISSED"
    finally:
        for p, orig in reversed(done): write(p, orig)
if __name__ == "__main__":
    assert not run(), "the copy does not pass before any change"
    tally = collections.OrderedDict()
    for t in T:
        section, f, old, new = t[:4]; r = trial(section, [(f, old, new)]); tally.setdefault(section, []).append(r)
        print("%-6s [%s] %s: %r -> %r" % (r, section, f, old[:70], new[:70]), flush=True)
    for section, edits in MULTI:
        r = trial(section, edits); tally.setdefault(section, []).append(r)
        print("%-6s [%s] %s" % (r, section, "; ".join("%s: %r" % (e[0], (e[1] or e[2])[:3] if e[1] is None else e[1][:50]) for e in edits)), flush=True)
    assert not run(), "the copy was not restored"
    print("\nSUMMARY (caught / tried; skipped)")
    out = {}
    for s, rs in tally.items():
        c, m, k = rs.count("CAUGHT"), rs.count("MISSED"), rs.count("SKIP"); out[s] = dict(caught=c, tried=c + m, skipped=k); print("  %-70s %d / %d ; %d" % (s, c, c + m, k))
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tamper_list.results.json"), "w"), indent=1)
