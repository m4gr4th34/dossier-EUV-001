#!/usr/bin/env python3
"""Chapter 2: recomputes the 17 nm candidate's headline numbers from the scripts that own them, reads the budget
TABLES of BLUEPRINT.md row by row against those scripts and data (and proves on a corrupted copy that it would
notice a changed row), and checks that the file does not still present older values as current. Also recomputes every 'if it fails' figure quoted in the build tests.
Exit status 1 on any disagreement."""
import sys, math, re
HERE = __file__.rsplit('/', 1)[0] if '/' in __file__ else '.'
for d in ('budget', 'light', 'throughput', 'imaging', 'optics', 'heat'): sys.path.insert(0, HERE + '/' + d)
import overlay17 as OV, budget as LB
bad = []
def need(cond, msg):
    print(("ok   " if cond else "FAIL ") + msg)
    if not cond: bad.append(msg)
v = [r[1] for r in OV.ROWS]; q = math.sqrt(sum(x * x for x in v)); T = OV.TARGET
w, sp = LB.wph(1.30, 200.0); w30, _ = LB.wph(1.30, 300.0); w_res, v_res = LB.wph(1.30 * 1.2, 200.0)
wf = lambda fin, extra=(0.024, 0.05, 0.035, 0.035): math.sqrt(0.10 ** 2 + 6 * (2 * fin) ** 2 + sum(e * e for e in extra))   # fin: the finished mirror (substrate and coating in quadrature)
foc = lambda terms=(20, 30, 15, 1, 10, 15, 15): math.sqrt(sum(t * t for t in terms))
ovl = lambda **ch: math.sqrt(sum((ch.get(r[0], r[1])) ** 2 for r in OV.ROWS))
known = 0.67 ** 10 * 0.65 * 0.80 * 0.97 * 0.95 * 0.90
H = {  # headline numbers: value, text that must appear in BLUEPRINT.md
 "overlay in quadrature": (q, "0.77"), "overlay target": (T, "1.18"), "overlay plain sum": (sum(v), "2.57"),
 "wafers/hour at 20 mJ/cm2": (w, "136"), "at 30 mJ/cm2": (w30, "109"), "scan speed": (sp, "0.25 m/s"), "wafers/hour with the source reserve": (w_res, "148"),
 "wavefront total": (wf(0.04), "0.23"), "focus total": (foc(), "46"), "geometry needed": (1.30 / 250 / known, "0.66"), "pulses per point": (1e-3 / sp * 5e4, "200"),
}
print("HEADLINE NUMBERS, recomputed, and present in BLUEPRINT.md")
B = open(HERE + '/BLUEPRINT.md', encoding='utf-8').read()
for k, (val, txt) in H.items():
    num = float(re.sub(r"[^0-9.]", "", txt)); need(abs(val - num) <= 0.006 * max(1, abs(num)) + (0.5 if num > 20 else 0.005) and txt in B, "%s = %.4g, written as '%s'" % (k, val, txt))
print("\nOLDER VALUES that must not be presented as current in BLUEPRINT.md")
STALE = ["135-170 wafers", "0.24-0.31 m/s", "15-30 m/s2", "figure of order 0.05 nm", "Three hostile-referee passes", "illuminator in outline only", "requirements without designs", "hood not designed", "Status: NOT A BLUEPRINT"]
for sline in STALE: need(sline not in B, "'%s' absent" % sline)
for line in B.split("\n"):
    if re.search(r"0\.90 (nm )?against 0\.9|2 mm strip|150-290", line) and not re.search(r"WITHDRAWN|earlier|supersed|older|v0\.|was |instead of", line): need(False, "stale figure presented as current: " + line[:110])
print("\n'IF IT FAILS' FIGURES quoted in build_tests.py")
BT = open(HERE + '/build_tests.py', encoding='utf-8').read()
def quoted(val, txt, what, tol=0.6):
    m = re.match(r"[0-9]+(?:\.([0-9]+))?", txt); num = float(m.group(0)); dec = len(m.group(1) or "")
    need(abs(val - num) <= tol * 10 ** (-dec) and txt in BT, "%s: %.4g, quoted as '%s'" % (what, val, txt))
