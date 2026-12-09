#!/usr/bin/env python3
"""Chapter 2 rework (run 4): can small movements of the six mirrors put the finest lines back in place?

Run 3 showed that moving mirrors cannot change the SHAPES of lens error that misplace 17 nm lines. But a mirror moved
by billionths of a radian also moves the whole image, by a different amount at each point of the 26 mm strip. This
script asks whether that can cancel the fixed, as-built placement error of one pattern along the strip.
  1. For each of 30 movements (five per mirror: two tilts, two sideways, one along the axis; turning a mirror about the
     axis does nothing) the ray tracer gives, at nine points along the arc: how far the image point moves along the
     scan, and how the wavefront changes (36 terms).
  2. From those, how far a given PATTERN moves: 17 nm lines, 34 nm lines (same poles), and a coarse mark (image point
     plus tilt only).
  3. For the random machines of shift17.py, the movements that best cancel the 17 nm lines' error, limited by how much
     wavefront error the movements themselves add; and what the same movements leave on the other two patterns.
Scope: mirrors move rigidly; linear response; the per-term slopes of mid-strip are used at all nine points; the
as-built errors are the assumed random machines of shift17.py part 4; a movement is 'free' only if it can be set and
held, which is the mirror-stability requirement already in the budget. Validation first."""
import sys, math, json, os, hashlib
import numpy as np
HERE = __file__.rsplit('/', 1)[0] if '/' in __file__ else '.'
sys.path.insert(0, HERE); sys.path.insert(0, HERE + '/../optics')
UNIT = 0.2                                              # micro-radians or micrometres used to probe each movement
PHI = np.radians(np.linspace(-25.7, 25.7, 9)); XS = 30.0 * np.sin(PHI)
NAMES = ["tilt about x", "sideways y", "along the axis", "tilt about y", "sideways x"]
def pert_of(mirror, kind, size=UNIT):
    v = [0.0] * 5; v[kind] = size * (1e-6 if kind in (0, 3) else 1e-3); return {mirror: tuple(v)}
_T = None
def tracer():
    global _T
    if _T is None:
        import tolerance_ring1mm as T
        _T = T
    return _T
def zf(x0, y0, pert, rings=6, spokes=16):
    """Image point (mm) and Zernike terms 1-36 (nm) of the traced wavefront for the object point (x0, y0), pupil axes fixed in the machine (x: along the scan)."""
    import system as SY
    T = tracer(); rt = T.rt; rt._cache.clear(); ch0 = rt.aim(120.0, 0, 0); sg = 1.0 if ch0[1] > 0 else -1.0; NAo = rt.P["NA_object"]
    ch = rt.aim(y0, 0, 0, pert, x0, guess=ch0); p, d, opl0, _ = rt.trace(y0, ch[0], ch[1], pert, x0); Q = p + (rt.Z_IMG - p[2]) / d[2] * d; W = []; px = []; py = []
    for k in range(rings):
        r = T.RSTOP * math.sqrt((k + 0.5) / rings)
        for j in range(spokes):
            th = 2 * math.pi * (j + 0.5 * (k % 2)) / spokes; lm = rt.aim(y0, r * math.cos(th), r * math.sin(th), pert, x0, guess=ch); q, dd, opl, _ = rt.trace(y0, lm[0], lm[1], pert, x0)
            W.append((opl + (Q - q) @ dd - (opl0 + (Q - p) @ d)) * 1e6); px.append(sg * (lm[1] - ch[1]) / NAo); py.append((lm[0] - ch[0]) / NAo)
    px, py = np.array(px), np.array(py); G = np.stack([SY.zern(j, px, py) for j in range(1, 37)], 1)
    return Q, np.linalg.lstsq(G, np.array(W), rcond=None)[0]
def job(args):
    k, mirror, kind = args; x0, y0 = 120.0 * math.sin(PHI[k]), 120.0 * math.cos(PHI[k])
    Q, c = zf(x0, y0, {} if mirror < 0 else pert_of(mirror, kind)); return (k, mirror, kind, Q[0], Q[1], c)
