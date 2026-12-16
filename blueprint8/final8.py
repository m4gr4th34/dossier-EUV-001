#!/usr/bin/env python3
"""Chapter 4, version 0.3: THE REPAIRS THE SECOND REFEREE PASS ASKED FOR. Edits no model; repair8.py and its results stay the record of
version 0.2. Calls repair8's time model (t_field, need_watts) and budget8's light chain; every factor below is listed once in words.

1. BOOKKEEPING (finding 1). The cross-scan scale row is the root sum of a heat part and the reading. In the overlay total its heat part
   is shrunk by the common share f like every other row; version 0.2 subtracted it UNSHRUNK when it sized the readings. Booked
   consistently, the reading's own allotment is f x the reading row in both places, so the readings before a lot are
   ceil((1.36 / (f x reading row))^2), at every wafer ceil(that / 10).
2. THE READING TIME (finding 2). Each reading costs 0.16-0.84 s (a stand-in). The design point (the heat factor) is found on the
   SLOWEST reading time, the most demanding; at that point the light needed is printed for 0.16 s, for 0.84 s, and for readings that
   cost no time beyond the maker's own 3 s overhead - the case the maker's machine suggests, since it reaches its overlay inside that
   overhead. No source figure is stated as a requirement.
3. THE CALIBRATION'S SENSITIVITY (finding 3): the two-point fit is repeated with 220 wph at 210 and 230, with the stand-in scan length at
   17.5 and 25 mm, and on the EXE:5000's own two figures (185 wph at 20 mJ/cm2, 150 wph read at 30 from the same slide); the 220 read at
   20 mJ/cm2 is tried and has no physical fit; the model's largest throughput at the fitted overhead is printed. Figures to two places.
4. HEAT (finding 4): the 17 nm machine's six mirrors are a stand-in. They are put at two loads: the light at the wafer (the lower
   reading) and that light divided by 0.67^2 (the upper reading - eight mirrors pass 0.67^2 as much as six, so the first mirrors of an
   eight-mirror optics carry that much more for the same light at the wafer). The stand-in was built for loads near its own design
   level (hottest surface 34.7 K there); far above it the model's linear materials and coatings are outside their range, which is said.
   The end-of-life state is NOT computed. The zone figure is given to one significant figure (its input is rounded to 0.1 mW).
5. THE PATENT (finding 6): the chain's eight mirrors at 67% pass 4.06%; the Zeiss patent claims more than 7% for eight mirrors. The
   source is printed on both chains.
6. THE OTHER TABLE (finding 10): on the design's reading (0.7 nm matched), the other table is scored against 0.7 nm (a fifth 0.56); on
   the other reading against the slide's 0.8 nm (a fifth 0.64). No two-machine case is computed.
CHECKS: 1 repair8's fit reproduced (3.509 W, 3.005 s); 2 with the old bookkeeping the loop reproduces repair8's figures at its point
(78 / 8 readings, 6.785 W); 3 the new solution stands still; 4 leaf20 at its own level reproduces its file.
Run: python3 final8.py (about 40 minutes). Writes final8.results.json."""
import sys, os, io, math, json, hashlib, contextlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from scipy.optimize import brentq
with contextlib.redirect_stdout(io.StringIO()):
    import repair8 as R8
B, L13, P, E, LF = R8.B, R8.L13, R8.P, R8.E, R8.LF
FIELDS, LOT, RULE, ONE = R8.FIELDS, R8.LOT, R8.RULE, R8.PUBLISHED_ONE
CHAIN_PATENT = 0.07
READS = {"0.16 s a reading": (0.16,), "0.84 s a reading (the slowest stand-in)": (0.84,), "readings inside the maker's overhead": (0.0,)}
def fit2(points, LS=R8.LS):
    """the two-point fit of repair8.fit with the points and scan length as arguments; None when no physical solution exists."""
    tf = lambda v: LS / v + 2 * v / R8.A_SCAN; vmin = math.sqrt(LS * R8.A_SCAN / 2)
    (w1, d1), (w2, d2) = points
    g = lambda Pw: (3600 / w1 - FIELDS * tf(Pw / (d1 * R8.WIDTH))) - (3600 / w2 - FIELDS * tf(Pw / (d2 * R8.WIDTH)))
    hi = vmin * min(d1, d2) * R8.WIDTH
    try: Pw = brentq(g, 0.05, hi)
    except ValueError: return None
    C = 3600 / w1 - FIELDS * tf(Pw / (d1 * R8.WIDTH)); return dict(wafer_W=round(Pw, 2), overhead_s=round(C, 1))
