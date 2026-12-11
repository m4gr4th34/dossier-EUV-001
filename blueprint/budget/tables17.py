#!/usr/bin/env python3
"""Chapter 2, chain 8 run 2 (ledger E46, G22): THE TABLES BETWEEN TWO LAYERS - A RULE, A CALIBRATION, ONE STATISTIC.

The ninth referee's first two findings: (1) the overlay figure rested on 'the mass the controllers assume is held to 0.01% between
two layers', an assumption the design contradicted (two wafer tables, no rule on table or scan direction, nothing holding the
force a motor gives per unit of acceleration over days); (2) the tables were counted at 'nine pairs in ten' in a budget that
promises three standard deviations. This script answers both with a design change and one statistic.

THE DESIGN CHANGE. Do not HOLD an unknown gain error constant; MEASURE it. Before each lot each table makes N calibration scans
of the ordinary scan profile, and the controller sets its feedforward gain to the value that takes the gain-shaped part out of
the measured following error (one least-squares step). What is left is the scatter of that estimate, which is set by sensor and
force noise and is the same whichever table is used and whatever its error was. The model:

   measured error y(t) = b(t) + e g(t) + n(t)     b: the error with a perfect gain (noise-free run)
                                                    g: the error per unit of gain error (two noise-free runs)
   estimate  e_hat = <y, g> / <g, g> = e + beta + eps,   beta = <b, g>/<g, g> (the same every time),  eps: the scatter
   after the step the gain error is -(beta + eps_bar), eps_bar the mean of N scans' scatter.

THREE CHECKS OF THE ESTIMATOR against answers it was not built from: it recovers a gain error of a different size and sign; its
scatter with a signal present equals the scatter of noise-only runs projected the same way; and it is no smaller than the bound
white sensor noise alone would give. ONE CHECK OF THE RESULT: with the gain error taken out, the two tables between two layers
must come close to ninth17.py's 'same mass error' figure, which that script computed without any calibration.

THE STATISTIC. Every figure is the mean plus three standard deviations over 120 noise seeds, over the field's own length, from
16 ms after the move ends, at 0.30 m/s. Stage runs go through ninth17.traces (blueprint/stage/flex.py), unchanged.

THE RULE AND ITS COST. Both layers of a critical pair on the same wafer table; every field scanned the same way in both layers
(same field layout, same start). The cost of the first is at most one idle table slot per lot, of the second nothing.
Writes tables17.results.json. Changes no booked row: budget/overlay17.py stays as version 1.4's record."""
import sys, os, math, json, hashlib, itertools
import numpy as np, inspect
HERE = os.path.dirname(os.path.abspath(__file__))
for p in ("", "/../light", "/../stage", "/../heat", "/../throughput", "/../imaging"): sys.path.insert(0, HERE + p)
import overlay17 as OV, usecase17 as UC, grouping17 as GP, flex, design17 as DS, ninth17 as N9, layer17 as L17
REQUIREMENT_ONE, REQUIREMENT_TWO = 1.4, 2.0     # ledger U9; budget/require17.py holds the same pair and refuses these results if they differ
def spare(v, t): return 100.0 * (t - v) / t
V1, A, SETTLE, NSEED, E0, NCAL, FS = N9.V1, N9.A, N9.SETTLE, N9.NSEED, 3e-4, 4, 20000.0
SENS = inspect.signature(flex.run).parameters["sens"].default          # 60 pm per sample: the model's position-sensor noise
FIELD_S = N9.FIELD_S; NF = int(round(FIELD_S * FS)); STEP = 0.026; LOT = 25; EXCHANGE_S = 4.0
KINDS = (("wafer", "wafer table, along the scan"), ("mask", "mask table, along the scan"), ("step", "wafer table, across the scan (after the 26 mm step)"))
def base(kind): return dict(DS.MASK, v=4 * V1, amax=4 * A) if kind == "mask" else dict(DS.WAFER, v=V1, amax=A)
def run(kind, ff, seed, **kw):
    """One run of the stage model: the scan (wafer, mask) or the sideways step between fields (step). Errors in metres at wafer scale."""
    b = base(kind); b.update(kw)
    if kind != "step": r = flex.run(ff_err=ff, notch_err=0.0, seed=seed, **b)
    else:
        keep = flex.profile; flex.profile = lambda v, amax, tj: L17.step_profile(STEP, amax, tj)
        try: r = flex.run(ff_err=ff, notch_err=0.0, seed=seed, T_end=0.45, **b)
        finally: flex.profile = keep
    assert r["stable"]; return r
