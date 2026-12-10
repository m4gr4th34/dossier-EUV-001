#!/usr/bin/env python3
"""Chapter 2, chain 7 run 5 (ledger E43, G17): LIGHT AND TIME FOR EACH LAYER, VIBRATION WITH THE IMAGE MOVED BY TILT, THE
PER-WAFER MEASUREMENT ON A SETTLING TABLE, AND THE TABLES ACROSS THE SCAN BETWEEN TWO LAYERS.

Answers four findings of the eighth referee pass with models already on file, each checked against an independent figure first:
  A. finding 20 and 4: the contact layer rarely prints at 20 mJ/cm2. Wafers/hour for the lines layer and the contact layer at
     20 / 30 / 50 mJ/cm2, at the design level (1.30 W at the wafer) and with the source's reserve spent (1.56 W), with the
     per-wafer measurements through the optics; the watts each would need for 130 wafers/hour; the share of the pupil each
     pole setting fills (light can be steered into poles only if the plasma's etendue fits them).
  B. finding 12: floor vibration. budget/missing17.py took the image to move as far as a mirror's carrier bends. Here the image
     moves by the design's own sensitivities (budget/frame17.py, from the ray trace): nanometres of image per nanometre a mirror
     moves sideways, and per nanoradian it tilts when its carrier bends over a lever arm; and the floor's spectrum is continued
     below 1 Hz to 0.25 Hz at the same velocity (an ASSUMPTION, as the referee made it).
  C. finding 19: the per-wafer measurement reads through the optics just after the wafer table has moved. The table's own error
     during the read (stage/flex.py, a rest-to-rest move in place of the scan) is added to the measurement, for several waits
     and read times, and the measurement times of budget/point17.py are restated.
  D. the tables ACROSS the scan: the wafer table steps 26 mm sideways between fields. Does what is left of that step repeat
     from one layer to the next, as the scan-direction error does (stage/repeat17.py)? Run over forty noise seeds, not three
     or six, in both directions: the rows on file are the largest of three seeds, and a largest value grows with the number tried.
Scope: one axis, one flexible mode, one isolator and one internal resonance; nothing here is a design. Writes layer17.results.json."""
import sys, os, math, json, hashlib, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
for p in ("", "/../light", "/../stage", "/../heat", "/../throughput", "/../imaging"): sys.path.insert(0, HERE + p)
import budget as LB, budgets17 as BU, overlay17 as OV, flex, design17 as DS, point17 as PT, missing17 as MS
REQUIRED, P0, RESERVE = 130.0, 1.30, 1.20
DOSES = (200.0, 300.0, 500.0)                           # J/m2 = 20 / 30 / 50 mJ/cm2
V1, A, MASS, SETTLE, ACQ, MASK_MOVE = 0.30, 20.0, 3e-4, 0.016, 0.010, 0.030
SEEDS6, SEEDS3, SEEDS40 = (1, 2, 3, 4, 5, 6), (1, 2, 3), tuple(range(1, 41))
READ_OK = 0.02                                          # nm: what the table may add to a reading budgeted at 0.05 nm (0.054 in quadrature)
LEVER = (0.3, 0.2)                                      # m, ASSUMED lever arm over which a carrier's bending tilts its mirror

# ---------------------------------------------------------------------------------------------- light and time
def need(target, dose, swap):
    """Watts at the wafer for `target` wafers/hour. Above about 0.6 m/s the turn-round costs more than the scan saves, so the search stays below that speed."""
    lo, hi = 0.3, dose * 0.026 * 0.6
    assert LB.wph(hi, dose, swap=swap)[0] > target
    for _ in range(70):
        mid = 0.5 * (lo + hi); lo, hi = (mid, hi) if LB.wph(mid, dose, swap=swap)[0] < target else (lo, mid)
    return hi
def pole_fill():
    """Share of the pupil's area each setting fills: the lines' two poles exactly as imaging/margin17.py cuts them; the contacts' four discs of radius 0.18."""
    n = 801; g = np.linspace(-1, 1, n); X, Y = np.meshgrid(g, g); R = np.hypot(X, Y); c = 13.5 / (34.0 * 0.25) / 2
    two = ((np.abs(np.abs(X) - c) <= 0.18) & (R <= 0.98) & (np.abs(Y) <= 0.30)).sum() / (R <= 1).sum()
    four = sum(((X - sx * 0.5) ** 2 + (Y - sy * 0.5) ** 2 <= 0.18 ** 2).sum() for sx in (1, -1) for sy in (1, -1)) / (R <= 1).sum()
    return float(two), float(four)

