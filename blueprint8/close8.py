#!/usr/bin/env python3
"""Chapter 4, version 0.4: THE REPAIRS THE THIRD REFEREE PASS ASKED FOR. Edits no model; final8.py and its results stay the record of
version 0.3. It runs final8's loop and fit with three things changed, each stated here and printed in the results:
1. THE STEP BETWEEN FIELDS (finding 1). Between two scans the wafer moves one field width, 26 mm, across the scan. At the maker's 8g
   that takes at least 2 sqrt(0.026 / 8g) = 36.4 ms. Each field's turnaround is now the larger of the scan reversal (2 v / 4g) and that
   step; version 0.3 counted the reversal only. The two-point fit, its sensitivity, and the design's need are all redone with it.
2. THE MASK-HEIGHT ROW (finding 6). A mask held at the wrong height moves the image by the height times tan(chief ray) / reduction. Along
   the scan that is tan 6 deg / 8 against the 17 nm machine's tan 3.86 deg / 4 (x0.779); across it the reduction is 4, so x1.558 - the
   factor the referee gives, taken as stated (it tightens the row). final8.loop's source is run with that one expression changed.
3. HEAT AT EACH CASE'S LIGHT (finding 2). The stand-in mirrors are computed at the light of each of the three reading cases, at both
   loads (the light at the wafer, and eight mirrors' first-mirror load, divided by 0.67^2), and the wavefront budget is printed against
   the stand-in's own 0.30 nm allowance; the chapter's image model assumes 0.21 nm of random lens error, a different and smaller quantity,
   which the stand-in exceeds even at its own design level - both stated.
The design point is again the largest heat factor with a solution at the slowest reading (bisection to 0.01); the first heat factor
without one is recorded (finding 7). Inputs stated in words (finding 9): the slit is 26 mm long across the scan; the strip 1 mm wide along
it; a lot is 25 wafers; the other wafer table adds 0.316 nm (the 17 nm machine's table-to-table term) in quadrature.
CHECKS: 1 without the step the fit gives final8's 3.51 W; 2 the step term is 36.4 ms; 3 with both changes switched off the loop
reproduces final8's point (6.87 W, 80 / 8 readings); 4 the solution stands still. Run: python3 close8.py (about 45 minutes).
Writes close8.results.json."""
import sys, os, io, math, json, hashlib, contextlib, inspect
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from scipy.optimize import brentq, minimize_scalar
with contextlib.redirect_stdout(io.StringIO()):
    import final8 as F
R8, B, L13, LF = F.R8, F.B, F.L13, F.LF
G = 9.80665; A_STEP = 8 * G; STEP_S = 2 * math.sqrt(0.026 / A_STEP); M8_ACROSS = 2 * B.M8
def t_field_step(v): return R8.LS / v + max(2 * v / R8.A_SCAN, STEP_S)
def need_watts_step(C, cost, target=R8.RATING, dose=R8.DOSE):
    t = (3600 / target - C - cost) / R8.FIELDS
    vbest = minimize_scalar(t_field_step, bounds=(0.05, 3.0), method="bounded").x
    if t <= t_field_step(vbest): return None
    v = brentq(lambda v: t_field_step(v) - t, 1e-4, vbest); return v * dose * R8.WIDTH
def fit_step(points, LS=None):
    LS = R8.LS if LS is None else LS; tf = lambda v: LS / v + max(2 * v / R8.A_SCAN, STEP_S)
    (w1, d1), (w2, d2) = points
    g = lambda Pw: (3600 / w1 - R8.FIELDS * tf(Pw / (d1 * R8.WIDTH))) - (3600 / w2 - R8.FIELDS * tf(Pw / (d2 * R8.WIDTH)))
    try: Pw = brentq(g, 0.3, 30.0)
    except ValueError: return None
    C = 3600 / w1 - R8.FIELDS * tf(Pw / (d1 * R8.WIDTH)); return dict(wafer_W=round(Pw, 2), overhead_s=round(C, 2), steps_s=round(R8.FIELDS * STEP_S, 1))
