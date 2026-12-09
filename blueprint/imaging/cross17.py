"""Sixth referee pass, drafter's reruns (ledger E27, E28). What the 'bow' corrector of distort17.py does ACROSS the scan, which distort17.py
computed and never used; whether placement can be corrected on both axes at once; and what a PAIR of machines sees.
Run: python3 cross17.py   (uses distort17.py's cached ray-trace matrices; a few minutes). Writes cross17.results.json."""
import sys, os, math, json, hashlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, HERE + '/../optics'); sys.path.insert(0, HERE + '/../budget')
import distort17 as DT, shift17 as SH
CHANGING = 0.83          # nm, the changing errors of two layers at 3 sigma (overlay17.py, same machine)
ONE_EXPOSURE = 0.5867    # nm, one exposure at 3 sigma

if __name__ == "__main__":
    from scipy.stats import norm
    from scipy.optimize import brentq
    dy, dx, dz, base = DT.influence(); a17 = DT.slopes_all(17.0); XS, PHI = DT.XS, DT.PHI; a = a17[1]; ok = True; RES = {}
    print("VALIDATION of cross17.py")
    # 1. the sign of the cross-scan term. The design is symmetric about its axis, so a coarse mark's RADIAL response to a mirror moved RADIALLY
    #    must be the same at every point of the arc; only one sign of the cross-scan tilt slope satisfies that.
    amark = np.zeros(36); amark[1] = a; Y = dy + dz @ amark; worst = {}
    for s in (-a, a):
        Xc = dx + s * dz[:, :, 2]; w = 0.0
        for i in range(6):
            ref = Y[4, 5 * i + 1]
            for k in range(9):
                sp, cp = math.sin(PHI[k]), math.cos(PHI[k]); rad = sp * (sp * Xc[k, 5 * i + 4] + cp * Xc[k, 5 * i + 1]) + cp * (sp * Y[k, 5 * i + 4] + cp * Y[k, 5 * i + 1]); w = max(w, abs(rad / ref - 1))
        worst[s] = w
    t1 = worst[-a] < 1e-5 and worst[a] > 1e-3; print("1. rotational symmetry fixes the cross-scan slope at %+.1f nm per nm of tilt: radial response the same along the arc to %.1e (the other sign: %.1e) -> %s" % (-a, worst[-a], worst[a], "PASS" if t1 else "FAIL")); ok &= t1
    D = dy + dz @ a17; X = dx - a * dz[:, :, 2]; C = np.eye(9) - 1 / 9.0
    Wc = np.concatenate([np.concatenate([dz[k][:, 4:], (dz[k][:, 3:4] - dz[:, :, 3].mean(0)[:, None])], 1).T for k in range(9)])
    wf = lambda m: math.sqrt(((Wc @ m) ** 2).sum() / 9)
    bow = XS ** 2 - (XS ** 2).mean(); bow = bow / (bow[8] - bow[4])
    P = np.linalg.pinv(np.vstack([D, 1e3 * Wc])); m = P @ np.concatenate([bow, np.zeros(Wc.shape[0])]); g = D @ m; x = X @ m
    ratio = (x[8] - x[4]) / (g[8] - g[4]); pure = math.sin(PHI[8]) / (1 - math.cos(PHI[8]))
    t2 = abs(abs(ratio) / pure - 1) < 0.05; print("2. the bow corrector as distort17.py computes it: 1 nm of bow (end against centre) comes with %.2f nm across the scan at the strip's end; a pure change of magnification gives sin/(1-cos) = %.2f -> %s" % (ratio, pure, "PASS" if t2 else "FAIL")); ok &= t2
    print("ALL PASS" if ok else "VALIDATION FAILED - do not use")
    if not ok: sys.exit(1)
    RES.update(bow_cross_ratio=round(abs(ratio), 2), pure_magnification_ratio=round(pure, 2))
    print("\n1. CAN THE BOW BE HAD WITHOUT THE CROSS-SCAN CHANGE? One nm of bow asked for; cross-scan variation along the strip penalised (an offset is free)")
    sweep = []
    for wx in (0.1, 1.0, 10.0, 1e3):
        m2 = np.linalg.pinv(np.vstack([D, 1e3 * Wc, wx * (C @ X)])) @ np.concatenate([bow, np.zeros(Wc.shape[0] + 9)]); g2 = D @ m2; x2 = C @ X @ m2
        print("   weight %-6g: bow reached %.3f nm, cross-scan left %.3f nm (largest), wavefront added %.5f nm, largest movement %.1f um or urad (free corrector: %.2f)" % (wx, g2[8] - g2[4], np.abs(x2).max(), wf(m2), np.abs(m2).max(), np.abs(m).max()))
        sweep.append(dict(weight=wx, bow=round(float(g2[8] - g2[4]), 3), cross=round(float(np.abs(x2).max()), 3), move=round(float(np.abs(m2).max()), 2)))
    RES["bow_with_cross_held"] = sweep
    print("\n2. RANDOM MACHINES (0.04 nm per mirror over all the area the strip uses), 17 nm lines along the scan and a coarse feature across it, nm, 1 sigma")
    G4 = SH.strip_geometry(); sd = lambda v: float(np.sqrt(np.mean(np.array(v) ** 2))); sr = math.sqrt(2) * ONE_EXPOSURE / 3
    for beta in (2.0, 3.0):
        cf, _, _, _ = SH.asbuilt(beta, G=G4, norm="aperture"); Ey = cf @ a17; Ex = -a * cf[:, :, 2]; key = "f%d" % beta; RES[key] = {}
        lin = np.array([r - np.polyval(np.polyfit(XS, r, 1), XS) for r in Ey]); xsc = np.array([r - np.polyval(np.polyfit(XS, r, 1), XS) for r in Ex])
        print("   spectrum 1/f^%d: along the scan after an offset and a rotation %.3f; across the scan, as built, after an offset and a scale %.3f" % (beta, sd(lin), sd(xsc)))
        RES[key].update(scan_offset_rotation=round(sd(lin), 3), cross_asbuilt_offset_scale=round(sd(xsc), 3), two_machines_no_bow=round(math.hypot(CHANGING, 3 * math.sqrt(2) * sd(lin)), 2))
        for label, A, both in (("scan only (as published)", np.vstack([D, 1e3 * Wc]), 0), ("both axes at once", np.vstack([D, 1e3 * Wc, C @ X]), 1)):
            Pi = np.linalg.pinv(A); ry = []; rx = []; mv = []
            for t in range(cf.shape[0]):
                mm = -Pi @ np.concatenate([Ey[t], np.zeros(Wc.shape[0])] + ([C @ Ex[t]] if both else [])); ry.append(Ey[t] + D @ mm); rx.append(C @ (Ex[t] + X @ mm)); mv.append(np.abs(mm).max())
            ry, rx = np.array(ry), np.array(rx)
            print("     corrector %-26s: scan %.3f, cross-scan %.3f; movements up to %.1f um or urad (95%% of machines); between two machines at 3 sigma: scan %.2f (with the changing errors %.2f), cross-scan %.2f from the fixed part alone"
                  % (label, sd(ry), sd(rx), np.percentile(mv, 95), 3 * math.sqrt(2) * sd(ry), math.hypot(CHANGING, 3 * math.sqrt(2) * sd(ry)), 3 * math.sqrt(2) * sd(rx)))
            RES[key]["both" if both else "scan_only"] = dict(scan=round(sd(ry), 3), cross=round(sd(rx), 3), move95=round(float(np.percentile(mv, 95)), 1), two_scan_total=round(math.hypot(CHANGING, 3 * math.sqrt(2) * sd(ry)), 2), two_cross_fixed=round(3 * math.sqrt(2) * sd(rx), 2))
            if not both: R = ry
        rs = np.random.default_rng(1); out = []
        for _ in range(3000):
            i, j = rs.choice(len(R), 2, replace=False); d = R[i] - R[j]; out.append(brentq(lambda q: np.mean(norm.sf((q - d) / sr) + norm.cdf((-q - d) / sr)) - 0.0027, 0.1, 5.0))
        out = np.array(out); s1 = np.sqrt((R ** 2).mean(1))
        print("     PAIRS of machines (published corrector): the 99.7%% point of the overlay along the strip is %.2f nm at the median, %.2f-%.2f for the middle 80%% of pairs; %.0f%% of pairs exceed 1.18 nm and %.0f%% exceed 0.94"
              % (np.median(out), np.percentile(out, 10), np.percentile(out, 90), 100 * (out > 1.1769).mean(), 100 * (out > 0.9415).mean()))
        print("     ONE machine's own RMS along the strip: median %.3f, %.3f-%.3f for the middle 80%%; %.0f%% of machines built exactly to the model read above 0.20" % (np.median(s1), np.percentile(s1, 10), np.percentile(s1, 90), 100 * (s1 > 0.20).mean()))
        RES[key]["pairs"] = dict(median=round(float(np.median(out)), 2), p10=round(float(np.percentile(out, 10)), 2), p90=round(float(np.percentile(out, 90)), 2), above_target_pct=round(float(100 * (out > 1.1769).mean())), above_rule_pct=round(float(100 * (out > 0.9415).mean())))
        RES[key]["one_machine_rms"] = dict(median=round(float(np.median(s1)), 3), p10=round(float(np.percentile(s1, 10)), 3), p90=round(float(np.percentile(s1, 90)), 3), above_020_pct=round(float(100 * (s1 > 0.20).mean())))
    RES["script_sha256"] = hashlib.sha256(open(__file__, 'rb').read()).hexdigest(); json.dump(RES, open(HERE + '/cross17.results.json', 'w'), indent=1, sort_keys=True)
