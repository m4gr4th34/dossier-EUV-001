#!/usr/bin/env python3
"""Chapter 2: recomputes the 17 nm candidate's headline numbers from the scripts that own them, reads the budget
TABLES of BLUEPRINT.md row by row against those scripts and data (and proves on a corrupted copy that it would
notice a changed row), and checks that the file does not still present older values as current. Also recomputes every 'if it fails' figure quoted in the build tests.
Exit status 1 on any disagreement."""
import sys, math, re
HERE = __file__.rsplit('/', 1)[0] if '/' in __file__ else '.'
for d in ('budget', 'light', 'throughput', 'imaging', 'optics'): sys.path.insert(0, HERE + '/' + d)
import overlay17 as OV, budget as LB
bad = []
def need(cond, msg):
    print(("ok   " if cond else "FAIL ") + msg)
    if not cond: bad.append(msg)
v = [r[1] for r in OV.ROWS]; q = math.sqrt(sum(x * x for x in v)); T = OV.TARGET
w, sp = LB.wph(1.30, 200.0); w30, _ = LB.wph(1.30, 300.0); w_res, v_res = LB.wph(1.30 * 1.2, 200.0)
wf = lambda fig, extra=(0.05, 0.035, 0.035): math.sqrt(0.10 ** 2 + 6 * (2 * fig) ** 2 + sum(e * e for e in extra))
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
quoted(100 * (1 - wf(0.05) / 0.30), "9%", "sharpness margin at 0.05 nm mirrors")
quoted(wf(0.06), "0.32 nm", "wavefront total at 0.06 nm mirrors")
quoted(0.28 / (3 * 1.72), "0.054 nm", "uncorrected wavefront an overlay share allows")
trap = [i / 30 for i in range(1, 31)] + [1.0] * 143 + [i / 30 for i in range(29, -1, -1)]
quoted(math.sqrt((300 * LB.dose_noise(trap, 0.02)) ** 2 + 0.2 ** 2), "0.48%", "dose repeatability at 2% pulse noise")
ws = math.sqrt(2 * 0.035 ** 2 + 0.04 ** 2) * 1.72 * 3; quoted(ws, "0.33 nm", "pattern shift with a 0.04 nm wavefront sensor")
quoted(100 * (1 - ovl(**{"pattern shift from lens errors that change": ws}) / T), "33%", "overlay margin with that sensor", 1.0)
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
changes = [("| **In quadrature** | **0.77**", "| **In quadrature** | **0.97**"), ("| **Total** | **46**", "| **Total** | **66**"), ("| Wafer height measurement | 20 |", "| Wafer height measurement | 50 |"), ("counted twice | 0.20 |", "counted twice | 0.30 |")]
for old, new in changes:
    need(B.count(old) == 1 and len(tables(B.replace(old, new))) >= 1, "self-test: changing '%s' to '%s' is caught" % (old[-12:].strip(), new[-12:].strip()))
print("\n%s" % ("ALL CONSISTENT" if not bad else "%d DISAGREEMENT(S)" % len(bad)))
sys.exit(1 if bad else 0)