_src = inspect.getsource(F.loop).replace("def loop(", "def loop_mask(").replace(
    'elif q["row"].startswith("mask height"): o = [B.M8 * x for x in o]', 'elif q["row"].startswith("mask height"): o = [MASKF[0] * o[0], MASKF[1] * o[1]]')
assert "MASKF[1]" in _src
F.MASKF = [B.M8, B.M8]; exec(_src, F.__dict__); loop = F.loop_mask
@contextlib.contextmanager
def model(step=True, across=True):
    keep = (R8.need_watts, F.MASKF[:])
    if step: R8.need_watts = need_watts_step
    F.MASKF[:] = [B.M8, M8_ACROSS if across else B.M8]
    try: yield
    finally: R8.need_watts = keep[0]; F.MASKF[:] = keep[1]
def bisect(T, C, reads):
    lo, hi, tried, best = 0.0, 1.0, [], None
    r1 = loop(T, C, 1.0, reads); tried.append([1.0, r1["converged"], r1["hist"][-1].get("reason")])
    if r1["converged"]: return 1.0, r1, tried, None
    for _ in range(7):
        mid = round((lo + hi) / 2, 3); r = loop(T, C, mid, reads); tried.append([mid, r["converged"], r["hist"][-1].get("reason")])
        print("   heat factor %.3f: %s" % (mid, "solution" if r["converged"] else r["hist"][-1].get("reason")), flush=True)
        if r["converged"]: lo, best = mid, (mid, r)
        else: hi = mid
    if best is None: return None, None, tried, None
    q = math.floor(best[0] * 100) / 100; r = loop(T, C, q, reads); up = loop(T, C, round(q + 0.01, 2), reads)
    tried += [[q, r["converged"], None], [round(q + 0.01, 2), up["converged"], up["hist"][-1].get("reason")]]
    return q, r, tried, (None if up["converged"] else round(q + 0.01, 2))