def influence():
    """[9 points, 30 movements]: image-point shift along the scan and across it (nm per micro-unit), and the change of the 36 terms (nm per micro-unit)."""
    cache = '/tmp/distort17_%s.npz' % hashlib.sha256(open(__file__, 'rb').read() + open(HERE + '/../optics/raytrace.py', 'rb').read()).hexdigest()[:16]
    if os.path.exists(cache):
        z = np.load(cache); return z["dy"], z["dx"], z["dz"], z["base"]
    from multiprocessing import Pool
    tasks = [(k, -1, 0) for k in range(9)] + [(k, i, kind) for k in range(9) for i in range(6) for kind in range(5)]
    with Pool(min(8, os.cpu_count() or 1)) as pool: out = pool.map(job, tasks, chunksize=3)
    base = {k: (qx, qy, c) for k, m, kind, qx, qy, c in out if m < 0}; dy = np.zeros((9, 30)); dx = np.zeros((9, 30)); dz = np.zeros((9, 30, 36))
    for k, m, kind, qx, qy, c in out:
        if m < 0: continue
        col = 5 * m + kind; dy[k, col] = (qy - base[k][1]) * 1e6 / UNIT; dx[k, col] = (qx - base[k][0]) * 1e6 / UNIT; dz[k, col] = (c - base[k][2]) / UNIT
    b = np.stack([base[k][2] for k in range(9)]); np.savez(cache, dy=dy, dx=dx, dz=dz, base=b); return dy, dx, dz, b
def slopes_all(hp):
    """Movement of a line pattern of half-pitch hp per nm of each Zernike term 2..36 (poles matched to 17 nm lines, both polarisations)."""
    import system as SY, margin17 as MG
    sx, sy, fill = MG.poles(81); S = SY.setup(hp, 0.25, 4.0, (sx, sy)); b = SY.image(S)[2]; a = np.zeros(36)
    for j in range(2, 37):
        c = np.zeros(45); c[j - 1] = 0.01; a[j - 1] = (SY.image(S, wf=SY.zsum(c, 1))[2] - b) / 0.01
    return a