quoted(LB.wph(1.0, 200.0)[0], "118 wafers/hour", "1.0 W at the wafer")
quoted(100 * 0.66 / 1.2, "55%", "geometry the 20% reserve absorbs")
quoted(LB.wph(1.30 * 0.81, 200.0)[0], "122 wafers/hour", "a membrane with no reserve left")
quoted(100 * (1 - wf(0.05) / 0.30), "8%", "sharpness margin at 0.05 nm mirrors")
quoted(100 * (1 - wf(math.hypot(0.035, 0.04)) / 0.30), "4%", "sharpness margin with coatings of 0.04 nm")
quoted(0.04 * 1.68, "0.07 nm", "pattern position uncertainty with a 0.04 nm wavefront sensor")
quoted(wf(0.06), "0.32 nm", "wavefront total at 0.06 nm mirrors")
trap = [i / 30 for i in range(1, 31)] + [1.0] * 143 + [i / 30 for i in range(29, -1, -1)]
quoted(math.sqrt((300 * LB.dose_noise(trap, 0.02)) ** 2 + 0.2 ** 2), "0.48%", "dose repeatability at 2% pulse noise")
quoted(100 * (1 - ovl(**{"mirror drift between calibrations": 0.56}) / T), "23%", "overlay margin with mirror drift doubled", 1.0)
quoted(100 * (1 - ovl(**{"mask height, 16 nm at the mask": 0.27 * 1.5}) / T), "30%", "overlay margin with 24 nm of mask height", 1.0)
quoted(w - 3600 / (3600 / w + 96 * 0.010), "5 wafers/hour", "10 ms more settling per field", 1.0)
quoted(w - 3600 / (3600 / w + 1.0), "5 wafers/hour", "one second more per exchange", 1.0)
quoted(100 * 0.92 / T, "78%", "uncooled wafer heating as a share of the target", 1.0)
quoted(foc((20, 45, 15, 1, 10, 15, 15)), "57 nm", "focus with 45 nm of wafer flatness")
quoted(2.46 * math.exp(-2 * math.pi ** 2 * 16 / 34.0 ** 2), "1.87", "steepness after a 4 nm blur")
need(foc((40, 30, 15, 1, 10, 15, 15)) < 70 and foc((20, 30, 15, 1, 10, 15, 30)) < 70, "height sensing or best focus can each double and stay inside 70 nm")
quoted(100 * (1 - foc((20, 45, 15, 1, 10, 15, 15)) / 70), "19%", "focus margin with 45 nm of wafer flatness", 1.0)
need(math.sqrt(3 * 0.162 ** 2 + 0.044 ** 2 + 0.014 ** 2) < 0.34, "dose, evenness and flare can all double and stay inside 0.34 nm")
need(26 * math.pi * 0.0625 * 0.131 / (math.pi * 0.2 ** 2 * 5) > 1.0, "a 0.4 mm plasma still fits the poles (%.2f times)" % (26 * math.pi * 0.0625 * 0.131 / (math.pi * 0.2 ** 2 * 5)))
# ---------------- tables of BLUEPRINT.md, row by row, against the scripts and data that own them ----------------
import budgets17 as BU
def num(cell):
    m = re.search(r"[0-9]+(?:\.[0-9]+)?", cell.replace("**", "").replace(">=", "")); return float(m.group(0)) if m else None
def table_after(text, marker):
    i = text.index(marker); rows = []
    for line in text[i:].split("\n")[1:]:
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if not set(cells[0]) <= set("-: "): rows.append(cells)
        elif rows: break
    return rows[1:]                                   # drop the header row