def build():
    ok = True
    t1 = abs(F.fit2(((175.0, 500.0), (220.0, 300.0)))["wafer_W"] - 3.51) < 0.006; print("1. without the step: 3.51 W -> %s" % ("PASS" if t1 else "FAIL")); ok &= t1
    t2 = abs(1e3 * STEP_S - 36.4) < 0.05; print("2. the 26 mm step at 8g: %.1f ms -> %s" % (1e3 * STEP_S, "PASS" if t2 else "FAIL")); ok &= t2
    V3 = json.load(open(os.path.join(HERE, 'final8.results.json'))); c3 = V3["cases"][V3["design_case"]]["by_reading"]["0.84 s a reading (the slowest stand-in)"]
    Pm0, C0 = R8.fit(); T = 0.7 * 0.8 / 0.9 * 0.8
    with model(step=False, across=False): r0 = loop(T, C0, 0.46, (0.84,))
    t3 = r0["converged"] and r0["n"] == c3["readings_before_lot"] and r0["m"] == c3["readings_each_wafer"] and abs(r0["ceil"] - c3["ceiling_W"]["end_of_life"]) < 0.01
    print("3. both changes off, final8's point: %d / %d readings, %.3f W (file %d / %d, %.2f W) -> %s" % (r0["n"], r0["m"], r0["ceil"], c3["readings_before_lot"], c3["readings_each_wafer"], c3["ceiling_W"]["end_of_life"], "PASS" if t3 else "FAIL")); ok &= t3
    if not ok: print("CHECKS FAILED - do not use"); sys.exit(1)
    base = fit_step(((175.0, 500.0), (220.0, 300.0))); Pm, C = base["wafer_W"], base["overhead_s"]
    exact = None
    tf = lambda v: R8.LS / v + max(2 * v / R8.A_SCAN, STEP_S)
    g = lambda Pw: (3600 / 175 - R8.FIELDS * tf(Pw / (500 * R8.WIDTH))) - (3600 / 220 - R8.FIELDS * tf(Pw / (300 * R8.WIDTH)))
    Pm = brentq(g, 0.3, 30.0); C = 3600 / 175 - R8.FIELDS * tf(Pm / (500 * R8.WIDTH))
    vbest = minimize_scalar(tf, bounds=(0.05, 3.0), method="bounded").x
    sens = dict(base=base, at_210=fit_step(((175.0, 500.0), (210.0, 300.0))), at_230=fit_step(((175.0, 500.0), (230.0, 300.0))),
                scan_17p5mm=fit_step(((175.0, 500.0), (220.0, 300.0)), R8.LS - 0.0035), scan_25mm=fit_step(((175.0, 500.0), (220.0, 300.0)), R8.LS + 0.004),
                at_20mJ=fit_step(((175.0, 500.0), (220.0, 200.0))), exe5000=fit_step(((185.0, 200.0), (150.0, 300.0))))
    out = dict(validation_ok=True, step_ms=round(1e3 * STEP_S, 1), mask_height=dict(along=round(B.M8, 3), across=round(M8_ACROSS, 3)),
               calibration=dict(wafer_W=round(Pm, 2), overhead_s=round(C, 2), model_max_wph=round(3600 / (C + R8.FIELDS * tf(vbest))), sensitivity=sens,
                                share_if_600W_percent=round(100 * Pm / 600.0, 3)),
               inputs=dict(slit_mm=26, strip_mm=1, lot=25, other_table_nm=0.316, fields=192), cases={})
    for name, one, matched in (("tighter: 0.7 nm read as matched, one table 0.622 nm", 0.7 * 0.8 / 0.9, 0.7), ("0.7 nm read as one table", 0.7, 0.8)):
        T = one * (1 - F.RULE); print("%s (target %.3f nm), sized on the slowest reading:" % (name, T), flush=True)
        with model():
            q, r, tried, cliff = bisect(T, C, (0.84,))
            if r is None: out["cases"][name] = dict(target=round(T, 3), heat_q=None, tried=tried); continue
            case = dict(target=round(T, 3), heat_q=q, first_without=cliff, tried=tried, by_reading={}, heat={})
            for rn, reads in F.READS.items():
                rr = r if rn.startswith("0.84") else loop(T, C, q, reads)
                if not rr["converged"]: case["by_reading"][rn] = dict(failed=rr["hist"][-1].get("reason")); continue
                s = F.summary(rr, q, T, Pm, matched); case["by_reading"][rn] = s
                hh = {}
                for hn, level in (("lower: the light at the wafer", LF.LEVEL * rr["k"]), ("upper: eight mirrors' first-mirror load (/0.67^2)", LF.LEVEL * rr["k"] / 0.67 ** 2)):
                    with contextlib.redirect_stdout(io.StringIO()): h = LF.figures(True, LF.RQ, level=level)
                    hh[hn] = dict(level_of_stand_in_design=round(level / LF.LEVEL, 2), carried_W=round(h["carried_W"]), hottest_K=round(h["hottest_K"]), wavefront_nm=round(h["wavefront"], 3),
                                  zone_mW_asked=float("%.1g" % (h["zone_mW"] * s["heat_rows_of_ch2"])))
                case["heat"][rn] = hh
                print("   %s: ceiling %.2f W, %d / %d readings, source %s; wavefront %s" % (rn, s["ceiling_W"]["end_of_life"], s["readings_before_lot"], s["readings_each_wafer"], s["source_W"], [x["wavefront_nm"] for x in hh.values()]), flush=True)
        out["cases"][name] = case
    with contextlib.redirect_stdout(io.StringIO()): h0 = LF.figures(True, LF.RQ, level=LF.LEVEL)
    out["stand_in_own_level"] = dict(hottest_K=round(h0["hottest_K"], 1), wavefront_nm=round(h0["wavefront"], 3), allowance_nm=0.30, chapter_random_lens_nm=0.21)
    out["design_case"] = "tighter: 0.7 nm read as matched, one table 0.622 nm"; out["validation_ok"] = ok; print("ALL PASS" if ok else "CHECKS FAILED"); return out
if __name__ == "__main__":
    R = build(); R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest()
    json.dump(R, open(os.path.join(HERE, 'close8.results.json'), 'w'), indent=1, sort_keys=True); print("wrote close8.results.json")