def loop(T, C, heat_q, reads, old=False, start=6.0):
    """repair8.loop with the reading allotment booked consistently (old=True reproduces version 0.2's booking) and the reading times as an argument."""
    like, un, SD = P.rows_of_the_position(); tot = lambda L: [E.total(L, i) for i in (0, 1)]
    rd = [q for q in like if q["row"].startswith("the per-wafer reading")][0]["one"][0]
    sc = [q for q in like if q["row"].startswith("scale across the scan")][0]["one"][1]; core = heat_q * math.sqrt(sc ** 2 - rd ** 2)
    def at(L, k):
        out = []
        for q in L:
            o = list(q["one"])
            if q["row"].startswith("scale across the scan"): o = [0.0, math.hypot(k * core, rd)]
            elif any(x in q["row"] for x in B.HEAT): o = [heat_q * k * x for x in o]
            elif q["row"].startswith("mask height"): o = [B.M8 * x for x in o]
            out.append(dict(q, one=o))
        return out
    ceil = start; hist = []
    for it in range(16):
        k = ceil / B.EOL8 / R8.CH2_WAFER; a = tot(at(like, k)); u = tot(at(un, k)); f = min(T / x for x in a)
        n_rd = math.ceil((ONE / (f * rd)) ** 2); sc_al = f * math.hypot(k * core, rd)
        per_sc = math.sqrt(max(0.0, sc_al ** 2 - (k * core) ** 2)) if old else math.sqrt(max(0.0, sc_al ** 2 - (f * k * core) ** 2))
        rec = dict(ceiling_W=round(ceil, 3), heat_factor=round(k, 3), share=round(f, 4))
        if per_sc <= 0: rec["reason"] = "heat"; hist.append(rec); return dict(converged=False, hist=hist)
        n = max(n_rd, math.ceil((ONE / per_sc) ** 2)); m = math.ceil(n / 10)
        costs = {"lots falling well": [L13.PLATE + L13.CAL + m * r + n * r / LOT for r in reads]}
        costs["a table slot idling a lot (worst listed)"] = [x + 3600.0 / R8.RATING / LOT for x in costs["lots falling well"]]
        need = {kk: [R8.need_watts(C, x) for x in v] for kk, v in costs.items()}
        rec.update(n=n, m=m)
        if any(x is None for v in need.values() for x in v): rec["reason"] = "time"; hist.append(rec); return dict(converged=False, hist=hist)
        new = max(need["a table slot idling a lot (worst listed)"]) / (1 - RULE); rec["next"] = round(new, 3); hist.append(rec)
        if new > 60: rec["reason"] = "diverged"; return dict(converged=False, hist=hist)
        if abs(new - ceil) < 0.002: return dict(converged=True, hist=hist, ceil=new, k=new / B.EOL8 / R8.CH2_WAFER, f=f, a=a, u=u, n=n, m=m, need=need, per_sc=per_sc, rd=rd)
        ceil = new
    hist[-1]["reason"] = "no fixed point in 16 iterations"; return dict(converged=False, hist=hist)
