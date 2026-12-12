#!/usr/bin/env python3
"""Chain 10 run 6: the checker reads two places it did not read before (eleventh referee pass, finding 17).

 1. THE PUBLIC CHAPTER PAGE, editions/chapter-2.source.html: the key figures of the paragraphs written since the eleventh review
    (each begins 'Since that review:') against the results files they were written from.
 2. THE NEWEST LEDGER ROWS (E61-E66, G32-G36, H20, H21): numbers inside their prose against the same results files.
Each entry below names a place, a figure and how that figure is formed from a results file; check() forms the figure again and looks
for it in the place, as a whole number (not as part of a longer one). It is a list of KEY figures, not every number in the text: a
figure that is not listed here is not guarded. Used by consistency.py, which also changes one figure in a copy of each place to show
that the change is caught. python3 pubcheck17.py prints what it finds."""
import os, re, json, csv
HERE = os.path.dirname(os.path.abspath(__file__))
def _r(p): return json.load(open(HERE + '/' + p))
def results():
    return dict(L20=_r('budget/light20.results.json'), P20=_r('imaging/poles20.results.json'), NR=_r('budget/noread17.results.json'), SD=_r('budget/seeds17.results.json'), FX=_r('imaging/fixed20.results.json'),
                PR=_r('budget/pair20.results.json'), LF=_r('heat/leaf20.results.json'), HD=_r('budget/hand20.results.json'), DC=_r('budget/docs20.results.json'), C17=_r('budget/claim17.results.json'), T12=_r('budget/twelfth17.results.json'))
f2 = lambda v: "%.2f" % v; f3 = lambda v: "%.3f" % v; r3 = lambda v: "%.3f-%.3f" % tuple(v); r2 = lambda v: "%.2f-%.2f" % tuple(v)
def _ratio(R):
    ra = R["FX"]["ratio_new_to_old"]; return "%.2f-%.2f" % (min(min(ra["along"][k]) for k in ("calibrated", "bow", "order8", "at17")), max(max(ra["along"][k]) for k in ("calibrated", "bow", "order8", "at17")))