def tables(text):
    out = []
    def cmp(what, got, want, tol):
        if got is None or abs(got - want) > tol: out.append("%s: the file says %s, the owning data says %.4g" % (what, got, want))
    def rows_against(marker, data, col, tol, total=None, ttol=None):
        rows = table_after(text, marker); body = [r for r in rows if not r[0].startswith("**")]; tot = [r for r in rows if r[0].startswith("**")]
        if len(body) != len(data): out.append("%s: %d rows in the file, %d in the owning data" % (marker, len(body), len(data))); return
        for r, (name, val) in zip(body, data):
            if val is not None: cmp("%s / %s" % (marker[:28], r[0][:40]), num(r[col]), val, tol)
        if total is not None: cmp("%s / total" % marker[:28], num(tot[0][col]) if tot else None, total, ttol)
    rows_against("Wavefront, for sharpness", BU.WAVEFRONT, 1, 0.006, BU.rss(BU.WAVEFRONT), 0.006)
    rows_against("Focus (nm, added in quadrature", BU.FOCUS, 1, 0.01, BU.rss(BU.FOCUS), 0.6)
    m = re.search(r"half-range (\d+) nm: the 5th-percentile range of (\d+) nm", text)
    if not m: out.append("focus half-range line not found")
    else: cmp("focus / half-range", float(m.group(1)), BU.IMAGE["range_p5"] / 2, 0.01); cmp("focus / range", float(m.group(2)), BU.IMAGE["range_p5"], 0.01)
    rows_against("Overlay between two machines", [(r[0], r[1]) for r in OV.ROWS], 1, 0.001, q, 0.006)
    rows_against("Light, doorway to wafer", BU.LIGHT, 1, 0.0011)
    lt = table_after(text, "Light, doorway to wafer"); cmp("light / geometry", num([r for r in lt if "geometry" in r[0]][0][1]), BU.geometry(), 0.006)
    cmp("light / at the wafer", num([r for r in lt if r[0].startswith("**")][0][1].split("=")[1]), BU.WAFER_W, 0.001)
    m = re.search(r"pulse noise ([0-9.]+)% -> ([0-9.]+)%; energy sensor\s+([0-9.]+)%; total ([0-9.]+)% of an allowed ([0-9.]+)%", text)
    if not m: out.append("dose line not found")
    else:
        for what, got, want in (("pulse noise", m.group(1), BU.DOSE["pulse_noise"]), ("dose at a point", m.group(2), BU.DOSE["at_point"]), ("energy sensor", m.group(3), BU.DOSE["sensor"]), ("dose total", m.group(4), math.hypot(BU.DOSE["at_point"], BU.DOSE["sensor"])), ("dose allowed", m.group(5), BU.DOSE["allowed"])): cmp("dose / " + what, float(got), want, 0.006)
    m = re.search(r"allowance ([0-9.]+) = 2%\): dose ([0-9.]+),\s+evenness along the strip ([0-9.]+), flare variation ([0-9.]+), focus ([0-9.]+), jitter\s+([0-9.]+) -> ([0-9.]+)", text)
    if not m: out.append("line-width line not found")
    else:
        cmp("line width / allowance", float(m.group(1)), BU.LINEWIDTH_ALLOWED, 0.001)
        for (name, val), got in zip(BU.LINEWIDTH, m.groups()[1:6]): cmp("line width / " + name, float(got), val, 0.0006)
        cmp("line width / total", float(m.group(7)), BU.rss(BU.LINEWIDTH), 0.006)
    return out
print("\nTABLES of BLUEPRINT.md, row by row, against overlay17.py and budgets17.py")
probs = tables(B)
for pr in probs: need(False, pr)
need(not probs, "wavefront, focus, overlay, light, dose and line-width rows all agree with their owning data")
# self-test: the check must FAIL on a copy that has been changed in four places
changes = [("| **In quadrature** | **0.77**", "| **In quadrature** | **0.97**"), ("| **Total** | **46**", "| **Total** | **66**"), ("| Wafer height measurement | 20 |", "| Wafer height measurement | 50 |"), ("each, counted twice | 0.17 |", "each, counted twice | 0.27 |")]
for old, new in changes:
    need(B.count(old) == 1 and len(tables(B.replace(old, new))) >= 1, "self-test: changing '%s' to '%s' is caught" % (old[-12:].strip(), new[-12:].strip()))
# ---------------- chain 4, run 3: figures from the slow models, read from the results each script last wrote ----------------
import json, hashlib
def results(path):
    d = json.load(open(HERE + '/' + path)); src = path.replace('.results.json', '.py')
    need(d["script_sha256"] == hashlib.sha256(open(HERE + '/' + src, 'rb').read()).hexdigest(), "%s was written by the present %s (re-run the script if this fails)" % (path, src)); return d
print("\nRUN-3 FIGURES in BLUEPRINT.md and build_tests.py against the results the models last wrote")
SH, MI, CO, PL, FR = (results(p) for p in ('imaging/shift17.results.json', 'heat/mirror.results.json', 'optics/coating17.results.json', 'heat/plates17.results.json', 'budget/frame17.results.json'))
def inboth(val, txt, what, tol=0.6, where=None):
    m = re.search(r"[0-9][0-9,]*(?:\.([0-9]+))?", txt); num = float(m.group(0).replace(",", "")); dec = len(m.group(1) or "")
    need(abs(val - num) <= tol * 10 ** (-dec) and txt in (B if where is None else where), "%s: %.4g, written as '%s'" % (what, val, txt))