# ---------------------------------------------------------------------------------------------- vibration
def bands(fmin): return [2 ** (k / 3.0) for k in range(int(round(3 * math.log2(fmin))), 20)]
def image_motion(f0, fn, gain=1.0, fmin=1.0, Q=3.0, active=False, Qn=50.0):
    """As budget/missing17.py's sum (RMS nm), with the image moving `gain` times as far as the carrier bends and the floor's bands starting at fmin."""
    s = 0.0
    for f in bands(fmin):
        r = f / f0; num = 1.0 if active else 1 + (r / Q) ** 2; T = math.sqrt(num / ((1 - r * r) ** 2 + (r / Q) ** 2)); a = 2 * math.pi * f * MS.V_FLOOR * T
        rn = f / fn; s += (a / (2 * math.pi * fn) ** 2 / math.sqrt((1 - rn * rn) ** 2 + (rn / Qn) ** 2)) ** 2
    return gain * 1e9 * math.sqrt(s)
def corner_for(fn, row=MS.ROW_VIB, **kw):
    lo, hi = 0.02, 30.0
    if 3 * image_motion(lo, fn, **kw) >= row: return None
    for _ in range(60):
        mid = math.sqrt(lo * hi); lo, hi = (mid, hi) if 3 * image_motion(mid, fn, **kw) < row else (lo, mid)
    return lo
def resonance_for(f0, row=MS.ROW_VIB, **kw):
    lo, hi = 50.0, 20000.0
    for _ in range(60):
        mid = math.sqrt(lo * hi); lo, hi = (lo, mid) if 3 * image_motion(f0, mid, **kw) < row else (mid, hi)
    return hi

# ---------------------------------------------------------------------------------------------- a rest-to-rest move of the wafer table
def step_profile(d, amax, tj, vmax=1.0):
    """Rest to rest over d at +-amax with flex.profile's sin^2 ramps of length tj, cruising at vmax if the move is long enough to reach it."""
    ta = (-3 * tj + math.sqrt(9 * tj * tj - 4 * (2 * tj * tj - d / amax))) / 2; tc = 0.0
    if amax * (ta + tj) > vmax: ta = vmax / amax - tj; tc = (d - vmax * (ta + 2 * tj)) / vmax
    T1 = 2 * tj + ta
    def half(t):
        if t < tj: return amax * math.sin(0.5 * math.pi * t / tj) ** 2
        if t < tj + ta: return amax
        return amax * math.cos(0.5 * math.pi * (t - tj - ta) / tj) ** 2
    def acc(t):
        if t < 0 or t >= 2 * T1 + tc: return 0.0
        if t < T1: return half(t)
        if t < T1 + tc: return 0.0
        return -half(t - T1 - tc)
    return acc, 2 * T1 + tc
def moved(d, ff, seed, v_window=V1, tail=0.30):
    """One run of flex.py with the scan replaced by a rest-to-rest move of d metres; returns the run (errors in metres at wafer scale)."""
    keep = flex.profile; flex.profile = lambda v, amax, tj: step_profile(d, amax, tj)
    try:
        tend = step_profile(d, A, 0.005)[1]; r = flex.run(ff_err=ff, notch_err=0.0, seed=seed, T_end=tend + tail, **dict(DS.WAFER, v=v_window, amax=A))
    finally: flex.profile = keep
    assert r["stable"]; return r
def read_error(r, wait, read):
    j = r["i0"] + int(round(wait * r["fs"])); n = int(round(read * r["fs"])); return float(r["err"][j:j + n].mean() * 1e9)