def window(r): return r["i0"] + int(0.03 * FS)                       # the calibration reads the move and 30 ms after it
def trace(kind, ff, seed):
    r = run(kind, ff, seed); j = r["i0"] + int(round(SETTLE * FS)); return r["ma"][j:j + NF] * 1e9, r["ma"][len(r["ma"]) - int(0.1 * FS):] * 1e9
def st(a):
    a = np.asarray(a, float); return dict(median=float(np.median(a)), p90=float(np.percentile(a, 90)), p997=float(np.percentile(a, 99.7)), mean3=float(a.mean() + 3 * a.std()), largest=float(a.max()))
def pairs(P, Q=None): Q = P if Q is None else Q; return [float(np.abs(P[i] - Q[j]).max()) for i in range(len(P)) for j in range(len(Q)) if i != j]
def opposite(P): return [float(np.abs(P[i] + P[j][::-1]).max()) for i in range(len(P)) for j in range(len(P)) if i != j]
def rnd(d, n=3): return {k: round(v, n) for k, v in d.items()}
def wph_with_rule(wph, idle_s, cal_s): c = 3600.0 / wph; return LOT * 3600.0 / (LOT * c + idle_s + cal_s)
def main():
    RES = {}; ok = True; seeds = range(1, NSEED + 1); print("STAGE RUNS (%d seeds, three axes) ..." % NSEED, flush=True)
    N = json.load(open(HERE + "/ninth17.results.json")); LY = json.load(open(HERE + "/layer17.results.json")); PF = json.load(open(HERE + "/../imaging/profile17.results.json"))
    CAL, TR, TAIL, DR = {}, {}, {}, {}
    for kind, _ in KINDS:
        sens = SENS / base(kind).get("demag", 1.0)      # the position sensor's noise per sample, at wafer scale
        r0, r1 = run(kind, 0.0, 1, sens=0.0, fdist=0.0), run(kind, 1e-3, 1, sens=0.0, fdist=0.0); w = window(r0)
        b = r0["err"][:w]; g = (r1["err"][:w] - b) / 1e-3; gg = float(g @ g); beta = float(b @ g) / gg
        def est(ff, s): r = run(kind, ff, s); y = r["err"][:w] + sens * np.random.default_rng(50000 + s).standard_normal(w); return float(y @ g) / gg
        eh = np.array([est(E0, 1000 + s) for s in seeds]); eps = eh - E0 - beta
        other = np.array([est(-1e-4, 3000 + s) for s in range(1, 25)]); noise = np.array([est(0.0, 2000 + s) for s in range(1, 41)]) - beta
        white = sens / math.sqrt(gg)
        CAL[kind] = dict(beta=beta, sigma_one_scan=float(eps.std()), sigma_noise_only=float(noise.std()), white_bound=white, recovered_other=float(other.mean() - beta), recovered_se=float(other.std() / math.sqrt(len(other))),
                         mean_scatter=float(eps.mean()), window_ms=1000.0 * w / FS)
        rng = np.random.default_rng(7 + len(kind)); ebar = np.array([rng.choice(eps, NCAL, replace=False).mean() for _ in seeds])
        T_, tails = zip(*[trace(kind, -(beta + ebar[i]), s) for i, s in enumerate(seeds)]); TR[kind] = np.array(T_); TAIL[kind] = np.array(tails)
        if kind != "step": DR[kind] = np.array([trace(kind, -(beta + ebar[i]) + 1e-4, 4000 + s)[0] for i, s in enumerate(seeds)])
        print("   %s: done" % kind, flush=True)
    print("VALIDATION")
    for kind, name in KINDS:
        c = CAL[kind]
        t1 = abs(c["recovered_other"] - (-1e-4)) < max(4 * c["recovered_se"], 2e-6); t2 = 0.6 < c["sigma_one_scan"] / c["sigma_noise_only"] < 1.67; t3 = c["sigma_one_scan"] >= 0.9 * c["white_bound"]; ok &= t1 and t2 and t3
        print("   %-52s a gain error of -100 ppm is recovered as %+.2f ppm (+-%.2f) -> %s; scatter of one scan %.2f ppm against %.2f ppm from noise-only runs -> %s; white-noise bound %.2f ppm -> %s"
              % (name + ":", 1e6 * c["recovered_other"], 1e6 * c["recovered_se"], "PASS" if t1 else "FAIL", 1e6 * c["sigma_one_scan"], 1e6 * c["sigma_noise_only"], "PASS" if t2 else "FAIL", 1e6 * c["white_bound"], "PASS" if t3 else "FAIL"))
    S = {k: dict(one=st([np.abs(x).max() for x in TR[k]]), pair=st(pairs(TR[k])), opposite=st(opposite(TR[k]))) for k in TR}
    for k in DR: S[k]["drift"] = st(pairs(TR[k], DR[k]))
    S["mask_standing"] = dict(one=st([np.abs(x).max() for x in TAIL["mask"]]), pair=st(pairs(TAIL["mask"])))
    same90 = N["finding1"]["same"]["p90"]["scan_group"]; mine90 = S["wafer"]["pair"]["p90"] + S["mask"]["pair"]["p90"]; t = abs(mine90 / same90 - 1) < 0.15; ok &= t
    print("   the two tables between two layers with the gain error taken out, nine pairs in ten: %.3f nm; ninth17.py's 'same mass error' figure, computed without calibration: %.3f nm -> %s" % (mine90, same90, "AGREES" if t else "DIFFERS"))
    print("\nA. THE CALIBRATION (one least-squares step on the following error of N = %d ordinary moves, before each lot)" % NCAL)
    for kind, name in KINDS:
        c = CAL[kind]; print("   %-52s scatter of one scan %.2f ppm of the gain (1 sigma); of %d scans %.2f ppm; left at 3 sigma %.2f ppm (the condition it replaces: 100 ppm, 0.01%%); the fixed part of the step, the same every time: %+.1f ppm; window %.0f ms"
                             % (name + ":", 1e6 * c["sigma_one_scan"], NCAL, 1e6 * c["sigma_one_scan"] / math.sqrt(NCAL), 3e6 * c["sigma_one_scan"] / math.sqrt(NCAL), 1e6 * c["beta"], c["window_ms"]))
    print("   IN THE MODEL only sensor and force noise limit the estimate. What would limit it in hardware - force that varies with position, an amplifier or motor warming during the lot - is NOT modelled; it is carried below as a drift of 100 ppm inside a lot.")
    print("\nB. THE TABLES AT THE MEAN PLUS THREE STANDARD DEVIATIONS, gain re-identified before each lot (nm; median in brackets)")
    old = N["finding2"]["rows"]
    for kind, name in KINDS:
        x = S[kind]; print("   %-52s one exposure %.3f (%.3f); between two layers %.3f (%.3f); second layer scanned the opposite way %.3f%s"
                           % (name + ":", x["one"]["mean3"], x["one"]["median"], x["pair"]["mean3"], x["pair"]["median"], x["opposite"]["mean3"], ("; a drift of 0.01%% of the gain inside the lot: %.3f" % x["drift"]["mean3"]) if "drift" in x else ""))
    ms = S["mask_standing"]; print("   %-52s one exposure %.3f (%.3f); between two layers %.3f" % ("mask table, across the scan (standing still):", ms["one"]["mean3"], ms["one"]["median"], ms["pair"]["mean3"]))
    print("   without the calibration (ninth17.py, mass error 0.03%%): one exposure %.3f / %.3f nm (wafer / mask, along)" % (old["wafer"]["mean3"], old["mask"]["mean3"]))
    G = dict(along=S["wafer"]["pair"]["mean3"] + S["mask"]["pair"]["mean3"], along_opposite=S["wafer"]["opposite"]["mean3"] + S["mask"]["opposite"]["mean3"], along_drift=S["wafer"]["drift"]["mean3"] + S["mask"]["drift"]["mean3"],
             across=S["step"]["pair"]["mean3"] + ms["pair"]["mean3"], across_opposite=S["step"]["opposite"]["mean3"] + ms["pair"]["mean3"])
    along = list(OV.ROWS) + UC.NEW; across = list(OV.CROSS_ROWS) + UC.NEW; ch, cx = OV.grouped(along, GP.FIVE), OV.grouped(across, GP.FIVE)
    cr = dict((r[0], r[1]) for r in OV.CROSS_ROWS); bx = cr["wafer table, after the sideways step"] + cr["mask table, standing error"]
    cha = lambda v: math.sqrt(ch ** 2 - 2 * 0.38 ** 2 + v ** 2); chx = lambda v: math.sqrt(cx ** 2 - 2 * bx ** 2 + v ** 2)
    s17 = sorted(3 * PF[k]["sampled"]["17"] for k in ("f2", "f3")); R1, R2 = REQUIREMENT_ONE, REQUIREMENT_TWO; sp = spare
    C = dict(along=cha(G["along"]), along_opposite=cha(G["along_opposite"]), along_drift=cha(G["along_drift"]), across=chx(G["across"]), across_opposite=chx(G["across_opposite"]))
    t = abs(cha(2 ** 0.5 * 0.38) - ch) < 1e-9 and abs(chx(2 ** 0.5 * bx) - cx) < 1e-9 and abs(ch - 1.2264) < 5e-4 and abs(cx - 1.1411) < 5e-4; ok &= t
    print("\n   CHECK: with the booked scan group put back the totals are the booked %.3f / %.3f nm -> %s" % (ch, cx, "PASS" if t else "FAIL"))
    pq = [math.sqrt(C["along"] ** 2 + 0.3 ** 2 + x ** 2) for x in s17]; pb = [0.3 + math.hypot(C["along"], x) for x in s17]
    print("\nC. THE BUDGET BY CAUSE WITH THESE TABLES (five groups; every other group as booked; nm), against the requirement of %.1f nm on one machine" % R1)
    print("   two tables between two layers: %.3f along the scan (%.3f booked, %.3f under the mass condition at 3 sigma), %.3f across (%.3f booked)" % (G["along"], 2 ** 0.5 * 0.38, N["finding2"]["scan_group"]["p997"], G["across"], 2 ** 0.5 * bx))
    for key, label in (("along", "identical layers, along the scan"), ("across", "identical layers, across the scan"), ("along_opposite", "along, second layer scanned the opposite way"), ("across_opposite", "across, the step taken the opposite way"), ("along_drift", "along, the gain drifting 0.01% inside the lot")):
        print("   %-52s %.3f nm: %+.1f%% under %.1f nm (comparison %.3f nm: %+.1f%%)" % (label + ":", C[key], sp(C[key], R1), R1, OV.TARGET_ONE, sp(C[key], OV.TARGET_ONE)))
    print("   lines over contacts, 0.3 nm counted as random:      %.3f-%.3f nm (%+.1f%% to %+.1f%%); counted as an offset: %.3f-%.3f nm (%+.1f%% to %+.1f%%)" % (pq[0], pq[1], sp(pq[1], R1), sp(pq[0], R1), pb[0], pb[1], sp(pb[1], R1), sp(pb[0], R1)))
    room = math.sqrt((0.8 * R2) ** 2 - C["along_drift"] ** 2)
    print("   another wafer table, identical layers: the same %.3f nm as far as the tables' gain goes (%.3f with the drift), against %.1f nm: %+.1f%%. Errors fixed to a table (its clamp, its mirrors) cancel on the same table and not on another; no row holds them. Room for them before a fifth is lost under %.1f nm: %.2f nm" % (C["along"], C["along_drift"], R2, sp(C["along_drift"], R2), R2, room))
    print("\nD. THE RULE AND ITS COST (lot of %d wafers; exchange %.0f s; calibration %d moves per axis and table)" % (LOT, EXCHANGE_S, NCAL))
    cal_s = 2 * NCAL * (2 * 0.25 + 0.12)                         # two tables; per round: a scan each way and a sideways step, with their settling
    W = {}
    for key in ("20/design", "20/reserve"):
        w = LY["measure"]["wph"][key]["wph"]; W[key] = dict(no_rule=w, best=[wph_with_rule(x, 0.0, cal_s) for x in w], exchange=[wph_with_rule(x, EXCHANGE_S, cal_s) for x in w], idle_slot=[wph_with_rule(x, 3600.0 / x, cal_s) for x in w])
        print("   %-12s %.1f-%.1f wafers/hour without the rule; with it and the calibration: %.1f-%.1f if the lot starts on the right table, %.1f-%.1f if one empty exchange is needed, %.1f-%.1f if a whole table slot idles (worst case)"
              % (key + ":", *w, *W[key]["best"], *W[key]["exchange"], *W[key]["idle_slot"]))
    print("   calibration time per lot: %.1f s. Same scan direction: the route over the wafer is fixed by the field layout and the starting corner, so the rule costs nothing while both layers use the same layout" % cal_s)
    RES = dict(calibration={k: dict(sigma_one_scan_ppm=round(1e6 * c["sigma_one_scan"], 2), sigma_noise_only_ppm=round(1e6 * c["sigma_noise_only"], 2), white_bound_ppm=round(1e6 * c["white_bound"], 2), left_3sigma_ppm=round(3e6 * c["sigma_one_scan"] / math.sqrt(NCAL), 2),
                                    beta_ppm=round(1e6 * c["beta"], 1), recovered_other_ppm=round(1e6 * c["recovered_other"], 2), window_ms=round(c["window_ms"], 1)) for k, c in CAL.items()}, scans=NCAL, drift_ppm=100, requirement=dict(one=REQUIREMENT_ONE, two=REQUIREMENT_TWO),
               tables={k: {q: rnd(v) for q, v in x.items()} for k, x in S.items()}, group={k: round(v, 3) for k, v in G.items()}, changing={k: round(v, 3) for k, v in C.items()},
               spare={k: round(sp(v, R1), 1) for k, v in C.items()}, comparison={k: round(sp(v, OV.TARGET_ONE), 1) for k, v in C.items()}, other_table_spare=round(sp(C["along_drift"], R2), 1), room_for_table_differences=round(room, 2),
               pair=dict(random=[round(x, 3) for x in pq], offset=[round(x, 3) for x in pb], random_spare=[round(sp(pq[1], R1), 1), round(sp(pq[0], R1), 1)], offset_spare=[round(sp(pb[1], R1), 1), round(sp(pb[0], R1), 1)]),
               booked=dict(along=round(ch, 3), across=round(cx, 3), group_along=round(2 ** 0.5 * 0.38, 3), group_across=round(2 ** 0.5 * bx, 3)), uncalibrated_rows=dict(wafer=old["wafer"]["mean3"], mask=old["mask"]["mean3"]),
               same_mass_error_p90=dict(ninth17=same90, here=round(mine90, 3)), rule=dict(lot=LOT, calibration_s=round(cal_s, 1), wph={k: {q: [round(x, 1) for x in v] for q, v in d.items()} for k, d in W.items()}),
               seeds=NSEED, validation_ok=bool(ok), script_sha256=hashlib.sha256(open(__file__, "rb").read()).hexdigest())
    json.dump(RES, open(HERE + "/tables17.results.json", "w"), indent=1, sort_keys=True, ensure_ascii=False); print("\nvalidation: %s" % ("ALL PASS" if ok else "FAIL")); return ok
if __name__ == "__main__": sys.exit(0 if main() else 1)