if __name__ == "__main__":
    import system as SY, shift17 as SH
    ok = SY.validate()[0]; print("VALIDATION of distort17.py"); T = tracer(); rt = T.rt
    # 1. the out-of-plane freedoms added to the tracer: the design is symmetric about its axis, so a field point on the x axis with a mirror moved along x
    #    must behave as a field point on the y axis with the mirror moved along y
    def qpt(x0, y0, pert):
        rt._cache.clear(); ch = rt.aim(y0, 0, 0, pert, x0); p, d, _, _ = rt.trace(y0, ch[0], ch[1], pert, x0); return p + (rt.Z_IMG - p[2]) / d[2] * d
    t1 = True; worst = 0.0
    for i in range(6):
        a_ = (qpt(0.0, 120.0, {i: (0, 1e-3, 0)}) - qpt(0.0, 120.0, {}))[1]; b_ = (qpt(120.0, 0.0, {i: (0, 0, 0, 0, 1e-3)}) - qpt(120.0, 0.0, {}))[0]
        c_ = (qpt(0.0, 120.0, {i: (1e-6, 0, 0)}) - qpt(0.0, 120.0, {}))[1]; d_ = (qpt(120.0, 0.0, {i: (0, 0, 0, 1e-6, 0)}) - qpt(120.0, 0.0, {}))[0]
        worst = max(worst, abs(a_ - b_) / abs(a_), abs(abs(c_) - abs(d_)) / abs(c_)); t1 &= worst < 1e-4
    print("1. new freedoms: a mirror moved along x (or tilted about y) acts on a field point on the x axis as the old movements act on one on the y axis, all six mirrors, to %.1e -> %s" % (worst, "PASS" if t1 else "FAIL")); ok &= t1
    dy, dx, dz, base = influence()
    allx = sum(dx[:, 5 * i + 4] for i in range(6)); ally = sum(dy[:, 5 * i + 1] for i in range(6)); t2 = np.abs(allx - 750).max() < 1 and np.abs(ally - 750).max() < 1
    print("2. all six mirrors moved together by 1 um: the image moves %.1f-%.1f nm across the scan and %.1f-%.1f nm along it at the nine points (a rigid system of magnification 1/4 gives 750) -> %s" % (allx.min(), allx.max(), ally.min(), ally.max(), "PASS" if t2 else "FAIL")); ok &= t2
    even = max(np.abs(dy[k, 5 * i + kind] - dy[8 - k, 5 * i + kind]).max() / (np.abs(dy[:, 5 * i + kind]).max() + 1e-9) for k in range(4) for i in range(6) for kind in (0, 1, 2))
    odd = max(np.abs(dy[k, 5 * i + kind] + dy[8 - k, 5 * i + kind]).max() / (np.abs(dy[:, 5 * i + kind]).max() + 1e-9) for k in range(4) for i in range(6) for kind in (3, 4))
    t3 = even < 1e-3 and odd < 1e-3; print("3. mirror symmetry: in-plane movements shift the scan position equally at mirrored points (to %.1e), out-of-plane ones oppositely (to %.1e) -> %s" % (even, odd, "PASS" if t3 else "FAIL")); ok &= t3
    h1 = job((6, 5, 0)); rt._cache.clear(); Qh, ch_ = zf(120.0 * math.sin(PHI[6]), 120.0 * math.cos(PHI[6]), pert_of(5, 0, UNIT / 2)); lin = ((Qh[1] - (h1[4] - dy[6, 25] * UNIT * 1e-6)) * 1e6) / (dy[6, 25] * UNIT / 2)
    t4 = abs(lin - 1) < 1e-3; print("4. linear: half the probing tilt on the last mirror gives %.5f of half the shift -> %s" % (lin, "PASS" if t4 else "FAIL")); ok &= t4
    a17, a34 = slopes_all(17.0), slopes_all(34.0); known = np.array(json.load(open(HERE + '/shift17_slopes.json'))["slopes"])[:36]
    t5 = abs(abs(a17[1]) - 8.0) < 0.05 and abs(abs(a34[1]) - 8.0) < 0.05 and np.abs(a17[4:] - known[4:]).max() < 2e-3
    print("5. a pure tilt of the wavefront moves every pattern by 2/NA = 8 nm per nm (17 nm lines %.3f, 34 nm lines %.3f), and the 17 nm slopes match shift17.py -> %s" % (a17[1], a34[1], "PASS" if t5 else "FAIL")); ok &= t5
    print("ALL PASS" if ok else "VALIDATION FAILED - do not use")
    if not ok: sys.exit(1)
    amark = np.zeros(36); amark[1] = a17[1]
    # how far each pattern moves per unit of each movement, at each point: image point + its own response to the wavefront change
    D = {n: dy + dz @ a for n, a in (("17", a17), ("34", a34), ("mark", amark))}
    print("\n1. WHAT THE MOVEMENTS DO to the scan position of 17 nm lines along the strip (nm per micro-radian or micrometre)")
    for i in range(6): print("   M%d: " % (i + 1) + "; ".join("%s %.0f at mid-strip, %.0f at the end" % (NAMES[kind], D["17"][4, 5 * i + kind], D["17"][8, 5 * i + kind]) for kind in range(5)))
    RES = {}
    # the cost of a movement: the wavefront error it adds (terms 5-36 at every point, and the part of focus that differs along the strip)
    Wc = np.concatenate([np.concatenate([dz[k][:, 4:], (dz[k][:, 3:4] - dz[:, :, 3].mean(0)[:, None])], 1).T for k in range(9)])        # [9*33, 30]
    wf_of = lambda m: math.sqrt(((Wc @ m) ** 2).sum() / 9)
    G4 = SH.strip_geometry()
    for norm, beta in (("aperture", 2.0), ("aperture", 3.0), ("footprint", 2.0), ("footprint", 3.0)):
        cf, share, _, wfm = SH.asbuilt(beta, G=G4, norm=norm)        # [200, 9, 36]
        E = {n: cf @ a for n, a in (("17", a17), ("34", a34), ("mark", amark))}; Enotilt = cf[:, :, 3:] @ a17[3:]
        std = lambda v: float(np.sqrt((v ** 2).mean()))
        lin_res = lambda e: np.array([row - np.polyval(np.polyfit(XS, row, 1), XS) for row in e])
        print("\n2. RANDOM MACHINES, spectrum falling as 1/f^%d; 0.04 nm per finished mirror %s; one footprint then carries %.3f nm of wavefront from all six mirrors (shares %s). Position error along the strip, nm, 1 sigma:"
              % (beta, "over all the area the strip uses" if norm == "aperture" else "within every single beam footprint", wfm, " ".join("%.0f%%" % (100 * x) for x in share)))
        print("   17 nm lines: %.3f as built (%.3f without the part that moves every pattern alike); after an offset and a rotation %.3f; 34 nm lines %.3f -> %.3f; a coarse mark %.3f -> %.3f"
              % (std(E["17"]), std(Enotilt), std(lin_res(E["17"])), std(E["34"]), std(lin_res(E["34"])), std(E["mark"]), std(lin_res(E["mark"]))))
        print("   difference between 17 nm lines and a coarse mark at the same point: %.3f; between 17 and 34 nm lines: %.3f" % (std(E["17"] - E["mark"]), std(E["17"] - E["34"])))
        bow = std(np.array([row - np.polyval(np.polyfit(XS, row, 2), XS) for row in E["17"]]))
        print("   independent of the tracer: an offset, a rotation and a bow fitted directly to the 17 nm lines' error leave %.3f" % bow)
        rows = []
        for mu in (1e3, 100, 30, 10, 3, 1, 0.3, 0.1, 0.03, 0.01):
            A = np.vstack([D["17"], mu * Wc]); res = {"17": [], "34": [], "mark": [], "wf": [], "tilt": [], "side": []}
            P_ = np.linalg.pinv(A)
            for t in range(cf.shape[0]):
                m = -P_ @ np.concatenate([E["17"][t], np.zeros(Wc.shape[0])])
                for n in ("17", "34", "mark"): res[n].append(E[n][t] + D[n] @ m)
                res["wf"].append(wf_of(m)); res["tilt"].append(np.abs(m.reshape(6, 5)[:, [0, 3]]).max()); res["side"].append(np.abs(m.reshape(6, 5)[:, [1, 2, 4]]).max())
            rows.append((mu, std(np.array(res["17"])), std(np.array(res["34"])), std(np.array(res["mark"])), float(np.mean(res["wf"])), float(np.percentile(res["tilt"], 95)), float(np.percentile(res["side"], 95))))
        print("   movements chosen to cancel the 17 nm lines' error, with a growing allowance for the wavefront error the movements add:")
        print("   BETWEEN TWO MACHINES at 3 sigma: %.2f nm with an offset and a rotation; %.2f nm with the mirror movements of the first line below" % (3 * math.sqrt(2) * std(lin_res(E["17"])), 3 * math.sqrt(2) * rows[0][1]))
        for mu, r17, r34, rm, wf, tl, sd in rows[:4]: print("     wavefront added %.4f nm: 17 nm lines left at %.3f, 34 nm lines %.3f, coarse mark %.3f; largest tilt %.3f urad, largest shift %.3f um" % (wf, r17, r34, rm, tl, sd))
        RES["%s_f%d" % (norm, beta)] = dict(wavefront=round(wfm, 3), bow_fit=round(bow, 3), two_machines_linear=round(3 * math.sqrt(2) * std(lin_res(E["17"])), 2), two_machines_moved=round(3 * math.sqrt(2) * rows[0][1], 2), asbuilt17=round(std(E["17"]), 3), asbuilt17_no_tilt=round(std(Enotilt), 3), linear17=round(std(lin_res(E["17"])), 3), asbuilt34=round(std(E["34"]), 3), asbuilt_mark=round(std(E["mark"]), 3), lines_vs_mark=round(std(E["17"] - E["mark"]), 3), lines_17_vs_34=round(std(E["17"] - E["34"]), 3),
                                 sweep=[dict(wf=round(wf, 4), left17=round(r17, 3), left34=round(r34, 3), left_mark=round(rm, 3), tilt_urad=round(tl, 4), shift_um=round(sd, 4)) for mu, r17, r34, rm, wf, tl, sd in rows])
    sv = np.linalg.svd(D["17"], compute_uv=False); RES["singular_values"] = [round(float(v), 4) for v in sv]
    print("\n3. HOW MANY SHAPES along the strip the movements can make for 17 nm lines: singular values " + " ".join("%.3g" % v for v in sv))
    res = dict(RES); res["script_sha256"] = hashlib.sha256(open(__file__, 'rb').read()).hexdigest(); json.dump(res, open(HERE + '/distort17.results.json', 'w'), indent=1, sort_keys=True)