_al = lambda R: R["PR"]["cases"]["along"]["at17"]; _ax = lambda R: R["PR"]["cases"]["across"]["at17"]; _mk = lambda R, k: R["SD"]["marks"][k]["set_on_four_lots"]
CHAPTER = [
 ("Where it stands now. Version 1.7 failed its twelfth hostile review", [("a whole lot, along the scan", lambda R: f3(R["T12"]["lot"]["like"][0])), ("a whole lot, across the scan", lambda R: f3(R["T12"]["lot"]["like"][1])), ("the lot's wafers", lambda R: "%d" % R["T12"]["lot"]["wafers"]), ("the picked rows", lambda R: "%d" % R["T12"]["picked_rows"]),
                                                                    ("picked rows a tenth larger, along", lambda R: f3(R["T12"]["picked"]["1.10"][0])), ("picked rows a tenth larger, across", lambda R: f3(R["T12"]["picked"]["1.10"][1])), ("the listed light factors", lambda R: f3(R["T12"]["chain"]["listed_percent"])), ("the figures rerun", lambda R: "%d" % R["T12"]["compared"])]),
 ("Version 1.7, as written before its twelfth review. The working document is at version 1.7", [("layers alike along the scan", lambda R: f3(R["SD"]["budget"]["position_new"][0])), ("layers alike across the scan", lambda R: f3(R["SD"]["budget"]["position_new"][1])), ("the picked rows", lambda R: "%d" % R["C17"]["counts"]["by_status"]["ALLOWANCE"]), ("the rows", lambda R: "%d" % R["C17"]["counts"]["rows"]),
                                                                    ("the whole pair along the scan", lambda R: r3(R["PR"]["cases"]["along"]["at17"]["p90"]["whole"])), ("the illuminator's allotted share", lambda R: "%.0f" % R["L20"]["floor"]["allocation_percent"])]),
 ("Since that review: the light, counted once.", [("the need in the worst listed case, lower", lambda R: f2(R["L20"]["needed"]["worst"][0])), ("the need in the worst listed case, upper", lambda R: f2(R["L20"]["needed"]["worst"][1])), ("the old poles' ceiling", lambda R: f2(R["L20"]["cases"]["B1"]["end_W"][0]))]),
 ("Since that review: the reading at every wafer, used as published.", [("the published figure", lambda R: f2(R["NR"]["chosen"]["noise_nm"])), ("layers alike along the scan", lambda R: f2(R["NR"]["chosen"]["like"][0])), ("layers alike across the scan", lambda R: f2(R["NR"]["chosen"]["like"][1])),
                                                                         ("the reading a fifth would need", lambda R: f2(R["NR"]["for_a_fifth"]["one_reading_nm"])), ("the gap", lambda R: "%.1f" % R["NR"]["for_a_fifth"]["gap"])]),
 ("Since that review: the wafer and mask tables, run a thousand times.", [("the row along the scan", lambda R: f2(R["SD"]["budget"]["row_new"][0])), ("the row across the scan as it was", lambda R: f2(R["SD"]["budget"]["row_was"][1])), ("layers alike across the scan", lambda R: f2(R["SD"]["budget"]["position_new"][1])),
                                                                           ("the wafer table in one exposure", lambda R: f2(R["SD"]["figures"]["wafer"]["mean3"]))]),
 ("Since that review: the real pair of layers, counted in one place.", [("the ratio to the old poles", _ratio), ("the machine's part along the scan", lambda R: r3(_al(R)["p90"]["machine_part"])), ("the machine's part across the scan", lambda R: r3(_ax(R)["p90"]["machine_part"])), ("the whole pair along the scan", lambda R: r3(_al(R)["p90"]["whole"])),
                                                                         ("the whole pair across the scan", lambda R: r3(_ax(R)["p90"]["whole"])), ("every condition at its limit", lambda R: r3(_al(R)["joint"]["whole"])), ("no fixed difference, the machine's part", lambda R: f3(R["PR"]["no_fixed_term"]["along"]["machine_part"])), ("no fixed difference, the whole pair", lambda R: r3(R["PR"]["no_fixed_term"]["along"]["whole"]))]),
 ("Since that review: the heaters that keep the mirrors in shape", [("heat carried, fresh", lambda R: "%.1f" % R["LF"]["leaf"]["carried_W"]), ("zone steadiness, leaf", lambda R: "%.1f" % R["LF"]["leaf"]["zone_mW"]), ("zone steadiness, round", lambda R: "%.1f" % R["LF"]["round_v16"]["zone_mW"]), ("the independent check", lambda R: "%.2f" % R["LF"]["green_check"]["worst_percent"]),
                                                                     ("the first mirror at the end of life", lambda R: "%.1f" % (100 * (R["LF"]["end_of_life"]["load_factors"][0] - 1))), ("heat carried at the end of life", lambda R: "%.1f" % R["LF"]["end_of_life"]["state"]["carried_W"]), ("zone steadiness at the end of life", lambda R: "%.1f" % R["LF"]["end_of_life"]["state"]["zone_mW"]),
                                                                     ("the drop from glass to water, lower", lambda R: "%d" % R["HD"]["cooling"]["on_file"]["drop_mean_mK"]), ("the drop from glass to water, upper", lambda R: "%d" % R["HD"]["cooling"]["on_file"]["drop_developed_mK"][1]), ("the stiffness left", lambda R: "%d" % R["HD"]["fine_stage"]["stiffness_left_linear_N_m"])]),
 ("Since that review: what a builder would now read.", [("the wafer table's mark", lambda R: f3(_mk(R, "wafer"))), ("the pair's mark along the scan", lambda R: f3(_mk(R, "pair_along"))), ("the gas, lower", lambda R: f2(R["DC"]["gas"]["total_Pa_m3_s"][0])), ("the gas, upper", lambda R: f2(R["DC"]["gas"]["total_Pa_m3_s"][1])),
                                                         ("layers alike along the scan", lambda R: f3(R["SD"]["budget"]["position_new"][0])), ("layers alike across the scan", lambda R: f3(R["SD"]["budget"]["position_new"][1]))])]