f2, f3 = SH["asbuilt_f2"], SH["asbuilt_f3"]
inboth(SH["slope"]["Z10"], "6.5 nm", "pattern shift per nm of trefoil"); inboth(SH["coma"], "0.76 nm", "per nm of coma"); inboth(SH["equal_weights"], "1.68", "equal weights")
inboth(SH["drift_extra_nm"], "0.0005 nm", "pattern-dependent shift from rigid drift"); need(SH["shapes_reached"] == 4 and "four shapes" in B, "mirror movements reach four shapes")
inboth(SH["align_before"], "0.319", "pattern shift before alignment"); inboth(SH["align_after"], "0.316", "after alignment")
lo_c, hi_c = sorted((f2["c"], f3["c"])); lo_r, hi_r = sorted((f2["res1"], f3["res1"])); two = lambda x: 3 * math.sqrt(2) * x
need(abs(lo_c - 0.42) < 0.006 and abs(hi_c - 0.44) < 0.006 and "0.42-0.44 nm" in B, "as-built pattern shift per machine 0.42-0.44 nm")
need(abs(lo_r - 0.21) < 0.006 and abs(hi_r - 0.23) < 0.006 and "0.21-0.23 nm" in B and "0.21-0.23 nm" in BT, "after an offset and a rotation 0.21-0.23 nm")
need(abs(two(lo_r) - 0.9) < 0.06 and abs(two(hi_r) - 1.0) < 0.06 and "0.9 to 1.0 nm at 3 sigma" in B and "0.9 to 1.0 nm at 3 sigma" in BT, "two machines, 3 sigma, after offset and rotation: %.2f to %.2f nm, written as 0.9 to 1.0" % (two(lo_r), two(hi_r)))
inboth(two(max(f2["res0"], f3["res0"])), "1.2 nm with", "with the offset alone, upper end")
inboth(max(f2["mirror_needed"], f3["mirror_needed"]), "about 0.012 nm", "mirror figure that would fit one share")
need(abs(OV.RUN3["asbuilt_two_machines_3sigma"][0] - two(lo_r)) < 0.006 and abs(OV.RUN3["asbuilt_two_machines_3sigma"][1] - two(hi_r)) < 0.006 and abs(OV.RUN3["heat_pattern_shift"] - MI["pattern_shift"][1]) < 0.0006 and abs(OV.RUN3["heat_image_shift_along_strip"] - MI["image_shift_along_strip"][1]) < 0.0006, "overlay17.RUN3 carries the run-3 figures for run 4")
m1h, m1l, m2h, m2l = (MI["mirrors"][k] for k in ("M1_high", "M1_low", "M2_high", "M2_low"))
inboth(m1h["steady_W_1K"], "0.11 W", "first mirror, upper load: heat steady to"); inboth(m2h["steady_W_1K"], "0.06 W", "second mirror, upper load"); inboth(m1l["steady_W_1K"], "0.26 W", "first mirror, lower load", 0.7)
inboth(m1h["frozen"], "4.1 nm", "first mirror's frozen-in shape, upper load"); inboth(m1l["frozen"], "0.27 to 4.1 nm", "lower load"); inboth(m1h["peak_K"], "28 K", "hottest point of the first mirror")
inboth(MI["unheated_low"], "0.34 nm", "all six unheated, lower loads"); inboth(MI["unheated_high"], "5.1 nm", "upper loads"); inboth(MI["unheated_low"], "0.34", "the same in the build tests", where=BT); inboth(m1h["share"] / 2, "0.010 nm", "first mirror's share as surface", where=BT)
inboth(MI["pattern_shift"][1], "0.03 nm", "pattern shift from heat inside its allowance"); inboth(MI["image_shift_along_strip"][1], "0.10 nm", "image shift differing along the strip", 0.7)
inboth(CO["nm_per_percent"], "2.4 nm", "surface movement per 1% of coating thickness"); inboth(CO["one_part_in"], "12,000", "coating evenness for 0.02 nm", 100); inboth(CO["grading_nm"][4], "13 nm", "grading of the fifth mirror's coating"); inboth(CO["polarisation_split"], "0.024", "polarisation row")
need(abs(BU.WAVEFRONT[3][1] - CO["polarisation_split"]) < 0.0006, "the wavefront table's polarisation row is the computed one"); inboth(CO["one_part_in"], "12,000", "the same in the build tests", 100, where=BT)
inboth(PL["h_400"], "890 W/m2.K", "gap conductance at 400 Pa", 5); inboth(PL["runs"]["400_1.0_100"]["plate_K"], "11", "plates below the wafer"); inboth(PL["runs"]["400_0.5_100"]["plate_K"], "22 K", "at half accommodation"); inboth(PL["runs"]["400_1.0_95"]["left_nm"], "0.20 nm left", "displacement left at 95% matching", where=BT)
inboth(FR["sensor_pm"], "6 pm", "mirror sensor"); inboth(FR["mounts_pm"], "8 pm", "sensor mounts"); inboth(FR["frame_mK"], "0.8 mK", "frame temperature difference"); inboth(FR["lot_min"], "11 minutes", "calibration interval"); inboth(FR["sensor_pm"], "6 pm", "the same in the build tests", where=BT)
print("\n%s" % ("ALL CONSISTENT" if not bad else "%d DISAGREEMENT(S)" % len(bad)))
sys.exit(1 if bad else 0)