def bisect(T, C, reads):
    lo, hi, tried, best = 0.0, 1.0, [], None
    r1 = loop(T, C, 1.0, reads); tried.append([1.0, r1["converged"], r1["hist"][-1].get("reason")])
    if r1["converged"]: return 1.0, r1, tried
    for _ in range(7):
        mid = round((lo + hi) / 2, 3); r = loop(T, C, mid, reads); tried.append([mid, r["converged"], r["hist"][-1].get("reason")])
        print("   heat factor %.3f: %s" % (mid, "solution" if r["converged"] else r["hist"][-1].get("reason")), flush=True)
        if r["converged"]: lo, best = mid, (mid, r)
        else: hi = mid
    if best is None: return None, None, tried
    q = math.floor(best[0] * 100) / 100; r = loop(T, C, q, reads); below = loop(T, C, max(q - 0.01, 0.005), reads)
    tried += [[q, r["converged"], None], [round(q - 0.01, 3), below["converged"], None]]
    return q, r, tried
def summary(r, q, T, Pm, matched):
    worst = r["need"]["a table slot idling a lot (worst listed)"]; ceil = r["ceil"]; f, k = r["f"], r["k"]
    chain = L13.share(B.CHAIN8); patent = chain * CHAIN_PATENT / (0.67 ** 8)
    src = lambda share: round(ceil / (B.EOL8 * share))
    ua = [f * x for x in r["u"]]
    return dict(heat_q=q, light_scale=round(k, 2), share=round(f, 3), heat_rows_of_ch2=round(f * q * k, 2), heat_rows_per_light_scale=round(f * q, 3),
                readings_before_lot=r["n"], readings_each_wafer=r["m"], one_reading_nm=round(f * r["rd"] * math.sqrt(10), 3), gap_vs_inferred=round(ONE / (f * r["rd"] * math.sqrt(10)), 2),
                needed_worst_W=round(max(worst), 2), needed_well_W=round(max(r["need"]["lots falling well"]), 2), ceiling_W=dict(end_of_life=round(ceil, 2), fresh=round(ceil / B.EOL8, 2)),
                source_W=dict(maker_share_if_600W=src(Pm / 600.0), chain_067=src(chain), chain_patent_7pc=src(patent)),
                alike=[round(f * x, 3) for x in r["a"]], unlike=[round(x, 3) for x in ua], target=round(T, 3), unlike_over=bool(max(ua) > T),
                room_for_fixed_nm=round(math.sqrt(max(0.0, T ** 2 - max(ua) ** 2)), 3),
                other_table=[round(math.hypot(f * x, f * 0.316), 3) for x in r["a"]], other_target=round(matched * (1 - RULE), 3),
                speed_m_s=round(max(worst) / (R8.DOSE * R8.WIDTH), 3), mask_m_s=round(8 * max(worst) / (R8.DOSE * R8.WIDTH), 2),
                dose_window_ms=round(1e3 * L13.STRIP / (max(worst) / (R8.DOSE * R8.WIDTH)), 2), pulses_50kHz=round(5e4 * L13.STRIP / (max(worst) / (R8.DOSE * R8.WIDTH))))