LEDGER = [
 ("E61", [("layers alike along", lambda R: f3(R["NR"]["chosen"]["like"][0])), ("layers alike across", lambda R: f3(R["NR"]["chosen"]["like"][1])), ("one reading for a fifth", lambda R: f2(R["NR"]["for_a_fifth"]["one_reading_nm"])), ("one reading a wafer, along", lambda R: f3(R["NR"]["cases"]["R1"]["like"][0]))]),
 ("G33", [("layers alike along", lambda R: f3(R["NR"]["chosen"]["like"][0])), ("one reading for a fifth", lambda R: f2(R["NR"]["for_a_fifth"]["one_reading_nm"])), ("the frame factor", lambda R: f2(R["NR"]["for_a_fifth"]["frame_factor"]))]),
 ("E62", [("wafer, one exposure", lambda R: f3(R["SD"]["figures"]["wafer"]["mean3"])), ("after the step", lambda R: f3(R["SD"]["figures"]["step"]["mean3"])), ("row along", lambda R: f3(R["SD"]["budget"]["row_new"][0])), ("row across", lambda R: f3(R["SD"]["budget"]["row_new"][1])),
          ("mark, wafer", lambda R: f3(_mk(R, "wafer"))), ("mark, step", lambda R: f3(_mk(R, "step"))), ("mark, mask", lambda R: f3(_mk(R, "mask"))), ("mark, pair along", lambda R: f3(_mk(R, "pair_along"))), ("layers alike, along", lambda R: f3(R["SD"]["budget"]["position_new"][0])), ("layers alike, across", lambda R: f3(R["SD"]["budget"]["position_new"][1]))]),
 ("G34", [("mark, wafer", lambda R: f3(_mk(R, "wafer"))), ("mark, pair along", lambda R: f3(_mk(R, "pair_along"))), ("row across", lambda R: f3(R["SD"]["budget"]["row_new"][1]))]),
 ("E63", [("the ratio to the old poles", _ratio), ("17 places, 90th percentile", lambda R: r2(R["FX"]["new"]["range"]["along"]["at17"]["machine3_p90"]))]),
 ("E64", [("machine's part along", lambda R: r3(_al(R)["p90"]["machine_part"])), ("whole pair along", lambda R: r3(_al(R)["p90"]["whole"])), ("machine's part across", lambda R: r3(_ax(R)["p90"]["machine_part"])), ("joint case", lambda R: r3(_al(R)["joint"]["whole"])), ("no fixed difference", lambda R: r3(R["PR"]["no_fixed_term"]["along"]["whole"]))]),
 ("G35", [("machine's part along", lambda R: r3(_al(R)["p90"]["machine_part"])), ("whole pair along", lambda R: r3(_al(R)["p90"]["whole"]))]),
 ("E60", [("the illuminator for a fifth", lambda R: "%.1f" % R["L20"]["floor"]["for_a_fifth_percent"]), ("the bare need", lambda R: "%.1f" % R["L20"]["floor"]["bare_need_percent"])]),
 ("G32", [("the illuminator for a fifth", lambda R: "%.1f" % R["L20"]["floor"]["for_a_fifth_percent"])]),
 ("H20", [("heat carried", lambda R: "%.1f" % R["LF"]["round_corners_enlarged"]["carried_W"]), ("zone steadiness", lambda R: "%.1f" % R["LF"]["round_corners_enlarged"]["zone_mW"])]),
 ("H21", [("heat carried, fresh", lambda R: "%.1f" % R["LF"]["leaf"]["carried_W"]), ("zone steadiness, leaf", lambda R: "%.1f" % R["LF"]["leaf"]["zone_mW"]), ("zone light, leaf", lambda R: "%.2f" % R["LF"]["leaf"]["know_linear_percent"]), ("wavefront, leaf", lambda R: "%.4f" % R["LF"]["leaf"]["wavefront"]),
          ("heat carried at the end of life", lambda R: "%.1f" % R["LF"]["end_of_life"]["state"]["carried_W"]), ("zone steadiness at the end of life", lambda R: "%.1f" % R["LF"]["end_of_life"]["state"]["zone_mW"]), ("zone light at the end of life", lambda R: "%.2f" % R["LF"]["end_of_life"]["state"]["know_linear_percent"])]),
 ("G36", [("heat carried at the end of life", lambda R: "%.1f" % R["LF"]["end_of_life"]["state"]["carried_W"]), ("zone steadiness at the end of life", lambda R: "%.1f" % R["LF"]["end_of_life"]["state"]["zone_mW"]), ("the stiffness left", lambda R: "%d" % R["HD"]["fine_stage"]["stiffness_left_linear_N_m"])]),
 ("E65", [("the drop, developed, lower", lambda R: "%d" % R["HD"]["cooling"]["on_file"]["drop_developed_mK"][0]), ("the drop, developed, upper", lambda R: "%d" % R["HD"]["cooling"]["on_file"]["drop_developed_mK"][1]), ("the stiffness left", lambda R: "%d" % R["HD"]["fine_stage"]["stiffness_left_linear_N_m"]), ("Reynolds number", lambda R: "%d" % R["HD"]["cooling"]["on_file"]["reynolds"])]),
 ("E66", [("the gas, lower", lambda R: f2(R["DC"]["gas"]["total_Pa_m3_s"][0])), ("the gas, upper", lambda R: f2(R["DC"]["gas"]["total_Pa_m3_s"][1])), ("once a lot, corrected", lambda R: f3(R["DC"]["once_a_lot"]["corrected"][0])), ("once a lot, as on file", lambda R: f3(R["DC"]["once_a_lot"]["as_on_file"][0]))])]
