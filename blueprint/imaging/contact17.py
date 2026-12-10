#!/usr/bin/env python3
"""Chapter 2, chain 7 run 1 (ledger E37, E38): A SECOND POLE SETTING, FOR THE CONTACT LAYER, AND THE PAIR WITH EACH LAYER UNDER ITS OWN.

The eighth referee pass (finding 1) showed that the claimed pair, 17 nm lines over contacts at a pitch of 54 nm, cannot be printed
inside the claim: under the two poles of the fine lines the contacts image at a steepness of 1.4 across the pole axis. Here:
 1. the contacts' image (thin mask, 27 nm openings) under several settings, in focus and with the allowances on (5% flare, 3 nm blur,
    46 nm of defocus), to choose one;
 2. the chosen setting: four poles on the diagonals of the pupil, at (+-0.5, +-0.5). The contacts' first orders are exactly one pupil
    radius apart, so each pole's light forms four beams on the four corners of a square centred on the axis;
 3. where the contacts then sit on real mirrors: the image is formed through the mirror maps of direct17.py (same random machines as
    pair17.py), and each opening is placed midway between its printed edges, along the scan and across it;
 4. the fixed term between 17 nm lines (two poles) and contacts (four poles), after an offset and a rotation per layer;
 5. how far the contacts slide with focus when the poles are unequal (the referee's finding 7), under both settings;
 6. the pair's totals under the strict and the proposed useful target, for the groupings the eighth pass named.
Checks: a tilt moves the contacts 8 nm per nm; the image sum against a second, brute-force image on a grid; the referee's own figure
for trefoil at this pitch under the lines' poles (5.11); pair17.py's figures for the lines and for the contacts under the lines' poles.
Run: python3 contact17.py   (a few minutes). Writes contact17.results.json."""
import sys, os, math, json, hashlib, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); D17 = HERE + '/direct17.py'; sys.path.insert(0, HERE + '/../budget')
NA, LAM, PITCH, CD = 0.25, 13.5, 54.0, 27.0; D = LAM / (PITCH * NA); DFINE = LAM / (34.0 * NA); ORD = range(-2, 3); DU = np.arange(-4, 5)
def a1(m): return (CD / PITCH) * np.sinc(m * CD / PITCH)
def harmonics(sx, sy, w=None, Wf=None, dz=0.0, oned=False):
    """Fourier coefficients H[du+4, dv+4] of the contacts' image for a source (points sx, sy in pupil units, weights w).
    oned=True: lines of the same pitch and width instead of contacts (orders along x only)."""
    w = np.ones(len(sx)) if w is None else w; C = {}
    for m in ORD:
        for n in ((0,) if oned else ORD):
            px, py = sx + m * D, sy + n * D; r2 = px * px + py * py; ph = np.zeros(len(sx))
            if Wf is not None: ph = ph + 2 * np.pi * Wf(px, py) / LAM
            if dz: ph = ph + 2 * np.pi * dz * (np.sqrt(1 - NA * NA * np.minimum(r2, 1.0)) - 1) / LAM
            c = np.where(r2 <= 1.0, a1(m) * (1.0 if oned else a1(n)) * np.exp(1j * ph), 0)
            if np.any(c): C[m, n] = c
    H = np.zeros((9, 9), complex)
    for (m, n), c in C.items():
        for (m2, n2), c2 in C.items(): H[m - m2 + 4, n - n2 + 4] += np.sum(w * c * np.conj(c2))
    return H / np.sum(w)
def image(H, blur=0.0, flare=0.0):
    Hb = H * np.exp(-2 * np.pi ** 2 * blur ** 2 * (DU[:, None] ** 2 + DU[None, :] ** 2) / PITCH ** 2)
    def I(x, y, d=None):
        ex = np.exp(2j * np.pi * DU * x / PITCH); ey = np.exp(2j * np.pi * DU * y / PITCH)
        if d == 'x': ex = ex * (2j * np.pi * DU / PITCH)
        if d == 'y': ey = ey * (2j * np.pi * DU / PITCH)
        v = (1 - flare) * float((ex @ Hb @ ey).real); return v if d else v + flare * float(H[4, 4].real)
    return I
