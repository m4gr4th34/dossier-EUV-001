#!/usr/bin/env python3
"""Chapter 2, chain 10 run 2 (ledger E61): AN OVERLAY BUDGET THAT DOES NOT LEAN ON A READING FINER THAN WHAT IS PUBLISHED.

Version 1.6 re-zeroed the image at every wafer from one reading through the optics taken as good to 0.045 nm. The eleventh
referee pass (finding 1; eleventh17.py, ledger E58) showed that the one published figure for such a sensor, 0.43 nm, is what is
left after ten wafers are averaged (ledger U26): read as noise that averages, one reading is 1.36 nm. This script rebuilds the 34
rows exactly as eleventh17.py does (no model is edited) and scores the ways the machine could re-zero its image, for layers
printed alike along and across the scan against 1.4 nm:

 R0  version 1.6 as it stood; and the same with three stale inputs corrected (finding 11): the frame's scale at the 15 mK bound
     on its mean temperature, alignment at the wafer's edge, the plates' mismatch named an allowance;
 R1  the published sensor read once at every wafer (1.36 nm in the reading row and in the scale row; the plate's mark at the
     1.0 nm on file for an alignment sensor, U15, sixteen marks averaged);
 R2  no re-zero inside a lot: as on file (a perfect zero at the lot's start), with the stale inputs corrected, and with the zero
     at the lot's start taken from K alignments of the published sensor;
 R3  a RUNNING AVERAGE of the readings of the last N wafers: the noise falls as 1 / sqrt(N); what the average cannot follow of the
     frame's slow state is its lag, half of N - 1 wafers, on a state taken to cross its per-lot bound steadily in one lot
     (25 wafers), on top of the fifth of that bound version 1.6 already allowed inside one wafer;
 R3' the same if 0.43 nm were a figure for ONE alignment (the other reading of the source), and if the frame's state could move
     a fifth of its bound in every wafer (the harsh reading of version 1.6's own allowance);
 R4  K readings at every wafer as well, IF readings taken a fraction of a second apart are independent (nothing read says so);
 R5  what would restore a fifth: the largest single-reading noise, and the factor on the frame's three per-lot bounds.
For the position taken (R3 with the N that leaves least) it then gives layers unlike, judgement 6 (slow states cycling or at
their limits) and the pair of layers scored two ways (decision D4): the machine's part against 1.4 nm, the whole pair against
2.0 nm with 1.9 nm beside it. The fixed terms of the pair are those on file, computed for the poles of version 1.6, NOT for the
poles of chain 10 run 1.

CHECKS: 1 the rows total to rows17.py's figures; 2 'once a lot' is rows17.py's; 3 the reading at 1.36 nm reproduces packages17.py
within 2% and the scale-row case reproduces eleventh17.py; 4 the running average against an INDEPENDENT time series (a ramp read
with noise, averaged over N wafers, two layers differenced) within 3%; and, as a finding not a check, what the same average
leaves of a state that swings as a sine once in one, two and four lots.
Run: python3 noread17.py (about eight minutes). Writes noread17.results.json."""
import sys, os, math, json, hashlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import eleventh17 as E11
def _r(p): return json.load(open(HERE + "/../" + p))
ONE, TWO, NEXT, RULE = 1.4, 2.0, 1.9, 0.20
PUBLISHED, WAFERS, MARK, MARKS, LOT, IN_WAFER = 0.43, 10, 1.0, 16, 25, 0.20            # nm after WAFERS wafers are averaged (U26); nm a mark (U15); marks read on the plate; wafers a lot; G24's share
SINGLE = round(PUBLISHED * math.sqrt(WAFERS), 2); MK_BOUND = 15.0; SENSOR_WAS = 0.035; PER_MARK_S = 0.14; EXTRA_READ_S = 0.07                # s for each further reading with a plate that carries three detectors (30 ms to settle, 40 ms to read: layer17.py)
NS = (1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25)
def spare(v, t): return 100.0 * (t - v) / t
def build():
    R = {}; ok = True; like, un, SO, RW, LT = E11.rows_both(); RW17, PK, E58, PL, AX, L17, L20 = (_r(p) for p in ("budget/rows17.results.json", "budget/packages17.results.json", "budget/eleventh17.results.json", "budget/placed17.results.json", "imaging/across17.results.json", "budget/light17.results.json", "budget/light20.results.json"))
    tot = lambda L, i=0, **kw: E11.total(L, i, **kw); both = lambda L, **kw: [round(tot(L, i, **kw), 3) for i in (0, 1)]; row = lambda L, s: [q for q in L if q["row"].startswith(s)][0]
    def swap(L, s, one, **kw): return [dict(q, one=one, **kw) if q["row"].startswith(s) else q for q in L]
    core = math.sqrt(row(like, "scale across the scan")["one"][1] ** 2 - SENSOR_WAS ** 2); fs15 = RW.FRAME_PPB * 1e-9 * MK_BOUND * 1e-3 * RW.WAFER_R * 1e9; edge = MARK * math.sqrt(5.0 / 60.0)
    bounds = [[5 * x for x in q["one"]] for q in like if "inside one wafer: a fifth of the bound" in q["row"]]; B = [sum(b[i] for b in bounds) for i in (0, 1)]
    def frame(L, f, g=1.0): return [dict(q, one=[x * g * f / IN_WAFER for x in q["one"]]) if "inside one wafer: a fifth of the bound" in q["row"] else q for q in L]
    def stale(L): return swap(swap(swap(L, "the frame's scale across the wafer", [fs15, fs15]), "alignment sensor and mark quality", [edge, edge]), "heat removal by the plates", row(L, "heat removal by the plates")["one"], status="ALLOWANCE")
    def reading(L, r): return swap(swap(L, "the per-wafer reading", [r, r]), "scale across the scan", [0.0, math.hypot(core, r)])
    def plate(L, p): return swap(L, "the alignment sensor reading the plate", [p, p])
    def lag(N, rate="ramp"): return min(1.0, IN_WAFER + (N - 1) / float(LOT)) if rate == "ramp" else min(1.0, IN_WAFER * (N + 1) / 2.0)
    def r3(L, N, s=SINGLE, K=1, g=1.0, rate="ramp"): return plate(reading(frame(stale(L), lag(N, rate), g), s / math.sqrt(N * K)), MARK / math.sqrt(MARKS * N))
    R["inputs"] = dict(published_nm=PUBLISHED, wafers_averaged=WAFERS, one_reading_nm=SINGLE, plate_mark_nm=MARK, plate_marks=MARKS, plate_marks_s=round(MARKS * PER_MARK_S, 2), scale_core_nm=round(core, 4), frame_scale_at_15mK=round(fs15, 3), frame_scale_was=round(row(like, "the frame's scale across the wafer")["one"][0], 4),
                       alignment_at_edge=round(edge, 3), alignment_was=round(row(like, "alignment sensor and mark quality")["one"][0], 3), frame_bounds_a_lot=[round(x, 3) for x in B], allowances=sum(1 for q in stale(like) if q.get("status") == "ALLOWANCE"), rows=len(like))
    # ---------------------------------------------------------------- checks 1-3
    f = RW17["final"]; r0 = both(like); u0 = both(un); t = r0 == f["like"] and u0 == f["unlike"]; ok &= t
    print("check 1: the rows rebuilt total to rows17.py's figures (%.3f / %.3f alike, %.3f / %.3f unlike) -> %s" % (*r0, *u0, "PASS" if t else "FAIL"), flush=True)
    r2 = both(SO.once_a_lot(like)); t = r2[0] == f["once_a_lot"]; ok &= t; print("check 2: 'once a lot' as on file gives %.3f nm along the scan (rows17.py: %.3f) -> %s" % (r2[0], f["once_a_lot"], "PASS" if t else "FAIL"), flush=True)
    c136 = both(swap(like, "the per-wafer reading", [SINGLE, SINGLE])); pk = PK["reading"]["cases"]["the reported figure if it is what averaging ten wafers leaves (x 3.16 for one)"]["like"]; cax = round(tot(reading(like, PUBLISHED), 1), 3)
    t = all(abs(a / b - 1) < 0.02 for a, b in zip(c136, pk)) and abs(cax - E58["reading"]["across_with_scale_row"]) < 0.004; ok &= t
    print("check 3: the reading row at %.2f nm gives %.3f / %.3f nm (packages17.py's shortcut: %.3f / %.3f); at 0.43 nm with the scale row's sensor changed too, %.3f nm across (eleventh17.py: %.3f) -> %s" % (SINGLE, *c136, *pk, cax, E58["reading"]["across_with_scale_row"], "PASS" if t else "FAIL"), flush=True)
    # ---------------------------------------------------------------- check 4: the running average against a time series
    rng = np.random.default_rng(31); worst = 0.0; ts = {}
    for N in (5, 10):
        v = B[0] * (N - 1) / float(LOT); n = 400000; d = np.zeros(n)
        for sgn in (1.0, -1.0):
            rate = rng.uniform(-2 * B[0] / LOT, 2 * B[0] / LOT, n); k = np.arange(N); x = rate[:, None] * k[None, :]; z = x + rng.standard_normal((n, N)) * SINGLE / 3.0; d += sgn * (x[:, -1] - z.mean(1))
        sim = float(np.percentile(np.abs(d), 99.73)); mini = [dict(cause="a", row="lag", kind="bound", one=[v, v]), dict(cause="b", row="noise", kind="noise", one=[SINGLE / math.sqrt(N)] * 2)]; mod = tot(mini, 0); worst = max(worst, abs(sim / mod - 1)); ts[str(N)] = dict(time_series=round(sim, 3), rows=round(mod, 3))
    t = worst < 0.03; ok &= t; R["average_check"] = dict(cases=ts, worst_percent=round(100 * worst, 1))
    print("check 4: a ramp read with noise and averaged over N wafers, two layers differenced, against the two rows the budget carries for it: N = 5: %.3f / %.3f nm; N = 10: %.3f / %.3f nm; largest difference %.1f%% (allowed 3%%) -> %s" % (ts["5"]["time_series"], ts["5"]["rows"], ts["10"]["time_series"], ts["10"]["rows"], 100 * worst, "PASS" if t else "FAIL"), flush=True)
    sine = {}
    for P in (LOT, 2 * LOT, 4 * LOT):
        k = np.arange(4000); x = np.sin(2 * np.pi * k / P); sine[str(P // LOT)] = {str(N): round(float(np.abs(x - np.convolve(x, np.ones(N) / N, mode='full')[:len(x)])[200:].max()), 3) for N in (5, 10)}
    R["sine"] = dict(lots_per_swing=sine, ramp={str(N): round((N - 1) / float(LOT), 3) for N in (5, 10)})
    print("   finding: of a state that swings as a sine once in 1 / 2 / 4 lots, an average over 10 wafers cannot follow %.2f / %.2f / %.2f of its size (the ramp the budget assumes: %.2f)" % (sine["1"]["10"], sine["2"]["10"], sine["4"]["10"], R["sine"]["ramp"]["10"]), flush=True)
    # ---------------------------------------------------------------- the alternatives
    C = {}
    def case(key, name, L, note, **kw): v = both(L); C[key] = dict(name=name, like=v, spare=[round(spare(x, ONE), 1) for x in v], inside=bool(max(v) <= ONE), fifth=bool(max(v) <= (1 - RULE) * ONE), note=note, **kw); print("   %-4s %-86s %.3f / %.3f nm (%+.1f%% / %+.1f%%)" % (key, name[:86], *v, *C[key]["spare"]), flush=True)
    print("THE ALTERNATIVES, layers printed alike, along / across the scan, against %.1f nm" % ONE)
    case("R0", "Version 1.6 as it stood: one reading at every wafer, taken as good to 0.045 nm", like, "the reading is %.0f times finer than one reading of the published sensor" % (SINGLE / 0.045))
    case("R0s", "the same with the stale inputs corrected", stale(like), "frame scale %.3f nm (was %.4f), alignment %.3f nm (was %.3f)" % (fs15, R["inputs"]["frame_scale_was"], edge, R["inputs"]["alignment_was"]))
    case("R1", "The published sensor read once at every wafer (%.2f nm), the plate's mark from %d marks" % (SINGLE, MARKS), plate(reading(stale(like), SINGLE), MARK / math.sqrt(MARKS)), "nothing averaged over wafers")
    case("R2", "No re-zero inside a lot, a perfect zero at its start (as on file)", SO.once_a_lot(like), "the figure version 1.6 printed")
    perfect = plate(reading(frame(stale(like), 1.0), 0.0), 0.0); case("R2s", "the same with the stale inputs corrected", perfect, "still a perfect zero, and no reading at all")
    for K in (10, 66):
        case("R2k%d" % K, "the same, the zero at the lot's start from %d alignments of the published sensor" % K, plate(reading(frame(stale(like), 1.0), SINGLE / math.sqrt(K)), MARK / math.sqrt(100)), "%d alignments and 100 plate marks once a lot" % K)
    sweep = {N: both(r3(like, N)) for N in NS}; Nb = WAFERS; R["sweep"] = {str(N): v for N, v in sweep.items()}; R["sweep_least"] = dict(N=min(NS, key=lambda N: max(sweep[N])), like=sweep[min(NS, key=lambda N: max(sweep[N]))])                    # the position taken averages the ten wafers the source itself reports
    case("R3", "A running average of the last %d wafers' readings: the published sensor as published" % Nb, r3(like, Nb), "the frame's state taken to cross its bound steadily in one lot; noise %.2f nm, lag %.2f of the bound" % (SINGLE / math.sqrt(Nb), lag(Nb)), N=Nb)
    sw43 = {N: both(r3(like, N, PUBLISHED)) for N in (1, 2, 3, 4, 6)}; N43 = min(sw43, key=lambda N: max(sw43[N])); R["sweep_if_one_alignment"] = {str(N): v for N, v in sw43.items()}
    case("R3a", "the same if %.2f nm were the figure for ONE alignment: no averaging" % PUBLISHED, r3(like, 1, PUBLISHED), "the other reading of the source", N=1)
    case("R3b", "and with that figure averaged over %d wafers" % N43, r3(like, N43, PUBLISHED), "only if what is left at 0.43 nm still averages", N=N43)
    swh = {N: both(r3(like, N, rate="fifth")) for N in (3, 4, 5, 6, 8)}; Nh = min(swh, key=lambda N: max(swh[N])); R["sweep_harsh"] = {str(N): v for N, v in swh.items()}
    case("R3h", "the running average if the frame's state could move a fifth of its bound in every wafer (best: %d wafers)" % Nh, r3(like, Nh, rate="fifth"), "the harsh reading of version 1.6's own allowance", N=Nh)
    best4 = {}
    for K in (4, 10):
        sw = {N: both(r3(like, N, K=K)) for N in (2, 3, 4, 5, 6, 8)}; N4 = min(sw, key=lambda N: max(sw[N])); best4[K] = N4
        case("R4k%d" % K, "%d readings at every wafer and a running average of %d wafers, IF the readings are independent" % (K, N4), r3(like, N4, K=K), "nothing read says readings a fraction of a second apart are independent", N=N4, K=K, extra_s=round((K - 1) * EXTRA_READ_S, 2))
    R["cases"] = C
    # ---------------------------------------------------------------- R5: what would restore a fifth
    lim = (1 - RULE) * ONE; quick = lambda L: max(E11.total(L, i, n=300000) for i in (0, 1))
    def best_s(s): return min(quick(r3(like, N, s)) for N in (3, 4, 5, 6, 8))
    lo, hi = 0.3, 1.0
    for _ in range(6):
        mid = 0.5 * (lo + hi); lo, hi = (mid, hi) if best_s(mid) <= lim else (lo, mid)
    s_star = lo
    def best_g(g): return min(quick(r3(like, N, g=g)) for N in (10, 12, 15, 20))
    lo, hi = 0.0, 0.6; g0 = best_g(0.0)
    for _ in range(6):
        mid = 0.5 * (lo + hi); lo, hi = (mid, hi) if best_g(mid) <= lim else (lo, mid)
    g_star = lo; G27 = dict(sensors_pm=6.0, mounts_pm=8.0, frame_mK=0.8)
    R["for_a_fifth"] = dict(limit_nm=round(lim, 3), one_reading_nm=round(s_star, 2), gap=round(SINGLE / s_star, 1), frame_factor=round(g_star, 2), with_no_frame_drift_nm=round(g0, 3), frame_then={k: round(v * g_star, 1) for k, v in G27.items()}, frame_now=G27, on_file_pm=10.0,
                            floor_no_reading_no_frame=both(plate(reading(frame(stale(like), 0.0), 0.0), 0.0)))
    print("R5: a fifth (%.2f nm) needs one reading good to %.2f nm (%.1f times better than %.2f nm), or the frame's three per-lot bounds at %.2f of what is carried (sensors %.1f pm, mounts %.1f pm, %.1f mK)" % (lim, s_star, SINGLE / s_star, SINGLE, g_star, *R["for_a_fifth"]["frame_then"].values()), flush=True)
    # ---------------------------------------------------------------- the position taken
    Lc, Uc = r3(like, Nb), r3(un, Nb); lk, ul = C["R3"]["like"], both(Uc); masks, sem = PL["masks"], PL["sem_as_offset"]; fx = {c["key"]: c["fixed"] for c in PL["cases"]}; fa = AX["fixed3"]; FX = dict(along=dict(D=fx["D"], E=fx["E"]), across=dict(D=fa["order8"], E=fa["at17"]))
    pair = {}
    for i, d in enumerate(("along", "across")):
        pair[d] = {}
        for k in ("D", "E"):
            part = [round(math.hypot(ul[i], FX[d][k][j]), 3) for j in (0, 1)]; whole = [round(math.sqrt(ul[i] ** 2 + FX[d][k][j] ** 2 + masks ** 2) + sem[j], 3) for j in (0, 1)]
            pair[d][k] = dict(machine_part=part, part_spare=[round(spare(part[1], ONE), 1), round(spare(part[0], ONE), 1)], whole=whole, whole_spare=[round(spare(whole[1], TWO), 1), round(spare(whole[0], TWO), 1)], whole_spare_next=[round(spare(whole[1], NEXT), 1), round(spare(whole[0], NEXT), 1)])
    R["chosen"] = dict(N=Nb, noise_nm=round(SINGLE / math.sqrt(Nb), 2), lag=round(lag(Nb), 2), like=lk, spare=C["R3"]["spare"], unlike=ul, cycling=both(Lc, shape="cycling"), limits=both(Lc, shape="limits"), pair=pair, fixed_terms_are_for="the poles of version 1.6")
    R["chosen"]["cycling_spare"] = [round(spare(x, ONE), 1) for x in R["chosen"]["cycling"]]; R["chosen"]["limits_spare"] = [round(spare(x, ONE), 1) for x in R["chosen"]["limits"]]
    # ---------------------------------------------------------------- time and light
    c = L17["cost_s"]; e_well = c["calibration"] + c["plate"]; e_worst = e_well + c["idle_slot"]; ceil = [L20["cases"]["A1"]["end_W"][0], L20["cases"]["A2"]["end_W"][0]]; K = 10; t10 = round(c["readings"][0] + (K - 1) * EXTRA_READ_S, 2); need10 = LT.watts(t10 + e_worst)
    R["time"] = dict(readings_s=c["readings"], unchanged_for_the_position_taken=True, plate_marks_s=round(MARKS * PER_MARK_S, 2), idle_slot_s=L17["marks"]["slot_s"], wafer_marks_s=L17["marks"]["all_s"], ten_readings_s=t10, ten_readings_need_W=round(need10, 3), ten_readings_spare_at_allocation=round(spare(need10, ceil[0]), 1), ten_readings_spare_low_end=round(spare(need10, ceil[1]), 1), worst_need_as_counted_W=L20["needed"]["worst"][1])
    R["validation_ok"] = bool(ok); return R
def table(R):
    C, ch = R["cases"], R["chosen"]; sp = lambda v: "%+.1f%% / %+.1f%%" % tuple(v); order = ("R0", "R0s", "R1", "R2", "R2s", "R2k10", "R2k66", "R3", "R3h", "R3a", "R3b", "R4k4", "R4k10")
    out = ["| | How the image is re-zeroed | Layers alike, along / across (nm) | Spare under 1.4 nm | Inside 1.4 nm? | A fifth to spare? | What it rests on |", "|---|---|---|---|---|---|---|"]
    for k in order:
        c = C[k]; out.append("| %s | %s | %.3f / %.3f | %s | %s | %s | %s |" % ("W" + k[1:].replace("2k", "2, K = ").replace("4k", "4, K = "), ("**%s (the position taken)**" % c["name"]) if k == "R3" else c["name"], *c["like"], sp(c["spare"]), "yes" if c["inside"] else "NO", "yes" if c["fifth"] else "NO", c["note"]))
    out += ["", "| The position taken (W3), pair of layers; fixed terms as on file, for the poles of version 1.6 | Along the scan (nm) | Spare | Across the scan (nm) | Spare |", "|---|---|---|---|---|"]
    r = lambda v: "%.3f to %.3f" % tuple(v); s2 = lambda v: "%+.1f%% to %+.1f%%" % tuple(v)
    out.append("| Layers unlike, changing errors only | %.3f | | %.3f | |" % tuple(ch["unlike"]))
    for k, n in (("D", "profile fitted to order 8"), ("E", "profile measured at 17 places")):
        a, x = ch["pair"]["along"][k], ch["pair"]["across"][k]
        out.append("| The machine's part against 1.4 nm, %s | %s | %s | %s | %s |" % (n, r(a["machine_part"]), s2(a["part_spare"]), r(x["machine_part"]), s2(x["part_spare"])))
        out.append("| The whole pair against 2.0 nm, %s | %s | %s (under 1.9 nm: %s) | %s | %s (under 1.9 nm: %s) |" % (n, r(a["whole"]), s2(a["whole_spare"]), s2(a["whole_spare_next"]), r(x["whole"]), s2(x["whole_spare"]), s2(x["whole_spare_next"])))
    out.append("| Layers alike with slow states cycling / at their limits (judgement 6) | %.3f / %.3f | %+.1f%% / %+.1f%% | %.3f / %.3f | %+.1f%% / %+.1f%% |" % (ch["cycling"][0], ch["limits"][0], ch["cycling_spare"][0], ch["limits_spare"][0], ch["cycling"][1], ch["limits"][1], ch["cycling_spare"][1], ch["limits_spare"][1]))
    return "\n".join(out)
if __name__ == "__main__":
    R = build(); R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest(); json.dump(R, open(HERE + '/noread17.results.json', 'w'), indent=1, sort_keys=True)
    print(table(R)); print(json.dumps(R["for_a_fifth"])); print(json.dumps(R["time"])); print("\nvalidation: %s" % ("ALL PASS" if R["validation_ok"] else "FAIL")); sys.exit(0 if R["validation_ok"] else 1)
