#!/usr/bin/env python3
"""Chapter 2, chain 6 run 3: LIGHT, TABLES AND HEAT AS ONE DESIGN POINT AT THE SOURCE'S RESERVE.

The seventh referee pass (finding 1) showed the source's reserve could not be called the light margin, because
spending it broke the sharpness budget (mirror heat) and asked the tables for a speed they were never simulated
at; and (finding 2) that the cross-scan claim needs a measurement at every wafer for which the speed claim left
0.08 s. Run 2 took the position (H13) that heaters hold the mirrors at the reserve state. This script asks what
the REST of the machine does at the reserve, 1.2 x 1.30 W = 1.56 W at the wafer:

  A. light and speed: wafers/hour, scan speed, margin in watts and in wafers against the author's 130;
  B. the two tables re-simulated at that speed (stage/flex.py through stage/design17.py's reader), at the
     design's 20 m/s2 and at 30 m/s2;
  C. the wafer's heat and its cooling plates (heat/wafer.py, heat/plates17.py's gap conductance);
  D. dose: fewer pulses land on each point of a faster wafer;
  E. the time the per-wafer measurements through the optics need (cross-scan scale; offset of fine lines), from
     photons and table moves, and what it costs in wafers/hour at the design level and at the reserve.

Nothing here designs a heater, a sensor or an illuminator. Writes point17.results.json."""
import sys, os, math, json, hashlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
for p in ("", "/../light", "/../stage", "/../heat", "/../throughput"): sys.path.insert(0, HERE + p)
import budget as LB, budgets17 as BU, overlay17 as OV, flex, design17 as DS, wafer as W, plates17 as PL
REQUIRED, P0, RESERVE, DOSE, REP = 130.0, 1.30, 1.20, 200.0, 5e4
SETTLE, MASS, ROW_TABLE = 0.016, 3e-4, 0.19            # the settling time the throughput books, how well the moving mass is known, the overlay row each table has
E_PH = 91.84 * 1.602e-19                               # J, a 13.5 nm photon
def power_for(target, **kw):
    lo, hi = 0.5, 4.0
    for _ in range(60):
        mid = 0.5 * (lo + hi); lo, hi = (mid, hi) if LB.wph(mid, DOSE, **kw)[0] < target else (lo, mid)
    return hi
def tables(v, a):
    """Largest moving-average error (overlay) and moving deviation (blur) entering the strip SETTLE after acceleration ends, wafer table and mask table at wafer scale."""
    out = {}
    for name, base in (("wafer", dict(DS.WAFER, v=v, amax=a)), ("mask", dict(DS.MASK, v=4 * v, amax=4 * a))):
        worst = (0.0, 0.0)
        for ne in (0.0, 0.01, -0.02):
            rs = [flex.run(ff_err=MASS, notch_err=ne, seed=s, **base) for s in (1, 2, 3)]
            if not all(r["stable"] for r in rs): return None
            worst = (max(worst[0], max(DS.at(r, SETTLE)[0] for r in rs)), max(worst[1], max(DS.at(r, SETTLE)[1] for r in rs)))
        out[name] = worst
    return out
def move(d, a=20.0, vmax=1.0):
    """Rest-to-rest move of distance d at +-a, never faster than vmax."""
    return 2 * math.sqrt(d / a) if math.sqrt(d * a) <= vmax else d / vmax + vmax / a
def photons_for(sigma, pitch, contrast):
    """Photons needed to place a fringe of the given pitch and contrast to sigma (1 sigma), shot noise only: sigma = pitch / (2 pi) x sqrt(2) / (contrast sqrt(N))."""
    return 2.0 * (pitch / (2 * math.pi * contrast * sigma)) ** 2
