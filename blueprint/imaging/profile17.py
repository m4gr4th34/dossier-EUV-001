#!/usr/bin/env python3
"""Chapter 2, chain 7 run 2 (ledger E39): THE FIXED DIFFERENCE BETWEEN THE TWO POLE SETTINGS, LOOKED AT PROPERLY.

Run 1 (contact17.py) found that 17 nm lines under two poles and contacts under four poles are placed 1.16-1.36 nm apart by the fixed
errors of the mirrors, and conjectured that this could be measured once and written into the mask. Here:
 1. the profile along the arc at 33 points instead of nine: how rough it is (what curves of order 1 to 8 leave; what a correction known
    at 5, 9 or 17 points leaves);
 2. whether a correction measured on one contact pattern serves another (pitch 50 and 60 nm; narrower poles);
 3. two machines: is one machine any better than two when the layers use different settings?
 4. what is left if the correction is taken from overlay MARKS (coarse features, placed by their printed edges, edge17.py's model)
    and not from the device patterns themselves;
 5. across the scan: the contacts against the end of an upper-layer line (a coarse edge under the lines' two poles).
The ring field is rotationally symmetric, so the light of any point on the arc lands where the centre point's does, turned about the
axis: the 33 points use the same traced footprints as the nine of direct17.py.
Checks: the general four-beam image against contact17.py's image sum (two pitches); the edge model turned by 90 degrees against itself;
contact17.py's figures at the nine original points. Run: python3 profile17.py (about ten minutes; 60 and 40 random machines, so its figures carry about a tenth of statistical error). Writes profile17.results.json."""
import sys, os, math, json, hashlib, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); D17 = HERE + '/direct17.py'; sys.path.insert(0, HERE)
import contact17 as CT, edge17 as ED
NA, LAM = 0.25, 13.5; DFINE = LAM / (34.0 * NA); DU = np.arange(-4, 5)
PATS = (("contacts, pitch 54 nm, poles of radius 0.18", 54.0, 27.0, 0.18), ("contacts, pitch 50 nm", 50.0, 25.0, 0.18), ("contacts, pitch 60 nm", 60.0, 30.0, 0.18), ("contacts, pitch 54 nm, poles of radius 0.12", 54.0, 27.0, 0.12))
def beams(pitch, cd, R, c=0.5):
    """For each of the four poles: the four beams of every source point: pupil x, pupil y [4, n], amplitude [4], order index [4, 2]."""
    D = LAM / (pitch * NA); a = lambda m: (cd / pitch) * np.sinc(m * cd / pitch); dx, dy = CT.disc(0.0, 0.0, R, step=0.045); out = []
    for s1 in (1, -1):
        for s2 in (1, -1):
            k = [(0, 0), (-s1, 0), (0, -s2), (-s1, -s2)]
            out.append((np.array([s1 * c + dx + m * D for m, n in k]), np.array([s2 * c + dy + n * D for m, n in k]), np.array([a(m) * a(n) for m, n in k]), k))
    return out
def Hof(B, W):
    """Image coefficients from the wavefront error W[pole][4, n] at the beams B."""
    H = np.zeros((9, 9), complex)
    for (px, py, am, k), w in zip(B, W):
        E = np.where(px * px + py * py <= 1.0, np.exp(2j * np.pi * w / LAM), 0)
        for j in range(4):
            for l in range(4): H[k[j][0] - k[l][0] + 4, k[j][1] - k[l][1] + 4] += am[j] * am[l] * np.mean(E[j] * np.conj(E[l]))
    return H / 4
def placer(pitch, cd):
    def I(H, x, y, d=None):
        ex = np.exp(2j * np.pi * DU * x / pitch); ey = np.exp(2j * np.pi * DU * y / pitch)
        if d == 'x': ex = ex * (2j * np.pi * DU / pitch)
        if d == 'y': ey = ey * (2j * np.pi * DU / pitch)
        return float((ex @ H @ ey).real)
    def place(H, thr):
        out = []
        for ax in 'xy':
            e = []
            for s in (-cd / 2, cd / 2):
                for _ in range(30): s -= ((I(H, s, 0) if ax == 'x' else I(H, 0, s)) - thr) / (I(H, s, 0, 'x') if ax == 'x' else I(H, 0, s, 'y'))
                e.append(s)
            out.append(0.5 * (e[0] + e[1]))
        return out
    return I, place