def nils(H, blur=0.0, flare=0.0):
    I = image(H, blur, flare); return CD * abs(I(CD / 2, 0, 'x')) / I(CD / 2, 0), CD * abs(I(0, CD / 2, 'y')) / I(0, CD / 2)
def place(H, thr):
    """Where the opening prints: midway between its two edges (the image crossing thr), along x and along y. nm."""
    I = image(H); out = []
    for ax in 'xy':
        e = []
        for s0 in (-CD / 2, CD / 2):
            s = s0
            for _ in range(30):
                f = (I(s, 0) if ax == 'x' else I(0, s)) - thr; g = I(s, 0, 'x') if ax == 'x' else I(0, s, 'y'); s -= f / g
            e.append(s)
        out.append(0.5 * (e[0] + e[1]))
    return out
def brute(sx, sy, Wf, n=216):
    """A second route to the same image: fields summed on a grid, intensities added, edges found by interpolation. Returns x placement."""
    x = (np.arange(n) - n // 2) * PITCH / n; I = np.zeros(n); I0 = np.zeros(n)
    for s_x, s_y in zip(sx, sy):
        A = np.zeros(n, complex); A0 = np.zeros(n, complex)
        for m in ORD:
            for k in ORD:
                px, py = s_x + m * D, s_y + k * D
                if px * px + py * py <= 1.0: t = a1(m) * a1(k) * np.exp(2j * np.pi * m * x / PITCH); A0 += t; A += t * np.exp(2j * np.pi * Wf(px, py) / LAM)
        I += abs(A) ** 2; I0 += abs(A0) ** 2
    thr = np.interp(CD / 2, x, I0); h = n // 2; l = np.interp(thr, I[h - n // 3:h], x[h - n // 3:h]); r = np.interp(thr, I[h:h + n // 3][::-1], x[h:h + n // 3][::-1]); return 0.5 * (l + r)
def disc(cx, cy, R, step=0.03):
    g = np.arange(-R, R + 1e-9, step); X, Y = np.meshgrid(g, g); k = X * X + Y * Y <= R * R + 1e-12; return cx + X[k], cy + Y[k]
def quad(R=0.18, c=0.5):
    xs, ys = [], []
    for s1 in (1, -1):
        for s2 in (1, -1): x, y = disc(s1 * c, s2 * c, R); xs.append(x); ys.append(y)
    return np.concatenate(xs), np.concatenate(ys)
def zern(kind, x, y):
    r = np.hypot(x, y); t = np.arctan2(y, x)
    return {"tilt": 2 * x, "tilt_y": 2 * y, "coma": math.sqrt(8) * (3 * r ** 3 - 2 * r) * np.cos(t), "coma_y": math.sqrt(8) * (3 * r ** 3 - 2 * r) * np.sin(t), "trefoil": math.sqrt(8) * r ** 3 * np.cos(3 * t), "trefoil_y": math.sqrt(8) * r ** 3 * np.sin(3 * t)}[kind]
if __name__ == "__main__":
    import overlay17 as OV, usecase17 as UC
    t0 = time.time(); RES = {}; ok = True
    _src = open(D17).read(); ns = {'__file__': D17, '__name__': 'direct17_setup'}; exec(compile(_src[:_src.index("\nR={}")], D17, 'exec'), ns)
    geo, rad, rap, XS, PHI, pm, sg, rotm, basis, hi, lo, sy_, allh, cen, Ap, Pinv, SX, SY = (ns[k] for k in ("geo", "rad", "rap", "XS", "PHI", "pm", "sg", "rotm", "basis", "hi", "lo", "sy", "allh", "cen", "Ap", "Pinv", "sx", "sy"))
    # ---- 1. settings ----
    QX, QY = quad(); rr = np.hypot(*np.meshgrid(np.arange(-0.9, 0.91, 0.05), np.arange(-0.9, 0.91, 0.05))); gx, gy = np.meshgrid(np.arange(-0.9, 0.91, 0.05), np.arange(-0.9, 0.91, 0.05)); k = (rr >= 0.55) & (rr <= 0.85)
    SETS = [("the lines' two poles", SX, SY), ("the lines' poles on both axes", np.concatenate([SX, SY]), np.concatenate([SY, SX])), ("a ring, 0.55-0.85", gx[k], gy[k]),
            ("four poles on the diagonals, radius 0.12", *quad(0.12)), ("four poles on the diagonals, radius 0.18", QX, QY), ("four poles on the diagonals, radius 0.25", *quad(0.25))]
    print("1. CONTACTS at a pitch of 54 nm, 27 nm openings, thin mask, perfect optics. Steepness along the scan / across it"); RES["settings"] = {}
    for name, x, y in SETS:
        H0 = harmonics(x, y); a = nils(H0); b = nils(harmonics(x, y, dz=46.0), blur=3.0, flare=0.05); c = nils(harmonics(x, y, dz=70.0), blur=3.0, flare=0.05)
        RES["settings"][name] = dict(in_focus=[round(a[0], 2), round(a[1], 2)], allowances_46nm=[round(b[0], 2), round(b[1], 2)], allowances_70nm=[round(c[0], 2), round(c[1], 2)])
        print("   %-42s in focus %.2f / %.2f; with 5%% flare, 3 nm blur and 46 nm of defocus %.2f / %.2f; at 70 nm %.2f / %.2f" % (name, *a, *b, *c))
    ch = RES["settings"]["four poles on the diagonals, radius 0.18"]; t = min(ch["allowances_70nm"]) >= 2.0 and min(RES["settings"]["the lines' two poles"]["in_focus"]) < 2.0; ok &= t
    print("   -> chosen: four poles on the diagonals, radius 0.18: %.2f both ways with every allowance on at 70 nm of defocus (bar 2.0) -> %s" % (min(ch["allowances_70nm"]), "PASS" if t else "FAIL"))
    # ---- 2. checks of the placement machinery ----
    print("\n2. CHECKS"); H0 = harmonics(QX, QY); THR = image(H0)(CD / 2, 0); RES["per_nm"] = {}
    px_ = place(harmonics(QX, QY, Wf=lambda x, y: 0.5 * zern("tilt", x, y)), THR); py_ = place(harmonics(QX, QY, Wf=lambda x, y: 0.5 * zern("tilt_y", x, y)), THR); t = abs(px_[0] + 4) < 1e-3 and abs(py_[1] + 4) < 1e-3 and abs(px_[1]) < 1e-6; ok &= t
    print("   a. half a nanometre of tilt moves the contacts %.4f nm along and, turned, %.4f nm across (2/NA per nm = -4) -> %s" % (px_[0], py_[1], "PASS" if t else "FAIL"))
    for kind in ("coma", "trefoil"):
        v = place(harmonics(QX, QY, Wf=lambda x, y: 0.05 * zern(kind, x, y)), THR)[0] / 0.05; vy = place(harmonics(QX, QY, Wf=lambda x, y: 0.05 * zern(kind + "_y", x, y)), THR)[1] / 0.05
        b_ = brute(QX[::7], QY[::7], lambda x, y: 0.05 * zern(kind, x, y)) / 0.05; h_ = place(harmonics(QX[::7], QY[::7], Wf=lambda x, y: 0.05 * zern(kind, x, y)), image(harmonics(QX[::7], QY[::7]))(CD / 2, 0))[0] / 0.05
        ln = float(np.mean(zern(kind, hi, sy_) - zern(kind, lo, sy_)) / (DFINE * NA)); t = abs(b_ - h_) < 0.01 * max(1, abs(h_)); ok &= t
        RES["per_nm"][kind] = dict(contacts_four_poles=round(abs(v), 3), contacts_four_poles_across=round(abs(vy), 3), lines=round(abs(ln), 3))
        print("   b. %s: contacts under four poles move %.3f nm per nm (%.3f across); 17 nm lines %.3f. The image sum against a brute-force image on a grid: %.4f / %.4f -> %s" % (kind, abs(v), abs(vy), abs(ln), h_, b_, "PASS" if t else "FAIL"))
    def edge_x(H, thr):
        I = image(H); e = []
        for s in (-CD / 2, CD / 2):
            for _ in range(30): s -= (I(s, 0) - thr) / I(s, 0, 'x')
            e.append(s)
        return 0.5 * (e[0] + e[1])
    W3 = lambda x, y: 0.05 * zern("trefoil", x, y); v1 = edge_x(harmonics(SX, SY, Wf=W3, oned=True), image(harmonics(SX, SY, oned=True))(CD / 2, 0)) / 0.05
    v = place(harmonics(SX, SY, Wf=W3), image(harmonics(SX, SY))(CD / 2, 0))[0] / 0.05; sg_ = np.sign(SX); two = abs(float(np.mean(sg_ * (zern("trefoil", SX, SY) - zern("trefoil", SX - sg_ * D, SY)))) / (D * NA)); t = abs(abs(v1) - two) < 0.002 and abs(abs(v1) / 5.105 - 1) < 0.05; ok &= t; RES["per_nm"]["trefoil"]["lines_at_54_pitch_two_poles"] = round(abs(v1), 3); RES["per_nm"]["trefoil"]["contacts_two_poles"] = round(abs(v), 3)
    print("   c. LINES at a pitch of 54 nm under the lines' two poles, trefoil: %.4f nm per nm by the image, %.4f by the two-beam formula on the same source points; the eighth referee's own image model, with its own source points, gave 5.105 (within 5%%) -> %s" % (abs(v1), two, "PASS" if t else "FAIL"))
    print("      but CONTACTS at that pitch under the same poles move %.3f: their diagonal orders also enter the pupil, so pair17.py's 'contacts' figure was that of lines at the contacts' pitch" % abs(v))
    # ---- 5. slide with focus when the poles are unequal ----
    print("\n5. SLIDE WITH FOCUS at 46 nm of defocus, poles unequal by 8 / 24 / 51% (thin mask; the inequality put in by hand)"); RES["focus_slide"] = {}
    for name, x, y, od in (("lines at 54 nm pitch, the lines' two poles", SX, SY, True), ("contacts, the lines' two poles", SX, SY, False), ("contacts, four poles on the diagonals", QX, QY, False)):
        thr = image(harmonics(x, y, oned=od))(CD / 2, 0); row = []
        for e in (0.08, 0.24, 0.51):
            w = np.where(x > 0, 1 + e / 2, 1 - e / 2); H = harmonics(x, y, w=w, dz=46.0, oned=od); row.append(abs(edge_x(H, thr) if od else place(H, thr)[0]))
        RES["focus_slide"][name] = [round(v, 3) for v in row]; print("   %-44s %.3f / %.3f / %.3f nm%s" % (name + ":", *row, "   (the referee: 0.14 / 0.39 / 0.73)" if od else ""))
    r1 = RES["focus_slide"]["lines at 54 nm pitch, the lines' two poles"]; t = max(RES["focus_slide"]["contacts, four poles on the diagonals"]) < 0.01 and abs(r1[0] - 0.14) < 0.02 and abs(r1[1] - 0.39) < 0.04; ok &= t
    print("   -> under its own four poles the contact layer does not slide with focus to first order (each pole's four beams sit at one radius) -> %s" % ("PASS" if t else "FAIL"))
    # ---- 3, 4. on the mirror maps ----
    DX, DY = disc(0.0, 0.0, 0.18); ND = len(DX); CORN = [(0, 0), (1, 0), (0, 1), (1, 1)]
    BS = np.zeros((4, 4))                                                # sum over the four poles of the products of beam amplitudes
    for z in CORN:
        b = [a1(abs(c[0] - z[0])) * a1(abs(c[1] - z[1])) for c in CORN]; BS += np.outer(b, b)
    def H_corners(Wc):
        """Wc[4][ND]: wavefront error at the four corners for every source offset. The image's coefficients (orders -1..1), four equal poles."""
        E = np.exp(2j * np.pi * Wc / LAM); H = np.zeros((9, 9), complex)
        for j, c in enumerate(CORN):
            for l, c2 in enumerate(CORN): H[c[0] - c2[0] + 4, c[1] - c2[1] + 4] += BS[j, l] * np.mean(E[j] * np.conj(E[l]))
        return H / 4
    Ht = H_corners(np.zeros((4, ND))); t = np.abs(Ht - harmonics(QX, QY)).max() < 1e-12
    Wt = lambda x, y: 0.05 * zern("coma", x, y); t &= abs(place(H_corners(np.array([Wt(c[0] - 0.5 + DX, c[1] - 0.5 + DY) for c in CORN])), THR)[0] - place(harmonics(QX, QY, Wf=Wt), THR)[0]) < 1e-9; ok &= bool(t)
    print("\n   d. the four-corner short cut used on the mirror maps gives the same image as the full sum, with and without coma -> %s" % ("PASS" if t else "FAIL"))
    MAP = []
    for m, p in enumerate(PHI):
        u = pm @ rotm(p).T; px, py = sg * u[:, 1], u[:, 0]; B = basis(px, py); row = []
        for i in range(6):
            c = np.linalg.lstsq(B, geo[m][1][i], rcond=None)[0]
            row.append(([basis(x_, sy_) @ c for x_ in (hi, lo, hi - D, lo + D)], [basis(cc[0] - 0.5 + DX, cc[1] - 0.5 + DY) @ c for cc in CORN]))
        MAP.append(row)
    def run(beta, n, seed=21, fmax=1.25, fminfac=8.0):
        """For n random machines (drawn exactly as direct17.run draws them): 17 nm lines along the scan; contacts under four poles along and across; contacts under the lines' poles (two-beam formula)."""
        rs = np.random.default_rng(seed); out = np.zeros((4, n, 9))
        for t_ in range(n):
            WL = np.zeros((9, 4, len(hi))); WC = np.zeros((9, 4, ND))
            for i in range(6):
                f = np.exp(rs.uniform(math.log(1 / (fminfac * rap[i])), math.log(fmax / rad[i]), 300)); an = rs.uniform(0, 2 * math.pi, 300); am = f ** ((2 - beta) / 2) * rs.normal(size=300); ph = rs.uniform(0, 2 * math.pi, 300)
                kx, ky = 2 * math.pi * f * np.cos(an), 2 * math.pi * f * np.sin(an)
                ev = lambda h: np.cos(np.outer(h[:, 0], kx) + np.outer(h[:, 1], ky) + ph) @ am
                w = ev(allh[i]); co = Pinv[i] @ w; res = w - Ap[i] @ co; sc = 0.08 / math.sqrt((res ** 2).mean())
                def W(h): return sc * (ev(h) - np.stack([np.ones(len(h)), h[:, 0] - cen[i][0], h[:, 1] - cen[i][1], ((h - cen[i]) ** 2).sum(1)], 1) @ co)
                for m in range(9):
                    L, C = MAP[m][i]
                    for q in range(4): WL[m, q] += W(L[q]); WC[m, q] += W(C[q])
            for m in range(9):
                out[0, t_, m] = -(WL[m, 0] - WL[m, 1]).mean() / (DFINE * NA)
                out[1, t_, m], out[2, t_, m] = place(H_corners(WC[m]), THR)
                out[3, t_, m] = -0.5 * ((WL[m, 0] - WL[m, 2]).mean() + (WL[m, 3] - WL[m, 1]).mean()) / (D * NA)
        return out
    sd = lambda v: float(np.sqrt(np.mean(np.array(v) ** 2))); fit = lambda e, o: np.array([r - np.polyval(np.polyfit(XS, r, o), XS) for r in e])
    st = lambda d: dict(raw=round(sd(d), 4), lin=round(sd(fit(d, 1)), 4), bow=round(sd(fit(d, 2)), 4), o3=round(sd(fit(d, 3)), 4), o4=round(sd(fit(d, 4)), 4))
    P17 = json.load(open(HERE + '/pair17.results.json')); print("\n3, 4. ON THE MIRROR MAPS (nm; 1 sigma along the strip after an offset and a rotation per layer, 3 sigma in brackets)")
    for key, beta, n in (("f2", 2.0, 300), ("f3", 3.0, 150)):
        o = run(beta, n); R = dict(n=n, lines=st(o[0]), contacts_along=st(o[1]), contacts_across=st(o[2]), contacts_two_poles=st(o[3]), pair_own_settings=st(o[0] - o[1]), pair_lines_poles=st(o[0] - o[3])); RES[key] = R
        pf = P17[key]; t = abs(R["lines"]["lin"] - pf["alone"]["17 nm lines"]["lin"]) < 0.002 and abs(R["pair_lines_poles"]["lin"] - pf["under_17nm_lines"]["contacts at 54 nm pitch"]["lin"]) < 0.002; ok &= t
        print("   spectrum 1/f^%d, %d machines. Check against pair17.py: lines alone %.4f (%.4f there); lines over contacts, both under the lines' poles %.4f (%.4f) -> %s" % (beta, n, R["lines"]["lin"], pf["alone"]["17 nm lines"]["lin"], R["pair_lines_poles"]["lin"], pf["under_17nm_lines"]["contacts at 54 nm pitch"]["lin"], "PASS" if t else "FAIL"))
        print("      contacts under four poles, alone: along %.3f (%.2f), across %.3f (%.2f); with a bow %.3f / %.3f" % (R["contacts_along"]["lin"], 3 * R["contacts_along"]["lin"], R["contacts_across"]["lin"], 3 * R["contacts_across"]["lin"], R["contacts_along"]["bow"], R["contacts_across"]["bow"]))
        print("      17 nm lines (two poles) over contacts (four poles), along the scan: %.3f (%.2f); with a bow %.3f (%.2f)   [both under the lines' poles: %.3f (%.2f)]" % (R["pair_own_settings"]["lin"], 3 * R["pair_own_settings"]["lin"], R["pair_own_settings"]["bow"], 3 * R["pair_own_settings"]["bow"], R["pair_lines_poles"]["lin"], 3 * R["pair_lines_poles"]["lin"]))
        print("      that pair with the profile along the arc written into the mask as a smooth curve of order 3 / 4: %.3f / %.3f (%.2f / %.2f); the contacts across the scan, the same: %.3f / %.3f (%.2f / %.2f)" % (R["pair_own_settings"]["o3"], R["pair_own_settings"]["o4"], 3 * R["pair_own_settings"]["o3"], 3 * R["pair_own_settings"]["o4"], R["contacts_across"]["o3"], R["contacts_across"]["o4"], 3 * R["contacts_across"]["o3"], 3 * R["contacts_across"]["o4"]))
        print("      (%.0f s so far)" % (time.time() - t0), flush=True)
    # ---- 6. totals ----
    full = list(OV.ROWS) + UC.NEW; G = dict(OV.GROUPS); Gt = dict(G); Gt.update(UC.TABLES)
    Ga = dict(G); Ga["frame temperature (mirror drift and frame)"] = ("mirror drift", "frame drift", "alignment sensor to image"); Ga["mask height and clamping"] = ("mask height", "mask clamping"); Ga.update(UC.TABLES)
    fx = sorted(3 * RES[k]["pair_own_settings"]["lin"] for k in ("f2", "f3")); fb = sorted(3 * RES[k]["pair_own_settings"]["bow"] for k in ("f2", "f3")); RES["fixed"] = dict(lin=[round(fx[0], 3), round(fx[1], 3)], bow=[round(fb[0], 3), round(fb[1], 3)]); RES["totals"] = {}
    print("\n6. THE PAIR, each layer under its own setting, one machine, along the scan: fixed term %.2f-%.2f nm (3 sigma; %.2f-%.2f with a bow)" % (*fx, *fb))
    sp = lambda tot, tg: 100 * (1 - tot / tg)
    for key, label, g in (("as_claimed", "the three groups of the claim", G), ("tables", "the two tables grouped as well", Gt), ("all", "every grouping the eighth pass named", Ga)):
        c = OV.grouped(full, g); a, b = math.hypot(c, fx[0]), math.hypot(c, fx[1]); RES["totals"][key] = dict(changing=round(c, 3), nm=[round(a, 3), round(b, 3)], strict=[round(sp(b, OV.TARGET_ONE), 1), round(sp(a, OV.TARGET_ONE), 1)], useful=[round(sp(b, OV.TARGET_USEFUL_ONE), 1), round(sp(a, OV.TARGET_USEFUL_ONE), 1)])
        print("   %-40s changing %.3f -> %.3f-%.3f nm; against the strict %.3f: %+.1f%% to %+.1f%%; against the proposed 1.5: %+.1f%% to %+.1f%%" % (label + ":", c, a, b, OV.TARGET_ONE, sp(b, OV.TARGET_ONE), sp(a, OV.TARGET_ONE), sp(b, OV.TARGET_USEFUL_ONE), sp(a, OV.TARGET_USEFUL_ONE)))
    c0 = OV.grouped(full, G); RES["remedies"] = {}
    for key, label in (("bow", "a bow per layer as well"), ("o3", "the profile written into the mask as a curve of order 3"), ("o4", "... of order 4")):
        f = sorted(3 * RES[k]["pair_own_settings"][key] for k in ("f2", "f3")); a, b = math.hypot(c0, f[0]), math.hypot(c0, f[1]); RES["remedies"][key] = dict(fixed=[round(f[0], 3), round(f[1], 3)], nm=[round(a, 3), round(b, 3)], strict=[round(sp(b, OV.TARGET_ONE), 1), round(sp(a, OV.TARGET_ONE), 1)], useful=[round(sp(b, OV.TARGET_USEFUL_ONE), 1), round(sp(a, OV.TARGET_USEFUL_ONE), 1)])
        print("   with %-58s fixed %.2f-%.2f -> %.3f-%.3f nm; strict %+.1f%% to %+.1f%%; proposed 1.5: %+.1f%% to %+.1f%%" % (label + ":", *f, a, b, sp(b, OV.TARGET_ONE), sp(a, OV.TARGET_ONE), sp(b, OV.TARGET_USEFUL_ONE), sp(a, OV.TARGET_USEFUL_ONE)))
    a, b = math.hypot(c0, 0.05), math.hypot(c0, 0.10); RES["remedies"]["measured"] = dict(fixed=[0.05, 0.10], nm=[round(a, 3), round(b, 3)], strict=[round(sp(b, OV.TARGET_ONE), 1), round(sp(a, OV.TARGET_ONE), 1)], useful=[round(sp(b, OV.TARGET_USEFUL_ONE), 1), round(sp(a, OV.TARGET_USEFUL_ONE), 1)])
    print("   with the whole profile measured and written in (left: the measurement, 0.05-0.10 nm, a metrology wall): %.3f-%.3f nm; strict %+.1f%% to %+.1f%%; proposed 1.5: %+.1f%% to %+.1f%%" % (a, b, sp(b, OV.TARGET_ONE), sp(a, OV.TARGET_ONE), sp(b, OV.TARGET_USEFUL_ONE), sp(a, OV.TARGET_USEFUL_ONE)))
    RES["remedies"]["measured_0p3"] = {}; need = math.sqrt((0.8 * OV.TARGET_USEFUL_ONE) ** 2 - c0 ** 2); RES["remedies"]["fixed_allowed_for_a_fifth_under_useful"] = round(need, 3)
    print("   for a fifth under the proposed 1.5 nm the fixed term may be %.3f nm (3 sigma): the profile need only be measured to that, and 0.3 nm is the best figure read for printed position (G14)" % need)
    for key, label, g in (("as_claimed", "the three groups of the claim", G), ("tables", "the two tables grouped as well", Gt), ("all", "every grouping the eighth pass named", Ga)):
        c = OV.grouped(full, g); tot = math.hypot(c, 0.3); RES["remedies"]["measured_0p3"][key] = dict(nm=round(tot, 3), strict=round(sp(tot, OV.TARGET_ONE), 1), useful=round(sp(tot, OV.TARGET_USEFUL_ONE), 1))
        print("   profile measured to 0.3 nm and written into the mask, %-40s %.3f nm; strict %+.1f%%; proposed 1.5: %+.1f%%" % (label + ":", tot, sp(tot, OV.TARGET_ONE), sp(tot, OV.TARGET_USEFUL_ONE)))
    RES["validation_ok"] = bool(ok); RES["quad"] = dict(centre=0.5, radius=0.18, source_points=int(len(QX)))
    RES["script_sha256"] = hashlib.sha256(open(__file__, 'rb').read()).hexdigest(); json.dump(RES, open(HERE + '/contact17.results.json', 'w'), indent=1, sort_keys=True)
    print("\nvalidation: %s   (%.0f s)" % ("ALL PASS" if ok else "FAIL", time.time() - t0)); sys.exit(0 if ok else 1)
