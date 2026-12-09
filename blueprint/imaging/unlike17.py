"""Chapter 2, chain 5 run 2 (ledger E29, E30). Two questions the sixth referee pass left for the ONE-machine overlay claim.
1. On one machine the mirrors' fixed placement error cancels between two layers only if both layers carry the same kind of pattern.
   What is left when they differ: 17 nm lines over a coarse feature, and 17 nm lines over 34 nm lines, along the scan, after each
   layer has had its own offset and rotation (and, as a best case, its own bow) - the corrections a machine can set per layer.
2. The corrector that works on both directions at once (E28) was found in a LINEAR model and needs movements of about 5 micro-units.
   Here its actual movements for a few random machines are put through the real ray tracer and compared with the linear prediction.
Run: python3 unlike17.py (a few minutes; uses distort17.py's cached matrices). Writes unlike17.results.json.
Scope: the random-machine model of shift17.py (36 fitted terms; the sixth pass found it about a tenth low for the like quantity);
34 nm lines and the coarse feature through the pattern-shift slopes of the image model; one orientation of lines."""
import sys, os, math, json, hashlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, HERE + '/../optics'); sys.path.insert(0, HERE + '/../budget')
import distort17 as DT, shift17 as SH

if __name__ == "__main__":
    dy, dx, dz, base = DT.influence(); a17, a34 = DT.slopes_all(17.0), DT.slopes_all(34.0); XS, PHI = DT.XS, DT.PHI; a = a17[1]; amark = np.zeros(36); amark[1] = a
    D = dy + dz @ a17; X = dx - a * dz[:, :, 2]; C = np.eye(9) - 1 / 9.0
    Wc = np.concatenate([np.concatenate([dz[k][:, 4:], (dz[k][:, 3:4] - dz[:, :, 3].mean(0)[:, None])], 1).T for k in range(9)])
    sd = lambda v: float(np.sqrt(np.mean(np.array(v) ** 2))); res_ = lambda e, o: np.array([r - np.polyval(np.polyfit(XS, r, o), XS) for r in e]); RES = {}
    G4 = SH.strip_geometry()
    print("1. UNLIKE LAYERS ON ONE MACHINE, along the scan: what the two patterns' fixed errors leave between them (nm, 1 sigma and 3 sigma along the strip)")
    for beta in (2.0, 3.0):
        cf, _, _, _ = SH.asbuilt(beta, G=G4, norm="aperture"); E17, E34, EM = cf @ a17, cf @ a34, cf @ amark; key = "f%d" % beta; RES[key] = {}
        for name, d in (("17 nm lines over a coarse feature", E17 - EM), ("17 nm lines over 34 nm lines", E17 - E34), ("34 nm lines over a coarse feature", E34 - EM)):
            raw, lin, bow = sd(d), sd(res_(d, 1)), sd(res_(d, 2)); mx = np.percentile(np.abs(res_(d, 1)).max(1), 90)
            print("   spectrum 1/f^%d, %-34s: as built %.3f; after an offset and a rotation per layer %.3f (3 sigma %.2f; the largest point on the strip exceeds %.2f on one machine in ten); with a bow as well %.3f (3 sigma %.2f)"
                  % (beta, name, raw, lin, 3 * lin, mx, bow, 3 * bow))
            RES[key][name] = dict(raw=round(raw, 3), lin=round(lin, 3), lin3=round(3 * lin, 2), bow=round(bow, 3), bow3=round(3 * bow, 2), worst_p90=round(float(mx), 2))
    print("   like over like (17 over 17, coarse over coarse): the fixed error is the same in both layers and cancels on one machine, in both directions.")

    print("\n2. THE BOTH-AXES CORRECTOR THROUGH THE REAL RAY TRACER")
    cf, _, _, _ = SH.asbuilt(2.0, G=G4, norm="aperture", n=12); Ey = cf @ a17; Ex = -a * cf[:, :, 2]; P = np.linalg.pinv(np.vstack([D, 1e3 * Wc, C @ X])); worst = dict(y=0.0, x=0.0, wf=0.0, mv=0.0); rows = []
    base_pts = []
    for k in range(9):
        Q0, c0 = DT.zf(120.0 * math.sin(PHI[k]), 120.0 * math.cos(PHI[k]), {}); base_pts.append((Q0, c0))
    for t in range(6):
        mm = -P @ np.concatenate([Ey[t], np.zeros(Wc.shape[0]), C @ Ex[t]]); pert = {i: tuple(mm[5 * i + kk] * (1e-6 if kk in (0, 3) else 1e-3) for kk in range(5)) for i in range(6)}
        ly, lx = D @ mm, X @ mm; ty = np.zeros(9); tx = np.zeros(9); wadd = 0.0
        for k in range(9):
            Q, c = DT.zf(120.0 * math.sin(PHI[k]), 120.0 * math.cos(PHI[k]), pert); dc = c - base_pts[k][1]
            ty[k] = (Q[1] - base_pts[k][0][1]) * 1e6 + dc @ a17; tx[k] = (Q[0] - base_pts[k][0][0]) * 1e6 - a * dc[2]; wadd += (dc[4:] ** 2).sum()
        ey = np.abs((ty - ty.mean()) - (ly - ly.mean())).max(); ex = np.abs((tx - tx.mean()) - (lx - lx.mean())).max(); wadd = math.sqrt(wadd / 9); mv = np.abs(mm).max()
        # what matters is the shape the corrector makes along the strip (an offset is taken out by the tables); compare shape with shape
        span = np.ptp(ly - ly.mean()), np.ptp(lx - lx.mean())
        print("   machine %d: movements up to %.1f um or urad; linear model and real trace differ along the strip by at most %.4f nm along the scan and %.4f nm across it (the corrections themselves span %.2f and %.2f nm); wavefront added by the real movements %.4f nm"
              % (t + 1, mv, ey, ex, span[0], span[1], wadd))
        for kk, vv in (("y", ey), ("x", ex), ("wf", wadd), ("mv", mv)): worst[kk] = max(worst[kk], float(vv))
    RES["linearity"] = dict(machines=6, worst_scan_nm=round(worst["y"], 4), worst_cross_nm=round(worst["x"], 4), worst_wavefront_nm=round(worst["wf"], 4), largest_move=round(worst["mv"], 1))
    okl = worst["y"] < 0.02 and worst["x"] < 0.02 and worst["wf"] < 0.01
    print("   VERDICT: %s (bar: 0.02 nm of placement and 0.01 nm of wavefront, a tenth of the errors being corrected)" % ("the linear model holds at these movements" if okl else "the linear model does NOT hold at these movements - the both-axes corrector cannot be relied on as computed")); RES["linearity"]["holds"] = bool(okl)
    RES["script_sha256"] = hashlib.sha256(open(__file__, 'rb').read()).hexdigest(); json.dump(RES, open(HERE + '/unlike17.results.json', 'w'), indent=1, sort_keys=True)
