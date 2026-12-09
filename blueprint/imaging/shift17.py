#!/usr/bin/env python3
"""Chapter 2 rework: how lens errors move the pattern, term by term, and what can be done about it.

1. Pattern shift of 17 nm lines per nm of each Zernike term (signed), poles matched to the pattern, unpolarised.
2. What rigid movements of the six mirrors do to the wavefront (from the ray tracer), and therefore
   (a) how much PATTERN-DEPENDENT shift mirror drift inside its tolerances adds (beyond the plain image shift
       already budgeted as 'mirror drift'), and
   (b) how much of a machine's as-built random wavefront an alignment using those movements could remove.
3. The machine-to-machine difference in pattern position that is left.
Validation first."""
import sys, math
import numpy as np
HERE = __file__.rsplit('/', 1)[0] if '/' in __file__ else '.'
sys.path.insert(0, HERE + '/../optics')
import rcwa, system as SY, margin17 as MG
NZ = 45; HP, NA, ANG = 17.0, 0.25, 4.0
def save(name, res):
    """Write the headline results beside the script, with the script's own hash, so blueprint/consistency.py can check the text against them without re-running the model."""
    import json, hashlib
    res = dict(res); res["script_sha256"] = hashlib.sha256(open(__file__, 'rb').read()).hexdigest()
    json.dump(res, open(HERE + '/' + name, 'w'), indent=1, sort_keys=True)
def slopes(S, eps=0.01):
    b = SY.image(S)[2]; a = np.zeros(NZ)
    for j in range(4, NZ + 1):
        c = np.zeros(NZ); c[j - 1] = eps; a[j - 1] = (SY.image(S, wf=SY.zsum(c, 1))[2] - b) / eps
    return a
def zfit(y0, pert=None, rings=8, spokes=20):
    """Zernike coefficients (nm, Noll 1..45) of the traced wavefront at object height y0, with mirrors moved by `pert`
    ({mirror: (tilt rad, sideways mm, axial mm)}), in the image code's pupil coordinates, and the image point."""
    import tolerance_ring1mm as T
    rt = T.rt; rt._cache.clear(); pert = pert or {}
    ch = rt.aim(y0, 0, 0, pert); p, d, opl0, _ = rt.trace(y0, ch[0], ch[1], pert); Q = p + (rt.Z_IMG - p[2]) / d[2] * d
    NAo = rt.P["NA_object"]; sg = 1.0 if ch[1] > 0 else -1.0; W = []; px = []; py = []
    for k in range(rings):
        r = T.RSTOP * math.sqrt((k + 0.5) / rings)
        for j in range(spokes):
            th = 2 * math.pi * (j + 0.5 * (k % 2)) / spokes; lm = rt.aim(y0, r * math.cos(th), r * math.sin(th), pert, guess=ch); q, dd, opl, _ = rt.trace(y0, lm[0], lm[1], pert)
            W.append((opl + (Q - q) @ dd - (opl0 + (Q - p) @ d)) * 1e6); px.append(sg * (lm[1] - ch[1]) / NAo); py.append((lm[0] - ch[0]) / NAo)
    px, py = np.array(px), np.array(py); G = np.stack([SY.zern(j, px, py) for j in range(1, 37)], 1); c = np.zeros(NZ); c[:36] = np.linalg.lstsq(G, np.array(W), rcond=None)[0]
    return c, Q
FMAX = 1.25      # finest ripple given to a mirror: 2.5 across one beam footprint. Finer ripple cannot be described by the 36 terms fitted here (it would alias into them); it belongs to mid-scale roughness and flare
MID = 4          # index of the middle of the nine arc points
def strip_geometry():
    """Where the light of nine points along the 26 mm arc lands on each mirror, and the matrices that turn a surface map into Zernike terms."""
    import tolerance_ring1mm as T
    rt = T.rt; rt._cache.clear(); ch = rt.aim(120.0, 0, 0); NAo = rt.P["NA_object"]; sg = 1.0 if ch[1] > 0 else -1.0; chh = rt.trace(120.0, ch[0], ch[1])[3]
    pm = []; hh = [[] for _ in range(6)]
    for k in range(12):
        r = T.RSTOP * math.sqrt((k + 0.5) / 12)
        for j in range(32):
            th = 2 * math.pi * (j + 0.5 * (k % 2)) / 32; lm = rt.aim(120.0, r * math.cos(th), r * math.sin(th), guess=ch); q = rt.trace(120.0, lm[0], lm[1])[3]
            pm.append(((lm[0] - ch[0]) / NAo, (lm[1] - ch[1]) / NAo))
            for i in range(6): hh[i].append((q[i][0], q[i][1]))
    pm = np.array(pm); hh = [np.array(h) for h in hh]; rad = [np.abs(h - np.array(chh[i][:2])).max() for i, h in enumerate(hh)]
    PHI = np.radians(np.linspace(-25.7, 25.7, 9)); xs = 30.0 * np.sin(PHI)
    def rotm(p): return np.array([[math.cos(p), -math.sin(p)], [math.sin(p), math.cos(p)]])
    geo = []
    for p in PHI:
        u = pm @ rotm(p).T; px, py = sg * u[:, 1], u[:, 0]; G = np.stack([SY.zern(j, px, py) for j in range(1, 37)], 1); geo.append((np.linalg.pinv(G), [h @ rotm(p).T for h in hh]))
    return dict(geo=geo, rad=rad, chh=chh, xs=xs, PHI=PHI)