def main():
    RES = {}; ok = True
    print("VALIDATION")
    w30, w50 = LB.wph(P0 * RESERVE, 300.0)[0], LB.wph(P0 * RESERVE, 500.0)[0]; t = abs(w30 - 115.5) < 0.15 and abs(w50 - 83.7) < 0.15; ok &= t
    print("1. the referee's figures at the reserve, no per-wafer measurement: %.1f wafers/hour at 30 mJ/cm2 (115.5), %.1f at 50 (83.7) -> %s" % (w30, w50, "PASS" if t else "FAIL"))
    t = True
    for d in (0.013, 0.020, 0.026, 0.200):
        acc, tend = step_profile(d, A, 0.005); ts = np.arange(0, tend, 1e-6); a_ = np.array([acc(x) for x in ts]); v_ = np.cumsum(a_) * 1e-6; x_ = np.cumsum(v_) * 1e-6; t &= abs(x_[-1] / d - 1) < 2e-3 and abs(v_[-1]) < 1e-4 and v_.max() < 1.001
    ok &= t; print("2. the move profile: integrating its acceleration gives the distance asked, rest at the end and never more than 1 m/s, for 13, 20, 26 and 200 mm -> %s" % ("PASS" if t else "FAIL"))
    CR = json.load(open(HERE + "/crossrows17.results.json")); rs = [moved(0.026, MASS, s, v_window=0.25, tail=0.45 - step_profile(0.026, A, 0.005)[1]) for s in SEEDS3]; x16 = max(DS.at(r, SETTLE)[0] for r in rs); t = abs(x16 - CR["wafer_table_x"]) < 0.006; ok &= t
    print("3. the sideways step of crossrows17.py reproduced through this script's own move (design speed's window, three seeds): %.3f nm at 16 ms (on file %.3f) -> %s" % (x16, CR["wafer_table_x"], "PASS" if t else "FAIL"))
    MJ = json.load(open(HERE + "/missing17.results.json")); c3, c5 = corner_for(300.0), corner_for(500.0); t = abs(c3 - MJ["isolation"]["300 Hz"]["passive"]["corner_Hz"]) < 0.01 and abs(c5 - MJ["isolation"]["500 Hz"]["passive"]["corner_Hz"]) < 0.01; ok &= t
    print("4. the isolation sum with gain 1 and the floor from 1 Hz reproduces missing17.py: corners %.2f and %.2f Hz for 300 and 500 Hz (on file %.2f, %.2f) -> %s" % (c3, c5, MJ["isolation"]["300 Hz"]["passive"]["corner_Hz"], MJ["isolation"]["500 Hz"]["passive"]["corner_Hz"], "PASS" if t else "FAIL"))
    PJ = json.load(open(HERE + "/point17.results.json")); best0, worst0 = PJ["measure"]["best_s"], PJ["measure"]["worst_s"]
    b_ = PT.move(0.020) + SETTLE + ACQ + MASK_MOVE; w_ = 2 * PT.move(0.200) + 2 * PT.move(0.013) + 3 * (SETTLE + ACQ) + MASK_MOVE; t = abs(b_ - best0) < 0.006 and abs(w_ - worst0) < 0.006; ok &= t
    print("5. the measurement times on file rebuilt from their parts: %.3f and %.3f s (%.2f, %.2f) -> %s" % (b_, w_, best0, worst0, "PASS" if t else "FAIL"))

    # ------------------------------------------------------------------ A
    print("\nA. LIGHT AND TIME FOR EACH LAYER (96 fields, 20 m/s2, 4 s exchange; the per-wafer measurements take %.2f to %.2f s as on file, restated in C)" % (best0, worst0))
    RES["layers"] = {}; P1 = P0 * RESERVE
    for dose in DOSES:
        row = {}
        for tag, P in (("design", P0), ("reserve", P1)):
            w, v = LB.wph(P, dose); wb, ww = LB.wph(P, dose, swap=4.0 + best0)[0], LB.wph(P, dose, swap=4.0 + worst0)[0]
            row[tag] = dict(speed=round(v, 4), no_measurement=round(w, 1), with_measurement=[round(ww, 1), round(wb, 1)], pulses=round(1e-3 / v * 5e4))
        nb, nw = need(REQUIRED, dose, 4.0 + best0), need(REQUIRED, dose, 4.0 + worst0)
        row["watts_for_130"] = [round(nb, 3), round(nw, 3)]; row["source_for_130"] = [round(BU.SOURCE_USED_W * nb / P0), round(BU.SOURCE_USED_W * nw / P0)]
        row["margin_W_design"] = [round(100 * (P0 / nw - 1), 1), round(100 * (P0 / nb - 1), 1)]; row["margin_W_reserve"] = [round(100 * (P1 / nw - 1), 1), round(100 * (P1 / nb - 1), 1)]
        RES["layers"]["%d" % round(dose / 10)] = row; d_, r_ = row["design"], row["reserve"]
        print("   %2.0f mJ/cm2: design %.2f W %.3f m/s %5.1f-%5.1f wafers/hour (%.1f unmeasured); reserve %.2f W %.3f m/s %5.1f-%5.1f (%.1f); 130 needs %.2f-%.2f W at the wafer (source %d-%d W); to spare in watts %+.1f%% to %+.1f%% at design, %+.1f%% to %+.1f%% at reserve"
              % (dose / 10, P0, d_["speed"], d_["with_measurement"][0], d_["with_measurement"][1], d_["no_measurement"], P1, r_["speed"], r_["with_measurement"][0], r_["with_measurement"][1], r_["no_measurement"], nb, nw, row["source_for_130"][0], row["source_for_130"][1],
                 row["margin_W_design"][0], row["margin_W_design"][1], row["margin_W_reserve"][0], row["margin_W_reserve"][1]))
    two, four = pole_fill(); plasma = math.pi * 0.01 * 5; acc2, acc4 = 26 * math.pi * 0.0625 * two, 26 * math.pi * 0.0625 * four
    RES["poles"] = dict(two_fill=round(two, 4), four_fill=round(four, 4), two_accepts=round(acc2, 3), four_accepts=round(acc4, 3), plasma_0p2mm=round(plasma, 3), fits_two=round(acc2 / plasma, 1), fits_four=round(acc4 / plasma, 1), plasma_mm_that_just_fits_four=round(2 * math.sqrt(acc4 / (5 * math.pi)), 2))
    print("   POLES: the lines' two poles fill %.1f%% of the pupil, the contacts' four %.1f%%; over the 26 x 1 mm strip they accept %.2f and %.2f mm2 sr; a 0.2 mm plasma over 5 sr (ASSUMED, as G4) has %.2f: it fits %.1f and %.1f times" % (100 * two, 100 * four, acc2, acc4, plasma, acc2 / plasma, acc4 / plasma))
    print("          the four-pole setting stops fitting for a plasma wider than %.2f mm. The illuminator's 66%% is an ALLOCATION for either setting; steering every facet's light to four places instead of two has no design here." % RES["poles"]["plasma_mm_that_just_fits_four"])

    # ------------------------------------------------------------------ B
    print("\nB. FLOOR VIBRATION with the image moved by the design's own sensitivities (budget/frame17.py)")
    FR = json.load(open(HERE + "/frame17.results.json")); share = dict((r[0], r[1]) for r in OV.ROWS)["mirror drift between calibrations"] / math.sqrt(24)
    side = [share / t_[1] for t_ in FR["tolerances"]]; tilt = [share / t_[0] for t_ in FR["tolerances"]]      # nm of image per nm sideways; per nrad of tilt
    RES["vibration"] = dict(image_per_nm_sideways=[round(x, 2) for x in side], image_per_nrad=[round(x, 2) for x in tilt], lever_m=list(LEVER), gains={}, cases={})
    print("   image moves, per nm a mirror moves sideways: %s nm; per nrad it tilts: %s nm (first to sixth mirror)" % (" ".join("%.2f" % x for x in side), " ".join("%.2f" % x for x in tilt)))
    G = [("as far as the carrier bends (missing17.py)", 1.0), ("sixth mirror moved sideways by the bending", side[5])]
    for L in LEVER: G += [("sixth mirror tilted by the bending over %.1f m" % L, tilt[5] / L), ("all six tilted independently over %.1f m" % L, math.sqrt(sum(x * x for x in tilt)) / L)]
    base = dict(f0=1.5, fn=500.0)
    for name, g in G:
        r1 = 3 * image_motion(gain=g, fmin=1.0, **base); r025 = 3 * image_motion(gain=g, fmin=0.25, **base); RES["vibration"]["gains"][name] = dict(gain=round(g, 2), row_from_1Hz=round(r1, 3), row_from_0p25Hz=round(r025, 3))
        print("   %-52s gain %5.2f: the proposed isolation (corner 1.5 Hz, carrier 500 Hz, passive) gives %.3f nm, %.3f with the floor continued to 0.25 Hz (row %.2f)" % (name, g, r1, r025, MS.ROW_VIB))
    r3 = [3 * image_motion(MJ["isolation"]["%d Hz" % fn]["passive"]["corner_Hz"], fn, fmin=0.25) for fn in (200.0, 300.0)]; RES["vibration"]["subhertz_corners_row"] = [round(x, 3) for x in r3]
    print("   missing17.py's own corners for 200 and 300 Hz carriers lie below 1 Hz; with the floor continued to 0.25 Hz they give %.2f and %.2f nm, not 0.08 (the referee: 0.19 and 0.13)" % (r3[0], r3[1]))
    gw = max(g for _, g in G); gs = tilt[5] / LEVER[0]; RES["vibration"]["gain_design"] = round(gs, 2); RES["vibration"]["gain_worst"] = round(gw, 2)
    print("   WHAT THE 0.08 nm ROW ASKS (floor from 0.25 Hz), for the sixth mirror tilted over 0.3 m (gain %.2f) and for the largest gain above (%.2f):" % (gs, gw))
    for tag, g in (("design", gs), ("worst", gw)):
        row = {}
        for fn in (500.0, 800.0, 1200.0, 2000.0):
            cp, ca = corner_for(fn, gain=g, fmin=0.25), corner_for(fn, gain=g, fmin=0.25, active=True); row["%d Hz" % fn] = dict(passive=None if cp is None else round(cp, 2), active=None if ca is None else round(ca, 2))
        for f0 in (1.0, 1.5, 3.0): row["carrier_for_corner_%.1f_Hz" % f0] = dict(passive=round(resonance_for(f0, gain=g, fmin=0.25)), active=round(resonance_for(f0, gain=g, fmin=0.25, active=True)))
        RES["vibration"]["cases"][tag] = row
        print("      gain %.2f: corner needed, passive / damped against inertial space: %s" % (g, "; ".join("carrier %d Hz: %s / %s Hz" % (fn, row["%d Hz" % fn]["passive"], row["%d Hz" % fn]["active"]) for fn in (500, 800, 1200, 2000))))
        print("                 carrier resonance needed: %s" % "; ".join("corner %.1f Hz: %d / %d Hz" % (f0, row["carrier_for_corner_%.1f_Hz" % f0]["passive"], row["carrier_for_corner_%.1f_Hz" % f0]["active"]) for f0 in (1.0, 1.5, 3.0)))
    print("   NOT in this: the tables' reaction forces, sound, pumps, coolant flow, more than one resonance, anything above 80 Hz; the floor below 1 Hz is an assumption; the lever arm is an assumption")

    # ------------------------------------------------------------------ C
    print("\nC. THE PER-WAFER MEASUREMENT ON A TABLE THAT HAS JUST MOVED (the table's own error averaged over the read; mass known to %.2f%% either way; three seeds)" % (100 * MASS))
    WAITS, READS = (0.016, 0.030, 0.050, 0.080, 0.120), (0.010, 0.020, 0.040); RES["measure"] = dict(moves={})
    floor = {}; r0 = [moved(0.013, MASS, s, tail=0.60) for s in SEEDS6]
    for rd in READS + (0.080,):
        n = int(round(rd * r0[0]["fs"])); vals = []
        for r in r0:
            e = r["err"][r["i0"] + int(0.2 * r["fs"]):] * 1e9; vals += [float(e[k:k + n].mean()) for k in range(0, len(e) - n, n)]
        floor[round(1e3 * rd)] = 3 * float(np.std(vals))
    RES["measure"]["standing_3sigma_by_read_ms"] = {"%d" % k: round(v, 4) for k, v in floor.items()}
    print("   a table standing still (200 ms or more after a move): its mean error over a read of 10 / 20 / 40 / 80 ms is %s nm (3 sigma): a 10 ms read cannot reach %.2f nm however long the wait" % (" / ".join("%.3f" % floor[k] for k in (10, 20, 40, 80)), READ_OK))
    for d in (0.013, 0.020, 0.200):
        runs = {ff: [moved(d, ff, s) for s in SEEDS3] for ff in (MASS, -MASS)}; tab = {}
        for rd in READS:
            for w in WAITS:
                per = {ff: [read_error(r, w, rd) for r in runs[ff]] for ff in runs}; common = max(abs(float(np.mean(v))) for v in per.values()); largest = max(abs(x) for v in per.values() for x in v)
                tab["%d/%d" % (round(1e3 * w), round(1e3 * rd))] = dict(largest=round(largest, 4), common=round(common, 4), scatter=round(max(max(v) - min(v) for v in per.values()), 4), with_standing=round(math.hypot(common, floor[round(1e3 * rd)]), 4))
        okk = [(w + rd, w, rd) for rd in READS for w in WAITS if tab["%d/%d" % (round(1e3 * w), round(1e3 * rd))]["with_standing"] <= READ_OK]; pick = min(okk) if okk else None
        RES["measure"]["moves"]["%d mm" % round(1e3 * d)] = dict(move_s=round(step_profile(d, A, 0.005)[1], 4), table=tab, pick=None if pick is None else dict(wait_ms=round(1e3 * pick[1]), read_ms=round(1e3 * pick[2])))
        print("   after a %3.0f mm move (%.0f ms): the part of the mean error that is the same every time, over a 10 ms read starting 16 / 30 / 50 / 80 / 120 ms after it: %s nm (largest single reading at 16 ms %.3f); over 40 ms: %s"
              % (1e3 * d, 1e3 * step_profile(d, A, 0.005)[1], " / ".join("%.3f" % tab["%d/10" % round(1e3 * w)]["common"] for w in WAITS), tab["16/10"]["largest"], " / ".join("%.3f" % tab["%d/40" % round(1e3 * w)]["common"] for w in WAITS))
              + ("; shortest wait and read with that part and the standing error together under %.2f nm: %d ms + %d ms" % (READ_OK, 1e3 * pick[1], 1e3 * pick[2]) if pick else "; NO combination tried is under %.2f nm" % READ_OK))
    mv = RES["measure"]["moves"]; p20, p13, p200 = mv["20 mm"]["pick"], mv["13 mm"]["pick"], mv["200 mm"]["pick"]
    if p20 and p13 and p200:
        best = PT.move(0.020) + (p20["wait_ms"] + p20["read_ms"]) / 1e3 + MASK_MOVE
        worst = 2 * PT.move(0.200) + 2 * PT.move(0.013) + (p200["wait_ms"] + p200["read_ms"]) / 1e3 + 2 * (p13["wait_ms"] + p13["read_ms"]) / 1e3 + MASK_MOVE
        RES["measure"].update(best_s=round(best, 3), worst_s=round(worst, 3), was=[best0, worst0], wph={})
        print("   RESTATED: %.2f s with three detector pairs on one plate (was %.2f), %.2f s with one detector pair at three positions (was %.2f)" % (best, best0, worst, worst0))
        for dose in (200.0, 300.0, 500.0):
            for tag, P in (("design", P0), ("reserve", P1)):
                wb, ww = LB.wph(P, dose, swap=4.0 + best)[0], LB.wph(P, dose, swap=4.0 + worst)[0]; nb, nw = need(REQUIRED, dose, 4.0 + best), need(REQUIRED, dose, 4.0 + worst)
                RES["measure"]["wph"]["%d/%s" % (round(dose / 10), tag)] = dict(wph=[round(ww, 1), round(wb, 1)], margin_W=[round(100 * (P / nw - 1), 1), round(100 * (P / nb - 1), 1)], watts_for_130=[round(nb, 3), round(nw, 3)], source_for_130=[round(BU.SOURCE_USED_W * nb / P0), round(BU.SOURCE_USED_W * nw / P0)])
                print("      %2.0f mJ/cm2, %-7s %.2f W: %.1f to %.1f wafers/hour; %+.1f%% to %+.1f%% in watts against 130 (which needs %.2f-%.2f W at the wafer, %d-%d W from the source)" % (dose / 10, tag, P, ww, wb, 100 * (P / nw - 1), 100 * (P / nb - 1), nb, nw, BU.SOURCE_USED_W * nb / P0, BU.SOURCE_USED_W * nw / P0))
    else:
        RES["measure"].update(best_s=None, worst_s=None, was=[best0, worst0]); print("   NOT RESTATED: no wait and read tried brings the table's error under %.2f nm" % READ_OK)
    print("   with three detector pairs read AT ONCE the table's sideways error is common to all three and drops out of the scale; a turn of the table does not, and one axis cannot say how large it is")
    print("   the table's own sensors see this error (in the model the error IS at the measured point): subtracting their reading would leave their noise; how the plate between sensor and detector flexes is not modelled")

    # ------------------------------------------------------------------ D
    print("\nD. THE TABLES BETWEEN TWO LAYERS, ALONG AND ACROSS THE SCAN, OVER %d EXPOSURES (noise seeds): a point entering the strip from 16 ms after the move ends, strip crossed at %.2f m/s" % (len(SEEDS40), V1))
    def run_all(kind, ff):
        out, tails = [], []
        for s in SEEDS40:
            if kind == "step": r = moved(0.026, ff, s, tail=0.45 - step_profile(0.026, A, 0.005)[1])
            else: r = flex.run(ff_err=ff, notch_err=0.0, seed=s, **(dict(DS.WAFER, v=V1, amax=A) if kind == "wafer" else dict(DS.MASK, v=4 * V1, amax=4 * A))); assert r["stable"]
            j = r["i0"] + int(round(SETTLE * r["fs"])); out.append(r["ma"][j:] * 1e9); tails.append(r["ma"][len(r["ma"]) - int(0.1 * r["fs"]):] * 1e9)
        n = min(len(t_) for t_ in out); return np.array([t_[:n] for t_ in out]), np.array(tails)
    def st(a): a = np.asarray(a); return dict(median=round(float(np.median(a)), 3), p90=round(float(np.percentile(a, 90)), 3), largest=round(float(a.max()), 3))
    def study(Pp, Nn, Qq):
        N = len(Pp); ones = [float(np.abs(t_).max()) for t_ in Pp]; onesn = [float(np.abs(t_).max()) for t_ in Nn]
        same = [float(np.abs(Pp[i] - Pp[j]).max()) for i, j in itertools.combinations(range(N), 2)]; near = [float(np.abs(Pp[i] - Qq[j]).max()) for i in range(N) for j in range(N) if i != j]; flip = [float(np.abs(Pp[i] - Nn[j]).max()) for i in range(N) for j in range(N)]
        six = dict(one=max(ones[:6]), same=max(float(np.abs(Pp[i] - Pp[j]).max()) for i, j in itertools.combinations(range(6), 2)), near=max(float(np.abs(Pp[i] - Qq[j]).max()) for i in range(6) for j in range(6) if i != j), flip=max(float(np.abs(Pp[i] - Nn[j]).max()) for i in range(6) for j in range(6)), three=max(ones[:3]))
        return dict(one=st(ones), one_other_sign=st(onesn), same=st(same), near=st(near), flip=st(flip), common=round(float(np.abs(Pp.mean(0)).max()), 3), first_six={k: round(v, 3) for k, v in six.items()})
    T = {}
    for kind in ("wafer", "mask", "step"):
        (Pp, tp), (Nn, _), (Qq, _) = run_all(kind, MASS), run_all(kind, -MASS), run_all(kind, MASS - 1e-4); T[kind] = study(Pp, Nn, Qq)
        if kind == "mask":
            ones = [float(np.abs(t_).max()) for t_ in tp]; two = [float(np.abs(tp[i] - tp[j]).max()) for i, j in itertools.combinations(range(len(tp)), 2)]; T["mask_standing"] = dict(one=st(ones), same=st(two))
    RJ = json.load(open(HERE + "/../stage/repeat17.results.json")); rw, rmk = RJ["wafer table"], RJ["mask table, at wafer scale"]; f6w, f6m = T["wafer"]["first_six"], T["mask"]["first_six"]
    t = max(abs(f6w["one"] - rw["largest_one_exposure"]), abs(f6w["same"] - rw["two_layers_same_mass_error"]), abs(f6w["flip"] - rw["two_layers_opposite_mass_error"]), abs(f6w["near"] - rw["two_layers_mass_error_changed_by_0p01_percent"]),
            abs(f6m["one"] - rmk["largest_one_exposure"]), abs(f6m["same"] - rmk["two_layers_same_mass_error"]), abs(f6m["flip"] - rmk["two_layers_opposite_mass_error"])) < 0.002; ok &= t
    print("   CHECK: the first six seeds reproduce stage/repeat17.py (wafer %.3f / %.3f / %.3f, mask %.3f / %.3f / %.3f: one exposure / two layers same mass error / reversed) -> %s" % (f6w["one"], f6w["same"], f6w["flip"], f6m["one"], f6m["same"], f6m["flip"], "PASS" if t else "FAIL"))
    names = (("wafer", "wafer table, along the scan"), ("mask", "mask table, along the scan"), ("step", "wafer table, across (the 26 mm step)"))
    for k, nm in names:
        x = T[k]; print("   %-38s largest error in one exposure: median %.3f, nine in ten under %.3f, largest of %d %.3f (largest of the first three seeds: %.3f; the row: 0.19); between two layers, median / nine in ten / largest: same mass error %.3f / %.3f / %.3f; moved 0.01%% %.3f / %.3f / %.3f; reversed %.3f / %.3f / %.3f"
                        % (nm, x["one"]["median"], x["one"]["p90"], len(SEEDS40), x["one"]["largest"], x["first_six"]["three"], x["same"]["median"], x["same"]["p90"], x["same"]["largest"], x["near"]["median"], x["near"]["p90"], x["near"]["largest"], x["flip"]["median"], x["flip"]["p90"], x["flip"]["largest"]))
    ms_ = T["mask_standing"]; print("   %-38s one exposure %.3f / %.3f / %.3f (the row: 0.04); between two layers %.3f / %.3f / %.3f" % ("mask table, across (standing still)", ms_["one"]["median"], ms_["one"]["p90"], ms_["one"]["largest"], ms_["same"]["median"], ms_["same"]["p90"], ms_["same"]["largest"]))
    G2 = {}
    for stat in ("median", "p90", "largest"):
        G2[stat] = dict(along=dict(rows=[T["wafer"]["one"][stat], T["mask"]["one"][stat]], same=round(T["wafer"]["same"][stat] + T["mask"]["same"][stat], 3), near=round(T["wafer"]["near"][stat] + T["mask"]["near"][stat], 3), flip=round(T["wafer"]["flip"][stat] + T["mask"]["flip"][stat], 3)),
                        across=dict(rows=[T["step"]["one"][stat], ms_["one"][stat]], same=round(T["step"]["same"][stat] + ms_["same"][stat], 3), near=round(T["step"]["near"][stat] + ms_["same"][stat], 3), flip=round(T["step"]["flip"][stat] + ms_["same"][stat], 3)))
    cr = dict((r[0], r[1]) for r in OV.CROSS_ROWS); wx, mx = cr["wafer table, after the sideways step"], cr["mask table, standing error"]
    RES["tables"] = dict(seeds=len(SEEDS40), wafer_along=T["wafer"], mask_along=T["mask"], wafer_across=T["step"], mask_across=T["mask_standing"], group_two_layers=G2, booked_two_layers=dict(along=round(2 ** 0.5 * 0.38, 3), across=round(2 ** 0.5 * (wx + mx), 3)))
    for stat, label in (("median", "the median pair of exposures"), ("p90", "nine pairs in ten"), ("largest", "the largest pair")):
        g = G2[stat]; print("   THE SCAN GROUP between two layers, two tables added linearly, %-28s along: %.3f same mass error, %.3f moved 0.01%%, %.3f reversed (booked %.3f); across: %.3f / %.3f / %.3f (booked %.3f)"
                            % (label + ":", g["along"]["same"], g["along"]["near"], g["along"]["flip"], 2 ** 0.5 * 0.38, g["across"]["same"], g["across"]["near"], g["across"]["flip"], 2 ** 0.5 * (wx + mx)))
    RES["validation_ok"] = bool(ok); print("\nvalidation: %s" % ("ALL PASS" if ok else "FAIL"))
    RES["script_sha256"] = hashlib.sha256(open(__file__, "rb").read()).hexdigest(); json.dump(RES, open(HERE + "/layer17.results.json", "w"), indent=1, sort_keys=True); return ok
if __name__ == "__main__": sys.exit(0 if main() else 1)