def build():
    ok = True; Pm, C = R8.fit()
    t1 = abs(Pm - 3.509) < 0.001 and abs(C - 3.005) < 0.002; print("1. repair8's fit: %.3f W, %.3f s -> %s" % (Pm, C, "PASS" if t1 else "FAIL")); ok &= t1
    V2 = json.load(open(os.path.join(HERE, 'repair8.results.json')))["cases"]["tighter: 0.7 nm read as matched, one table 0.62 nm"]
    r_old = loop(0.7 * 0.8 / 0.9 * 0.8, C, V2["heat_q"], tuple(L13.READ), old=True)
    t2 = r_old["converged"] and r_old["n"] == V2["readings_before_lot"] and r_old["m"] == V2["readings_each_wafer"] and abs(r_old["ceil"] - V2["ceiling_W"]["end_of_life"]) < 0.01
    print("2. version 0.2's booking at its point: %s readings, ceiling %.3f W (file %d / %d, %.3f W) -> %s" % ((r_old.get("n"), r_old.get("m")), r_old.get("ceil", 0), V2["readings_before_lot"], V2["readings_each_wafer"], V2["ceiling_W"]["end_of_life"], "PASS" if t2 else "FAIL")); ok &= t2
    LV = json.load(open(R8.BP + '/heat/leaf20.results.json'))["leaf"]
    with contextlib.redirect_stdout(io.StringIO()): h0 = LF.figures(True, LF.RQ, level=LF.LEVEL)
    t4 = abs(h0["carried_W"] - LV["carried_W"]) < 0.06; print("4. leaf20 at its own level: %.1f W (file %.1f W) -> %s" % (h0["carried_W"], LV["carried_W"], "PASS" if t4 else "FAIL")); ok &= t4
    if not ok: print("CHECKS FAILED - do not use"); sys.exit(1)
    sens = dict(base=fit2(((175.0, 500.0), (220.0, 300.0))),
                at_210=fit2(((175.0, 500.0), (210.0, 300.0))), at_230=fit2(((175.0, 500.0), (230.0, 300.0))),
                scan_17p5mm=fit2(((175.0, 500.0), (220.0, 300.0)), LS=R8.LS - 0.0035), scan_25mm=fit2(((175.0, 500.0), (220.0, 300.0)), LS=R8.LS + 0.004),
                at_20mJ=fit2(((175.0, 500.0), (220.0, 200.0))), exe5000=fit2(((185.0, 200.0), (150.0, 300.0))))
    vmax = math.sqrt(R8.LS * R8.A_SCAN / 2); wmax = 3600 / (C + FIELDS * (R8.LS / vmax + 2 * vmax / R8.A_SCAN))
    out = dict(validation_ok=True, calibration=dict(wafer_W=round(Pm, 2), overhead_s=round(C, 1), model_max_wph=round(wmax, 0), sensitivity=sens), cases={})
    for name, one, matched in (("tighter: 0.7 nm read as matched, one table 0.622 nm", 0.7 * 0.8 / 0.9, 0.7), ("0.7 nm read as one table", 0.7, 0.8)):
        T = one * (1 - RULE); print("%s (target %.3f nm), sized on the slowest reading:" % (name, T), flush=True)
        q, r, tried = bisect(T, C, (0.84,))
        t3 = r is not None and r["converged"]; ok &= t3
        case = dict(target=round(T, 3), heat_q=q, tried=tried, below_converged=tried[-1][1], by_reading={})
        for rn, reads in READS.items():
            rr = r if rn.startswith("0.84") else loop(T, C, q, reads)
            case["by_reading"][rn] = summary(rr, q, T, Pm, matched) if rr["converged"] else dict(failed=rr["hist"][-1].get("reason"))
            s = case["by_reading"][rn]; print("   %s: %s" % (rn, ("ceiling %.2f W, %d / %d readings, source %s" % (s["ceiling_W"]["end_of_life"], s["readings_before_lot"], s["readings_each_wafer"], s["source_W"])) if "ceiling_W" in s else s), flush=True)
        s84 = case["by_reading"]["0.84 s a reading (the slowest stand-in)"]; lev = LF.LEVEL * r["k"]
        heat = {}
        for hn, level in (("lower: the light at the wafer", lev), ("upper: eight mirrors' first-mirror load (/0.67^2)", lev / 0.67 ** 2)):
            with contextlib.redirect_stdout(io.StringIO()): hh = LF.figures(True, LF.RQ, level=level)
            heat[hn] = dict(level_of_stand_in_design=round(level / LF.LEVEL, 2), carried_W=round(hh["carried_W"]), hottest_K=round(hh["hottest_K"]), wavefront_nm=round(hh["wavefront"], 2),
                            zone_mW_to_hold_17nm_rows=hh["zone_mW"], zone_mW_asked=float("%.1g" % (hh["zone_mW"] * s84["heat_rows_of_ch2"])))
        case["heat"] = heat; out["cases"][name] = case
    out["design_case"] = "tighter: 0.7 nm read as matched, one table 0.622 nm"; out["stand_in_hottest_K_at_own_level"] = LV["hottest_K"]
    out["validation_ok"] = ok; print("ALL PASS" if ok else "CHECKS FAILED"); return out
if __name__ == "__main__":
    R = build(); R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest()
    json.dump(R, open(os.path.join(HERE, 'final8.results.json'), 'w'), indent=1, sort_keys=True); print("wrote final8.results.json")