def has(text, s): return re.search(r"(?<![\d.])" + re.escape(s) + r"(?!\d)", text) is not None
def paragraph(chapter, start):
    i = chapter.find("<p>" + start)
    if i < 0: return None
    return chapter[i:chapter.index("</p>", i)]
def check(chapter, ledger, R=None):
    """chapter: the text of editions/chapter-2.source.html; ledger: {id: claim text}. Returns (number of figures looked for, list of problems)."""
    R = results() if R is None else R; out = []; n = 0
    for start, figs in CHAPTER:
        p = paragraph(chapter, start)
        if p is None: out.append("chapter page: no paragraph begins '%s'" % start); continue
        for name, f in figs:
            n += 1; s = f(R)
            if not has(p, s): out.append("chapter page, '%s': %s, %s by the results, is not in the paragraph" % (start[:60], name, s))
    for rid, figs in LEDGER:
        if rid not in ledger: out.append("ledger: no row %s" % rid); continue
        for name, f in figs:
            n += 1; s = f(R)
            if not has(ledger[rid], s): out.append("ledger row %s: %s, %s by the results, is not in the row" % (rid, name, s))
    return n, out
NUM = re.compile(r"(?<![A-Za-z0-9.\-])(\d+(?:\.\d+)?)(?![A-Za-z0-9])")
def measure(chapter, ledger, R=None):
    """How much of those places the list guards: every number in each listed paragraph and row is changed in turn (its last digit moved
    by three), one at a time, and check() is asked again. Returns {"chapter": (caught, tried), "ledger": (caught, tried)}."""
    R = results() if R is None else R; out = {}
    def turn(text, redo):
        c = t = 0
        for m in NUM.finditer(text):
            tok = m.group(1); v = text[:m.start(1)] + tok[:-1] + str((int(tok[-1]) + 3) % 10) + text[m.end(1):]; t += 1; c += bool(redo(v))
        return c, t
    c = t = 0
    for start, _ in CHAPTER:
        p = paragraph(chapter, start)
        if p is None: continue
        a, b = turn(p[len("<p>" + start):], lambda v: check(chapter.replace(p, "<p>" + start + v, 1), ledger, R)[1]); c += a; t += b
    out["chapter"] = (c, t); c = t = 0
    for rid, _ in LEDGER:
        if rid not in ledger: continue
        a, b = turn(ledger[rid], lambda v: check(chapter, {**ledger, rid: v}, R)[1]); c += a; t += b
    out["ledger"] = (c, t); return out
if __name__ == "__main__":
    ch = open(HERE + '/../editions/chapter-2.source.html', encoding='utf-8').read(); led = {r[0]: r[1] for r in csv.reader(open(HERE + '/../claim_ledger.csv', encoding='utf-8', newline=''))}
    n, out = check(ch, led); print("%d figures looked for; %d not found" % (n, len(out))); [print("  ", o) for o in out]
    m = measure(ch, led); print("one number changed at a time: chapter paragraphs %d of %d noticed; ledger rows %d of %d noticed" % (*m["chapter"], *m["ledger"]))