def asbuilt(beta, n=200, G=None, seed=11, norm="footprint"):
    """n random machines: Zernike terms 1-36 (nm of wavefront) at nine points along the arc, each mirror carrying 0.04 nm of smooth surface error
    (spectrum falling as 1/f^beta). Returns (terms [n, 9, 36], each mirror's share of the variance, (M2 alone, M4 alone) for the first machine, mean wavefront).
    norm="footprint" (part 4 above): the 0.04 nm is what ONE beam footprint sees after tilt and focus are removed, on every mirror - the harsher reading.
    norm="aperture": the 0.04 nm is the mirror's figure over ALL the area the strip uses, after piston, tilt and power are removed over that area - how a
    figure specification is normally written. On a mirror whose footprints wander (the field mirrors) one footprint then sees less than 0.04 nm."""
    G = G or strip_geometry(); geo, rad = G["geo"], G["rad"]; scale = None
    if norm == "aperture":
        allh = [np.concatenate([hits[i] for _, hits in geo]) for i in range(6)]; cen = [h.mean(0) for h in allh]; rap = [np.hypot(*(h - c).T).max() for h, c in zip(allh, cen)]
        Ap = [np.stack([np.ones(len(h)), h[:, 0] - c[0], h[:, 1] - c[1], ((h - c) ** 2).sum(1)], 1) for h, c in zip(allh, cen)]; Pinv = [np.linalg.pinv(a_) for a_ in Ap]; npt = len(geo[0][1][0])
        rs = np.random.default_rng(seed); allcf = np.zeros((n, 9, 36)); acc = np.zeros(6); first = None
        for t in range(n):
            cf = np.zeros((9, 36)); pup = np.zeros((9, 36)); far = np.zeros((9, 36))
            for i in range(6):
                f = np.exp(rs.uniform(math.log(1 / (8 * rap[i])), math.log(FMAX / rad[i]), 300)); an = rs.uniform(0, 2 * math.pi, 300); amp = f ** ((2 - beta) / 2) * rs.normal(size=300); ph = rs.uniform(0, 2 * math.pi, 300)
                kx, ky = 2 * math.pi * f * np.cos(an), 2 * math.pi * f * np.sin(an)
                w = np.cos(np.outer(allh[i][:, 0], kx) + np.outer(allh[i][:, 1], ky) + ph) @ amp; w = w - Ap[i] @ (Pinv[i] @ w); w = w * (0.08 / math.sqrt((w ** 2).mean()))
                for m, (Gi, hits) in enumerate(geo):
                    c = Gi @ w[m * npt:(m + 1) * npt]; cf[m] += c
                    if m == MID: acc[i] += (c[4:] ** 2).sum()
                    if i == 1: pup[m] = c
                    if i == 3: far[m] = c
            allcf[t] = cf
            if t == 0: first = (pup, far)
        return allcf, acc / acc.sum(), first, float(np.mean(np.sqrt((allcf[:, MID, 4:] ** 2).sum(1))))
    for pas in (0, 1):
        rs = np.random.default_rng(seed); acc = np.zeros(6); m_ = 60 if pas == 0 else n; allcf = np.zeros((m_, 9, 36)); first = None
        for t in range(m_):
            cf = np.zeros((9, 36)); per = np.zeros((6, 36)); pup = np.zeros((9, 36)); far = np.zeros((9, 36))
            for i in range(6):
                f = np.exp(rs.uniform(math.log(1 / (8 * rad[i])), math.log(FMAX / rad[i]), 300)); an = rs.uniform(0, 2 * math.pi, 300); amp = f ** ((2 - beta) / 2) * rs.normal(size=300); ph = rs.uniform(0, 2 * math.pi, 300)
                kx, ky = 2 * math.pi * f * np.cos(an), 2 * math.pi * f * np.sin(an)
                for m, (Gi, hits) in enumerate(geo):
                    w = (np.cos(np.outer(hits[i][:, 0], kx) + np.outer(hits[i][:, 1], ky) + ph) @ amp) * (1.0 if scale is None else scale[i]); c = Gi @ w; cf[m] += c
                    if m == MID: per[i] = c
                    if i == 1: pup[m] = c
                    if i == 3: far[m] = c
            acc += (per[:, 4:] ** 2).sum(1); allcf[t] = cf
            if t == 0: first = (pup, far)
        if pas == 0: scale = 0.08 / np.sqrt(acc / m_)
    return allcf, acc / acc.sum(), first, float(np.mean(np.sqrt((allcf[:, MID, 4:] ** 2).sum(1))))
