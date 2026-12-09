#!/usr/bin/env python3
"""Chapter 2: one place that holds the proposed 17 nm design's headline numbers, recomputes them from the
scripts that own them, and checks that BLUEPRINT.md says the same thing and does not still present older
values as current. Also recomputes every 'if it fails' figure quoted in the build tests.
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
quoted(100 * 0.94 / T, "80%", "uncooled wafer heating as a share of the target", 1.0)
quoted(foc((20, 45, 15, 1, 10, 15, 15)), "57 nm", "focus with 45 nm of wafer flatness")
quoted(2.46 * math.exp(-2 * math.pi ** 2 * 16 / 34.0 ** 2), "1.87", "steepness after a 4 nm blur")
need(foc((40, 30, 15, 1, 10, 15, 15)) < 65 and foc((20, 30, 15, 1, 10, 15, 30)) < 65, "height sensing or best focus can each double and stay inside 65 nm")
need(math.sqrt(3 * 0.162 ** 2 + 0.044 ** 2 + 0.014 ** 2) < 0.34, "dose, evenness and flare can all double and stay inside 0.34 nm")
need(26 * math.pi * 0.0625 * 0.131 / (math.pi * 0.2 ** 2 * 5) > 1.0, "a 0.4 mm plasma still fits the poles (%.2f times)" % (26 * math.pi * 0.0625 * 0.131 / (math.pi * 0.2 ** 2 * 5)))
print("\n%s" % ("ALL CONSISTENT" if not bad else "%d DISAGREEMENT(S)" % len(bad)))
sys.exit(1 if bad else 0)