def main():
    RES = {}; ok = True
    print("VALIDATION")
    w0, v0 = LB.wph(P0, DOSE); t1 = abs(w0 - 130.4) < 0.05 and abs(v0 - 0.25) < 1e-9; ok &= t1
    print("1. the design level reproduces the figures on file: %.1f wafers/hour at %.3f m/s -> %s" % (w0, v0, "PASS" if t1 else "FAIL"))
    tb0 = tables(v0, 20.0); t2 = abs(tb0["wafer"][0] - 0.18) < 0.006 and abs(tb0["mask"][0] - 0.17) < 0.006; ok &= t2
    print("2. the tables at the design speed reproduce E19: wafer %.3f nm (0.18), mask %.3f nm (0.17) -> %s" % (tb0["wafer"][0], tb0["mask"][0], "PASS" if t2 else "FAIL"))
    rng = np.random.default_rng(7); N, C, p = 20000, 0.5, 34.0; x = np.arange(64) / 64.0 * p; est = []
    for _ in range(4000):
        n = rng.poisson(N / 64.0 * (1 + C * np.cos(2 * math.pi * x / p))); est.append(math.atan2(-(n * np.sin(2 * math.pi * x / p)).sum(), (n * np.cos(2 * math.pi * x / p)).sum()) * p / (2 * math.pi))
    sim = float(np.std(est)); frm = p / (2 * math.pi) * math.sqrt(2) / (C * math.sqrt(N)); t3 = abs(sim / frm - 1) < 0.05; ok &= t3
    print("3. photon formula: a 34 nm fringe of contrast 0.5 with 20,000 photons is placed to %.4f nm in 4,000 simulated readings, %.4f nm by formula -> %s" % (sim, frm, "PASS" if t3 else "FAIL"))
    PJ = json.load(open(HERE + "/../heat/plates17.results.json")); r0 = W.run(ks=1e12, dose=DOSE, v=v0, slit=1e-3, cool=0.95, lp=2.5e-3, gp=PL.h_gap(400.0)); t4 = abs(r0["lin_max"] * 1e9 - PJ["runs"]["400_1.0_95"]["left_nm"]) < 0.006; ok &= t4
    print("4. the wafer model at the design speed reproduces plates17.py: %.2f nm left (%.2f on file) -> %s" % (r0["lin_max"] * 1e9, PJ["runs"]["400_1.0_95"]["left_nm"], "PASS" if t4 else "FAIL"))

    print("\nA. LIGHT AND SPEED")
    P1 = P0 * RESERVE; w1, v1 = LB.wph(P1, DOSE); need = power_for(REQUIRED); w1b, _ = LB.wph(P1, DOSE, a=30.0); w0b, _ = LB.wph(P0, DOSE, a=30.0)
    print("   design level %.2f W: %.3f m/s, %.1f wafers/hour (requirement %.0f needs %.3f W: %.1f%% to spare in watts, %.1f%% in wafers)" % (P0, v0, w0, REQUIRED, need, 100 * (P0 / need - 1), 100 * (w0 / REQUIRED - 1)))
    print("   reserve %.2f W: %.3f m/s, %.1f wafers/hour: %.1f%% to spare in watts, %.1f%% in wafers; with 30 m/s2 tables %.1f wafers/hour (%.1f at the design level)" % (P1, v1, w1, 100 * (P1 / need - 1), 100 * (w1 / REQUIRED - 1), w1b, w0b))
    src = BU.SOURCE_USED_W * RESERVE; both = src * RESERVE
    print("   the source: %.0f W used, %.0f W asked for. If the whole %.0f W is spent on speed nothing covers an illuminator below its 66%% allocation or a fading collector;" % (BU.SOURCE_USED_W, src, src))
    print("   a margin of a fifth AND a reserve of a fifth would ask the source for %.0f W, with the wafer never given more than %.2f W" % (both, P1))
    RES["light"] = dict(P_design=P0, P_reserve=round(P1, 3), v_design=round(v0, 3), v_reserve=round(v1, 3), wph_design=round(w0, 1), wph_reserve=round(w1, 1), power_needed=round(need, 3), margin_W_design=round(100 * (P0 / need - 1), 1),
                        margin_W_reserve=round(100 * (P1 / need - 1), 1), margin_wph_reserve=round(100 * (w1 / REQUIRED - 1), 1), wph_reserve_30=round(w1b, 1), wph_design_30=round(w0b, 1), source_asked=round(src), source_for_both=round(both))

    print("\nB. THE TABLES at the reserve's speed (mass known to %.2f%%, entering the strip %.0f ms after acceleration ends; worst of three notch errors and three noise seeds)" % (100 * MASS, 1e3 * SETTLE))
    RES["tables"] = {}
    for tag, v, a in (("design, 20 m/s2", v0, 20.0), ("reserve, 20 m/s2", v1, 20.0), ("reserve, 30 m/s2", v1, 30.0), ("design, 30 m/s2", v0, 30.0)):
        tb = tb0 if tag == "design, 20 m/s2" else tables(v, a)
        if tb is None: print("   %-18s UNSTABLE" % tag); RES["tables"][tag] = None; continue
        rows = [("wafer table", tb["wafer"][0]), ("mask table", tb["mask"][0])]; rr = [(n_, x_, t_, s_, c_) for n_, x_, t_, s_, c_ in OV.ROWS]
        sub = [(n_, (tb["wafer"][0] if n_.startswith("wafer table") else tb["mask"][0] if n_.startswith("mask table") else x_)) for n_, x_, t_, s_, c_ in rr]; q = math.sqrt(sum(x_ * x_ for _, x_ in sub)); base = math.sqrt(sum(x_ * x_ for _, x_, _, _, _ in rr))
        fits = tb["wafer"][0] <= ROW_TABLE and tb["mask"][0] <= ROW_TABLE
        print("   %-18s wafer %.3f nm (blur %.2f), mask %.3f nm (blur %.2f) against rows of %.2f -> %s; one exposure's rows with these in place %.3f nm (table as budgeted %.3f)" % (tag, tb["wafer"][0], tb["wafer"][1], tb["mask"][0], tb["mask"][1], ROW_TABLE, "inside" if fits else "OUTSIDE", q, base))
        RES["tables"][tag] = dict(wafer=round(tb["wafer"][0], 3), mask=round(tb["mask"][0], 3), wafer_blur=round(tb["wafer"][1], 2), mask_blur=round(tb["mask"][1], 2), inside=bool(fits), one_exposure=round(q, 3), budgeted=round(base, 3), two_layers=round(q * math.sqrt(2), 3))

    print("\nC. THE WAFER'S HEAT: the dose is the same, so each field takes the same energy, delivered a fifth faster")
    RES["wafer"] = {}
    for tag, v in (("design", v0), ("reserve", v1)):
        flux = DOSE * v / (2 * 2.5e-3); row = {}
        for p_, a_ in ((400, 1.0), (400, 0.5)):
            for cool in (1.0, 0.95, 0.9):
                r = W.run(ks=1e12, dose=DOSE, v=v, slit=1e-3, cool=cool, lp=2.5e-3, gp=PL.h_gap(p_, a=a_)); row["%d_%.1f_%d" % (p_, a_, round(100 * cool))] = dict(left_nm=round(r["lin_max"] * 1e9, 3), plate_K=round(-r["tp"], 1))
        rn = W.run(ks=1e12, dose=DOSE, v=v, slit=1e-3); row["no_plates"] = round(rn["lin_max"] * 1e9, 3); row["flux_each"] = round(flux)
        a100, a95 = row["400_1.0_100"]["left_nm"], row["400_1.0_95"]["left_nm"]; row["match_for_row_percent"] = round(5.0 * (0.20 - a100) / (a95 - a100), 1) if a95 > a100 else None; RES["wafer"][tag] = row      # how closely removal must match the dose for the 0.20 nm row (straight line between the 100% and 95% runs)
        print("   %-8s each plate removes %.0f W/m2; plates %.1f K (%.1f K if half the molecules take the wall's temperature) below the wafer; left after the per-field correction with removal matched to 100 / 95 / 90%%: %.2f / %.2f / %.2f nm (row 0.20); no plates %.2f nm"
              % (tag, flux, row["400_1.0_100"]["plate_K"], row["400_0.5_100"]["plate_K"], row["400_1.0_100"]["left_nm"], row["400_1.0_95"]["left_nm"], row["400_1.0_90"]["left_nm"], row["no_plates"]) + "; the row asks removal matched within %.1f%%" % row["match_for_row_percent"])

    print("\nD. DOSE: pulses landing on a point crossing the 1 mm strip at %.0f kHz" % (REP / 1e3))
    d = BU.DOSE; RES["dose"] = {}
    for tag, v in (("design", v0), ("reserve", v1)):
        n = 1e-3 / v * REP; at = d["at_point"] * math.sqrt(d["pulses"] / n); tot = math.hypot(at, d["sensor"]); RES["dose"][tag] = dict(pulses=round(n), at_point=round(at, 3), total=round(tot, 3), spare_percent=round(100 * (1 - tot / d["allowed"]), 1))
        print("   %-8s %.0f pulses: %.3f%% at a point, %.3f%% with the sensor, of %.1f%% allowed: %.1f%% to spare" % (tag, n, at, tot, d["allowed"], 100 * (1 - tot / d["allowed"])))
    n1 = 1e-3 / v1 * REP; lim = math.sqrt((0.8 * d["allowed"]) ** 2 - d["sensor"] ** 2); pn = d["pulse_noise"] * lim / (d["at_point"] * math.sqrt(d["pulses"] / n1)); RES["dose"]["pulse_noise_for_a_fifth"] = round(pn, 2)
    print("   to keep a fifth to spare at the reserve the pulse-to-pulse noise must be %.2f%% where %.1f%% is allowed now (or the source must fire faster)" % (pn, d["pulse_noise"]))

    print("\nE. TIME FOR THE PER-WAFER MEASUREMENTS THROUGH THE OPTICS (cross-scan scale to 0.05 nm; offset of fine lines)")
    irr = P0 / (26e-3 * 1e-3); mark = (20e-6) ** 2; chain = 0.01; rate = irr * mark * chain / E_PH; RES["measure"] = {}
    for tag, pitch, C in (("mark at the product's pitch (34 nm fringe, contrast 0.5)", 34.0, 0.5), ("coarse mark (200 nm fringe, contrast 0.8)", 200.0, 0.8)):
        Np = photons_for(0.05, pitch, C); print("   %-56s %.2e photons for 0.05 nm; a 20 um mark passing 1%% of its light to the detector collects them in %.1e s" % (tag, Np, Np / rate)); RES["measure"][tag.split(" (")[0]] = dict(photons=float("%.3g" % Np), seconds=float("%.2g" % (Np / rate)))
    acq, mask_move = 0.010, 0.030
    best = move(0.020) + SETTLE + acq + mask_move                                        # three detector pairs on one plate, 20 mm off the path to the first field
    worst = 2 * move(0.200) + 2 * move(0.013) + 3 * (SETTLE + acq) + mask_move           # one detector pair, three positions across the arc, 200 mm away and back
    print("   photons are not the limit; table moves are. One plate with three detector pairs 20 mm off the path: %.2f s. One detector pair, three positions 13 mm apart, 200 mm away and back: %.2f s" % (best, worst))
    print("   (allowances: %.0f ms to settle and %.0f ms to read at each position, %.0f ms for the mask table to bring its marks into the light, moves at 20 m/s2 up to 1 m/s; what the 4 s exchange already contains is not broken down on file)" % (1e3 * SETTLE, 1e3 * acq, 1e3 * mask_move))
    RES["measure"].update(best_s=round(best, 2), worst_s=round(worst, 2))
    for tag, w in (("design", w0), ("reserve", w1)):
        T = 3600.0 / w; spare = 3600.0 / REQUIRED - T; wb, ww = 3600.0 / (T + best), 3600.0 / (T + worst); Pw = P0 if tag == "design" else P0 * RESERVE; nb, nw = power_for(REQUIRED, swap=4.0 + best), power_for(REQUIRED, swap=4.0 + worst)
        RES["measure"][tag] = dict(margin_W_best=round(100 * (Pw / nb - 1), 1), margin_W_worst=round(100 * (Pw / nw - 1), 1), spare_s=round(spare, 2), wph_best=round(wb, 1), wph_worst=round(ww, 1), margin_best=round(100 * (wb / REQUIRED - 1), 1), margin_worst=round(100 * (ww / REQUIRED - 1), 1))
        print("   %-8s %.2f s to spare per wafer against %.0f wafers/hour; with the measurement %.1f to %.1f wafers/hour (%+.1f%% to %+.1f%% in wafers, %+.1f%% to %+.1f%% in watts)" % (tag, spare, REQUIRED, ww, wb, 100 * (ww / REQUIRED - 1), 100 * (wb / REQUIRED - 1), 100 * (Pw / nw - 1), 100 * (Pw / nb - 1)))
    RES["validation_ok"] = bool(ok); print("\nvalidation: %s" % ("ALL PASS" if ok else "FAIL"))
    RES["script_sha256"] = hashlib.sha256(open(__file__, "rb").read()).hexdigest(); json.dump(RES, open(HERE + "/point17.results.json", "w"), indent=1, sort_keys=True); return ok
if __name__ == "__main__": sys.exit(0 if main() else 1)