if __name__ == "__main__":
    ok = SY.validate()[0]; print("VALIDATION of shift17.py")
    sx, sy, fill = MG.poles(81); S = SY.setup(HP, NA, ANG, (sx, sy)); a = slopes(S)
    import json; json.dump({"what": "pattern shift of 17 nm lines, nm per nm RMS of each Zernike term (Noll 1..45), matched poles, unpolarised; written by shift17.py", "slopes": [round(float(v), 5) for v in a]}, open(HERE + '/shift17_slopes.json', 'w'))
    # 1. linearity and sign: a mixed wavefront must move the pattern by the sum of the per-term slopes
    rng = np.random.default_rng(4); c = np.zeros(NZ); c[4:37] = rng.normal(size=33) * 0.01; direct = SY.image(S, wf=SY.zsum(c, 1))[2] - SY.image(S)[2]; lin = float(a @ c)
    t1 = abs(direct - lin) < 0.02 * abs(direct); print("1. a mixed wavefront of 0.06 nm moves the pattern %.4f nm; the sum of per-term slopes gives %.4f nm -> %s" % (direct, lin, "PASS" if t1 else "FAIL")); ok &= t1
    # 2. single source point: slope of one term = -(Z(x+d) - Z(x)) x pitch / wavelength
    S0 = SY.setup(HP, NA, ANG, (np.array([-0.8]), np.array([0.1])), pols=("TE",)); a0 = slopes(S0); d = S0["d"]
    ex = [-(SY.zern(j, np.array([-0.8 + d]), np.array([0.1]))[0] - SY.zern(j, np.array([-0.8]), np.array([0.1]))[0]) * 34 / rcwa.LAM for j in (8, 10, 16)]
    t2 = all(abs(a0[j - 1] - e) < 1e-3 * max(1, abs(e)) for j, e in zip((8, 10, 16), ex)); print("2. single source point, terms 8, 10, 16: slopes %s; closed form %s -> %s" % (" ".join("%.3f" % a0[j - 1] for j in (8, 10, 16)), " ".join("%.3f" % e for e in ex), "PASS" if t2 else "FAIL")); ok &= t2
    # 3. tracer: a rigid shift of all six mirrors together changes no aberration term
    c0, Q0 = zfit(120.0); c1, Q1 = zfit(120.0, {i: (0.0, 1e-3, 0.0) for i in range(6)}); t3 = np.abs((c1 - c0)[3:36]).max() < 2e-3
    print("3. all six mirrors shifted together by 1 um: largest change of any term from focus upward %.5f nm -> %s" % (np.abs((c1 - c0)[3:36]).max(), "PASS" if t3 else "FAIL")); ok &= t3
    print("ALL PASS" if ok else "VALIDATION FAILED - do not use")
    if not ok: sys.exit(1)
    names = {5: "astigmatism", 6: "astigmatism", 7: "coma", 8: "coma", 9: "trefoil", 10: "trefoil", 11: "spherical"}
    print("\n1. PATTERN SHIFT per nm of each term (17 nm lines, matched poles, unpolarised); terms odd along the pattern's repeat direction move it")
    big = sorted(range(4, 37), key=lambda i: -abs(a[i])); print("   largest: " + "; ".join("Z%d %s%.2f" % (i + 1, (names.get(i + 1, "") + " ").lstrip(), abs(a[i])) for i in big[:8]))
    RES = {"slope": {"Z%d" % (i + 1): round(abs(float(a[i])), 3) for i in big[:8]}, "coma": round(abs(float(a[7])), 3)}
    rss33 = math.sqrt((a[4:37] ** 2).mean()); RES["equal_weights"] = round(rss33, 3); RES["four_largest_share"] = round(float(sum(a[i] ** 2 for i in big[:4]) / (a[4:37] ** 2).sum()), 3); print("   equal weights over terms 5-37: %.2f nm per nm; the four largest terms carry %.0f%% of that variance; focus term (Z4): %.2f" % (rss33, 100 * sum(a[i] ** 2 for i in big[:4]) / (a[4:37] ** 2).sum(), a[3]))
    # influence of mirror movements
    FIELDS = (118.0, 120.0, 122.0); units = [(1e-6, 0, 0), (0, 1e-3, 0), (0, 0, 1e-3)]; base = {y: zfit(y) for y in FIELDS}
    A = {y: np.zeros((NZ, 18)) for y in FIELDS}; Qs = {y: np.zeros(18) for y in FIELDS}
    for i in range(6):
        for k, u in enumerate(units):
            for y in FIELDS:
                c, Q = zfit(y, {i: u}); A[y][:, 3 * i + k] = c - base[y][0]; Qs[y][3 * i + k] = (Q[1] - base[y][1][1]) * 1e6
    print("\n2a. MIRROR DRIFT inside its tolerances (D8: each of 24 motions may move the image 0.058 nm): the extra, pattern-dependent shift of 17 nm lines")
    tot = 0.0; worst = (0, "")
    for i in range(6):
        for k, nm in enumerate(("tilt", "sideways", "axial")):
            col = 3 * i + k; tol = 0.9 / math.sqrt(10) / math.sqrt(24) / abs(Qs[120.0][col]); extra = abs(float(a[3:36] @ A[120.0][3:36, col])) * tol; tot += extra ** 2
            if extra > worst[0]: worst = (extra, "M%d %s" % (i + 1, nm))
    RES["drift_extra_nm"] = round(math.sqrt(tot), 5)
    print("   all eighteen in quadrature: %.4f nm (largest: %s, %.4f nm). Negligible beside the 0.28 nm the plain image shift is allowed: rigid drift does not need a second row." % (math.sqrt(tot), worst[1], worst[0]))
    print("\n2b. WHAT ALIGNMENT CAN REMOVE. Eighteen mirror movements (tilt, sideways, axial of six mirrors), chosen by least squares to minimise the wavefront at three field heights;")
    print("    the as-built error is random, the same at every field height, terms 5-37; 300 machines")
    Aall = np.concatenate([A[y][3:36, :] for y in FIELDS]); sc = np.linalg.norm(Aall, axis=0); U, sv, Vt = np.linalg.svd(Aall / sc, full_matrices=False)
    RES["shapes_reached"] = int((sv > 0.01 * sv[0]).sum())
    print("    the movements span %d independent wavefront shapes (singular values above 1%% of the largest)" % int((sv > 0.01 * sv[0]).sum()))
    for label, wts in (("equal weights", np.ones(33)), ("weighted to low orders (variance falling as 1/n^2 with radial order n)", np.array([1.0 / SY.noll(j)[0] ** 2 for j in range(5, 38)]))):
        res = {"before": [], "after": [], "rms_b": [], "rms_a": [], "move": []}
        for t in range(300):
            v = rng.normal(size=33) * np.sqrt(wts); v = v / np.sqrt((v ** 2).sum()) * 0.20; w = np.zeros(NZ); w[4:37] = v
            rhs = -np.concatenate([w[3:36]] * 3); keep = sv > 0.01 * sv[0]; x = (Vt[keep].T @ ((U[:, keep].T @ rhs) / sv[keep])) / sc
            wa = w[3:36] + A[120.0][3:36, :] @ x; res["before"].append(float(a[3:36] @ w[3:36])); res["after"].append(float(a[3:36] @ wa)); res["rms_b"].append(np.sqrt((w[3:36] ** 2).sum())); res["rms_a"].append(np.sqrt((wa ** 2).sum())); res["move"].append(np.abs(x).max())
        print("    %s: wavefront %.3f -> %.3f nm RMS; pattern shift (1 sigma) %.3f -> %.3f nm; largest movement %.1f (urad or um)" % (label, np.mean(res["rms_b"]), np.mean(res["rms_a"]), np.std(res["before"]), np.std(res["after"]), np.percentile(res["move"], 95)))
        if label.startswith("equal"): keep_eq = (np.std(res["before"]), np.std(res["after"])); RES["align_before"], RES["align_after"] = round(float(keep_eq[0]), 3), round(float(keep_eq[1]), 3)
    print("\n3. MACHINE TO MACHINE. Two machines' as-built errors are independent, so their pattern positions for 17 nm lines differ by sqrt(2) x the figure above:")
    for nm, v in (("with no correction", keep_eq[0]), ("after alignment by mirror movements", keep_eq[1])): print("   %s: %.2f nm (1 sigma), %.2f nm (3 sigma)" % (nm, math.sqrt(2) * v, 3 * math.sqrt(2) * v))
    lim = 0.28 / (3 * math.sqrt(2)); print("   to keep that inside one overlay row of 0.28 nm (3 sigma) the per-machine pattern shift must be %.3f nm (1 sigma): at %.2f nm per nm that is %.3f nm of as-built wavefront in all, or %.4f nm in the trefoil term alone" % (lim, rss33, lim / rss33, lim / abs(a[9])))
    print("   the sensor's error of 0.02 nm, equal weights: %.3f nm (1 sigma) of pattern position" % (0.02 * rss33))

    # 4. how much of the as-built shift is common along the 26 mm strip (one offset per layer removes that part)
    print("\n4. ALONG THE STRIP. Each mirror given a random smooth surface error (0.04 nm RMS over one beam footprint after removing tilt and focus, ALL of it in shapes coarser than 2.5 ripples across the footprint); the beam for each point of the")
    print("   26 mm arc lands on a different part of each mirror (the design is symmetric about its axis, so the footprints turn with the field point); 200 machines, nine points on the arc")
    G4 = strip_geometry()
    print("   beam footprint radius / distance of its centre from the axis, mm: " + "; ".join("M%d %.0f / %.0f" % (i + 1, G4["rad"][i], abs(G4["chh"][i][1])) for i in range(6)))
    xs = G4["xs"]
    for beta in (2.0, 3.0):
        cf, share, (pup, far), rms_wf = asbuilt(beta, G=G4)
        if beta == 2.0:
            s2, s4 = pup[:, 3:36] @ a[3:36], far[:, 3:36] @ a[3:36]; okp = np.ptp(s2) < 0.05 * np.abs(s2).max() + 0.002 and np.ptp(s4) > 0.5 * np.abs(s4).max()
            print("   check on one machine: the mirror at the pupil (M2) alone moves the lines by the same amount at all nine points (spread %.1f%% of its size); the mirror farthest from it (M4) does not (spread %.0f%%) -> %s" % (100 * np.ptp(s2) / np.abs(s2).max(), 100 * np.ptp(s4) / np.abs(s4).max(), "PASS" if okp else "FAIL"))
            if not okp: sys.exit(1)
        out = {"c": [], "mean": [], "res0": [], "res1": [], "res3": []}
        for t in range(cf.shape[0]):
            sh = cf[t][:, 3:36] @ a[3:36]; out["c"].append(sh[MID]); out["mean"].append(sh.mean()); out["res3"].extend(sh - np.polyval(np.polyfit(xs, sh, 3), xs)); out["res0"].extend(sh - sh.mean()); out["res1"].extend(sh - np.polyval(np.polyfit(xs, sh, 1), xs))
        e = {k: float(np.std(v)) for k, v in out.items()}; RES["asbuilt_f%d" % beta] = {k: round(v, 3) for k, v in e.items()}; RES["asbuilt_f%d" % beta]["mirror_needed"] = round(0.04 * 0.28 / (3 * math.sqrt(2) * e["res1"]), 4)
        print("   spectrum falling as 1/f^%d: wavefront %.3f nm; pattern shift at one point %.3f nm (1 sigma); the average along the strip %.3f; left after one offset %.3f; after an offset and a rotation %.3f; after a cubic along the strip %.3f"
              % (beta, rms_wf, e["c"], e["mean"], e["res0"], e["res1"], e["res3"]))
        print("      share of the wavefront variance by mirror: " + " ".join("M%d %.0f%%" % (i + 1, 100 * share[i]) for i in range(6)))
        print("      between two machines, 3 sigma: %.2f nm uncorrected; %.2f nm after each layer's offset; %.2f nm after offset and rotation; %.2f nm if a cubic correction along the strip existed" % (3 * math.sqrt(2) * e["c"], 3 * math.sqrt(2) * e["res0"], 3 * math.sqrt(2) * e["res1"], 3 * math.sqrt(2) * e["res3"]))
        print("      to bring the offset-and-rotation figure inside one overlay row of 0.28 nm the finished mirrors would need %.4f nm instead of 0.04" % (0.04 * 0.28 / (3 * math.sqrt(2) * e["res1"])))
    save("shift17.results.json", RES)