if __name__ == "__main__":
    t0 = time.time(); RES = {}; ok = True
    _src = open(D17).read(); ns = {'__file__': D17, '__name__': 'direct17_setup'}; exec(compile(_src[:_src.index("\nR={}")], D17, 'exec'), ns)
    geo, rad, rap, PHI9, pm, sg, rotm, basis, allh, cen, Ap, Pinv, SX, SY = (ns[k] for k in ("geo", "rad", "rap", "PHI", "pm", "sg", "rotm", "basis", "allh", "cen", "Ap", "Pinv", "sx", "sy"))
    hh = [geo[0][1][i] @ rotm(PHI9[0]) for i in range(6)]; t = all(np.abs(hh[i] @ rotm(PHI9[5]).T - geo[5][1][i]).max() < 1e-9 for i in range(6)); ok &= t
    print("CHECKS\n   a. the footprints of any point on the arc are the centre point's, turned about the axis (recovered from direct17.py's nine) -> %s" % ("PASS" if t else "FAIL"))
    NF = 33; PHI = np.radians(np.linspace(-25.7, 25.7, NF)); XS = 30.0 * np.sin(PHI); NINE = np.arange(0, NF, 4); assert np.allclose(PHI[NINE], PHI9)
    # the patterns
    BM = [beams(p, cd, R) for _, p, cd, R in PATS]; PL = [placer(p, cd) for _, p, cd, R in PATS]; THR = [PL[q][0](Hof(BM[q], [np.zeros(b[0].shape) for b in BM[q]]), PATS[q][2] / 2, 0) for q in range(len(PATS))]
    Wc = lambda x, y: 0.05 * CT.zern("coma", x, y)
    for q in (0, 2):
        CT.PITCH, CT.CD = PATS[q][1], PATS[q][2]; CT.D = LAM / (CT.PITCH * NA); qx, qy = (np.concatenate([b[0][0] for b in BM[q]]), np.concatenate([b[1][0] for b in BM[q]])); ref = CT.place(CT.harmonics(qx, qy, Wf=Wc), CT.image(CT.harmonics(qx, qy))(CT.CD / 2, 0))[0]
        mine = PL[q][1](Hof(BM[q], [Wc(b[0], b[1]) for b in BM[q]]), THR[q])[0]; t = abs(mine - ref) < 1e-6; ok &= t
        print("   b. %s, coma: the four-beam image %.5f nm, contact17.py's full image sum %.5f -> %s" % (PATS[q][0], mine / 0.05, ref / 0.05, "PASS" if t else "FAIL"))
    CT.PITCH, CT.CD, CT.D = 54.0, 27.0, 1.0
    # lines: every sixth source point of each pole, mirrored (the contacts' poles are sampled on a grid of 0.045)
    pos = np.where(SX > 0)[0][::6]; lx = np.concatenate([SX[pos], -SX[pos]]); ly = np.concatenate([SY[pos], SY[pos]]); lsg = np.sign(lx); lx2 = lx - lsg * DFINE
    # marks: a 675 nm slot in a period of 1350 nm, placed by its edges. Under the two poles (x and, for a line end, y) and under the four poles (x)
    pos6 = np.where(SX > 0)[0][::6]; dxs = np.concatenate([SX[pos6], -SX[pos6]]); dys = np.concatenate([SY[pos6], SY[pos6]]); qx, qy = CT.quad(0.18); qxs, qys = qx[::4], qy[::4]; ORD = ED.ORD; DC = ED.DC
    def markpts(sx_, sy_, axis):
        px = sx_[:, None] + (ORD[None, :] * DC if axis == 'x' else 0.0); py = sy_[:, None] + (ORD[None, :] * DC if axis == 'y' else 0.0); px, py = np.broadcast_arrays(px, py); return px, py, px ** 2 + py ** 2 <= 1.0
    MK = dict(dip_x=markpts(dxs, dys, 'x'), quad_x=markpts(qxs, qys, 'x'), dip_y=markpts(dxs, dys, 'y')); A675 = ED.amp(675.0); XE, EE = ED.edges_setup(675.0)
    MTHR = {k: float(ED.image(np.zeros(v[0].shape), v[2], A675, EE)[len(ED.XG) // 2]) for k, v in MK.items()}
    def mark(k, Wsn): return ED.centre(ED.image(Wsn, MK[k][2], A675, EE), MTHR[k])
    def mark_of(k, Wf): px, py, inp = MK[k]; return mark(k, Wf(px, py))
    t1 = abs(mark_of("dip_y", lambda x, y: 0.5 * CT.zern("tilt_y", x, y)) + 4) < 0.01 and abs(mark_of("quad_x", lambda x, y: 0.5 * CT.zern("tilt", x, y)) + 4) < 0.01
    ry = mark_of("dip_y", lambda x, y: 0.05 * CT.zern("trefoil_y", x, y)); px_, py_, inp_ = markpts(dys, dxs, 'x'); rx = ED.centre(ED.image(0.05 * CT.zern("trefoil_y", py_, px_), inp_, A675, EE), float(ED.image(np.zeros(px_.shape), inp_, A675, EE)[len(ED.XG) // 2]))
    E17 = json.load(open(HERE + '/edge17.results.json')); cm = abs(mark_of("dip_x", lambda x, y: 0.05 * CT.zern("coma", x, y))) / 0.05; t = t1 and abs(ry - rx) < 1e-9 and abs(cm - E17["per_nm"]["coma"]["edges"][0]) < 0.02; ok &= t
    print("   c. the mark: tilt -4 nm per half nanometre both ways; a line end's edges against the same model turned by 90 degrees (%.6f / %.6f); coma under the two poles %.2f (edge17.py: %.2f) -> %s" % (ry / 0.05, rx / 0.05, cm, E17["per_nm"]["coma"]["edges"][0], "PASS" if t else "FAIL"))
    RES["mark_per_nm"] = dict(coma=dict(two_poles=round(cm, 2), four_poles=round(abs(mark_of("quad_x", lambda x, y: 0.05 * CT.zern("coma", x, y))) / 0.05, 2)), trefoil=dict(two_poles=round(abs(mark_of("dip_x", lambda x, y: 0.05 * CT.zern("trefoil", x, y))) / 0.05, 2), four_poles=round(abs(mark_of("quad_x", lambda x, y: 0.05 * CT.zern("trefoil", x, y))) / 0.05, 2)))
    print("      a mark moves, per nm of wavefront: coma %.2f under two poles, %.2f under four; trefoil %.2f and %.2f" % (RES["mark_per_nm"]["coma"]["two_poles"], RES["mark_per_nm"]["coma"]["four_poles"], RES["mark_per_nm"]["trefoil"]["two_poles"], RES["mark_per_nm"]["trefoil"]["four_poles"]))
    # maps pupil -> mirror for the 33 field points
    MAP = []
    for m, p in enumerate(PHI):
        u = pm @ rotm(p).T; px, py = sg * u[:, 1], u[:, 0]; B = basis(px, py); row = []
        for i in range(6):
            c = np.linalg.lstsq(B, hh[i] @ rotm(p).T, rcond=None)[0]; d = dict(l1=basis(lx, ly) @ c, l2=basis(lx2, ly) @ c, pats=[[basis(b[0].ravel(), b[1].ravel()) @ c for b in bm] for bm in BM])
            if m in NINE: d["mk"] = {k: basis(v[0][v[2]], v[1][v[2]]) @ c for k, v in MK.items()}
            row.append(d)
        MAP.append(row)
    def run(beta, n, nmark, seed=21, fmax=1.25, fminfac=8.0):
        rs = np.random.default_rng(seed); L = np.zeros((n, NF)); Cx = np.zeros((len(PATS), n, NF)); Cy = np.zeros((len(PATS), n, NF)); M = {k: np.zeros((nmark, 9)) for k in MK}
        for t_ in range(n):
            wl = np.zeros((NF, 2, len(lx))); wp = [[np.zeros((NF,) + b[0].shape) for b in bm] for bm in BM]; wm = {k: np.zeros((9, int(v[2].sum()))) for k, v in MK.items()}
            for i in range(6):
                f = np.exp(rs.uniform(math.log(1 / (fminfac * rap[i])), math.log(fmax / rad[i]), 300)); an = rs.uniform(0, 2 * math.pi, 300); am = f ** ((2 - beta) / 2) * rs.normal(size=300); ph = rs.uniform(0, 2 * math.pi, 300)
                kx, ky = 2 * math.pi * f * np.cos(an), 2 * math.pi * f * np.sin(an)
                ev = lambda h: np.cos(np.outer(h[:, 0], kx) + np.outer(h[:, 1], ky) + ph) @ am
                w = ev(allh[i]); co = Pinv[i] @ w; res = w - Ap[i] @ co; sc = 0.08 / math.sqrt((res ** 2).mean())
                def W(h): return sc * (ev(h) - np.stack([np.ones(len(h)), h[:, 0] - cen[i][0], h[:, 1] - cen[i][1], ((h - cen[i]) ** 2).sum(1)], 1) @ co)
                for m in range(NF):
                    d = MAP[m][i]; wl[m, 0] += W(d["l1"]); wl[m, 1] += W(d["l2"])
                    for q in range(len(PATS)):
                        for z in range(4): wp[q][z][m] += W(d["pats"][q][z]).reshape(BM[q][z][0].shape)
                    if t_ < nmark and m in NINE:
                        j = int(m // 4)
                        for k in MK: wm[k][j] += W(d["mk"][k])
            for m in range(NF):
                L[t_, m] = -np.mean(lsg * (wl[m, 0] - wl[m, 1])) / (DFINE * NA)
                for q in range(len(PATS)): Cx[q, t_, m], Cy[q, t_, m] = PL[q][1](Hof(BM[q], [wp[q][z][m] for z in range(4)]), THR[q])
            if t_ < nmark:
                for k, v in MK.items():
                    for j in range(9):
                        Wsn = np.zeros(v[0].shape); Wsn[v[2]] = wm[k][j]; M[k][t_, j] = mark(k, Wsn)
        return L, Cx, Cy, M
    sd = lambda v: float(np.sqrt(np.mean(np.array(v) ** 2)))
    def fit(e, o, xs=XS): return np.array([r - np.polyval(np.polyfit(xs, r, o), xs) for r in e])
    def sampled(e, K):
        idx = np.round(np.linspace(0, NF - 1, K)).astype(int); return np.array([r - np.interp(XS, XS[idx], r[idx]) for r in e])
    C17 = json.load(open(HERE + '/contact17.results.json'))
    for key, beta, n, nmark in (("f2", 2.0, 60, 40), ("f3", 3.0, 40, 30)):
        L, Cx, Cy, M = run(beta, n, nmark); d = fit(L - Cx[0], 1); R = dict(n=n, marks_n=nmark); x9 = XS[NINE]
        nine = sd(fit((L - Cx[0])[:, NINE], 1, x9)); t = abs(nine / C17[key]["pair_own_settings"]["lin"] - 1) < 0.2 and abs(sd(fit(Cx[0][:, NINE], 1, x9)) / C17[key]["contacts_along"]["lin"] - 1) < 0.2; ok &= t
        print("\nspectrum 1/f^%d, %d machines, 33 points along the arc (nm, 1 sigma; 3 sigma in brackets)" % (beta, n))
        print("   d. at the nine original points: lines against contacts %.3f (contact17.py, more machines and source points: %.3f; within a fifth) -> %s" % (nine, C17[key]["pair_own_settings"]["lin"], "PASS" if t else "FAIL"))
        R["pair_lin"] = round(sd(d), 4); R["orders"] = {str(o): round(sd(fit(L - Cx[0], o)), 4) for o in (1, 2, 3, 4, 6, 8)}; R["sampled"] = {str(K): round(sd(sampled(d, K)), 4) for K in (5, 9, 17)}
        print("   1. lines (two poles) against contacts (four poles), after an offset and a rotation per layer: %.3f (%.2f). A smooth curve of order 2 / 3 / 4 / 6 / 8 leaves %s" % (sd(d), 3 * sd(d), " / ".join("%.3f" % R["orders"][str(o)] for o in (2, 3, 4, 6, 8))))
        print("      the profile known at 5 / 9 / 17 points along the arc and joined by straight lines leaves %s (%s)" % (" / ".join("%.3f" % R["sampled"][str(K)] for K in (5, 9, 17)), " / ".join("%.2f" % (3 * R["sampled"][str(K)]) for K in (5, 9, 17))))
        R["transfer"] = {PATS[q][0]: round(sd(fit(Cx[0] - Cx[q], 1)), 4) for q in range(1, len(PATS))}
        print("   2. a correction measured on the first contact pattern, used for another: left " + "; ".join("%s %.3f (%.2f)" % (k.replace("contacts, ", ""), v, 3 * v) for k, v in R["transfer"].items()))
        lL, lC = fit(L, 1), fit(Cx[0], 1); rho = float(np.corrcoef(lL.ravel(), lC.ravel())[0, 1]); R["lines_lin"] = round(sd(lL), 4); R["contacts_lin"] = round(sd(lC), 4); R["correlation_lines_contacts"] = round(rho, 3); R["two_machines_fixed3"] = round(3 * math.hypot(sd(lL), sd(lC)), 3)
        print("   3. lines alone %.3f, contacts alone %.3f, correlation between them on one machine %.2f: fixed term on one machine %.2f, between two machines %.2f (3 sigma)" % (sd(lL), sd(lC), rho, 3 * sd(d), R["two_machines_fixed3"]))
        Ln, Cn, Cyn = L[:nmark][:, NINE], Cx[0][:nmark][:, NINE], Cy[0][:nmark][:, NINE]; f9 = lambda e: sd(fit(e, 1, x9))
        R["marks"] = dict(lines_minus_mark_two_poles=round(f9(Ln - M["dip_x"]), 4), contacts_minus_mark_four_poles=round(f9(Cn - M["quad_x"]), 4), mark_pair=round(f9(M["dip_x"] - M["quad_x"]), 4), device_pair=round(f9(Ln - Cn), 4),
                          left_if_corrected_from_marks=round(f9((Ln - Cn) - (M["dip_x"] - M["quad_x"])), 4), correlation_mark_pair_device_pair=round(float(np.corrcoef(fit(M["dip_x"] - M["quad_x"], 1, x9).ravel(), fit(Ln - Cn, 1, x9).ravel())[0, 1]), 3))
        mk = R["marks"]; print("   4. marks (%d machines, nine points): the pair of marks differs by %.3f, the pair of device patterns by %.3f, correlation %.2f; a correction taken from the marks leaves %.3f (%.2f) on the device" % (nmark, mk["mark_pair"], mk["device_pair"], mk["correlation_mark_pair_device_pair"], mk["left_if_corrected_from_marks"], 3 * mk["left_if_corrected_from_marks"]))
        print("      mark to device, each layer: lines against their mark %.3f, contacts against theirs %.3f" % (mk["lines_minus_mark_two_poles"], mk["contacts_minus_mark_four_poles"]))
        R["across"] = dict(contacts=round(sd(fit(Cy[0], 1)), 4), line_end=round(f9(M["dip_y"]), 4), contacts_minus_line_end=round(f9(Cyn - M["dip_y"]), 4), orders={str(o): round(sd(fit(Cy[0], o)), 4) for o in (2, 4, 8)})
        ac = R["across"]; print("   5. across the scan: contacts alone %.3f (%.2f); the end of an upper-layer line (two poles) alone %.3f; contacts against line ends %.3f (%.2f)" % (ac["contacts"], 3 * ac["contacts"], ac["line_end"], ac["contacts_minus_line_end"], 3 * ac["contacts_minus_line_end"]))
        RES[key] = R; print("   (%.0f s so far)" % (time.time() - t0), flush=True)
    RES["validation_ok"] = bool(ok); RES["field_points"] = NF
    RES["script_sha256"] = hashlib.sha256(open(__file__, 'rb').read()).hexdigest(); json.dump(RES, open(HERE + '/profile17.results.json', 'w'), indent=1, sort_keys=True)
    print("\nvalidation: %s   (%.0f s)" % ("ALL PASS" if ok else "FAIL", time.time() - t0)); sys.exit(0 if ok else 1)
