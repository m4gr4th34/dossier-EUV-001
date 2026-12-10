#!/usr/bin/env python3
"""Chapter 2, chain 7 run 3 (ledger E41): COARSE FEATURES AND MARKS - WHICH READING GIVES WHICH FIGURE, AND ALIGNMENT ON MARKS.

1. The eighth referee's image of a coarse line moved 26.8 nm per nm of coma where edge17.py's gave 11.1 (trefoil 10.3 against 9.9;
   the local-slope model 40.6 and 19.7). Here a coarse feature is imaged with everything that could explain the difference varied
   one at a time: the level at which the edge is taken, the tone (clear slot or dark line), the width, the period, the source, and
   whether the feature is placed by the mid-point of its edges or by one edge.
2. A mark cut into fine lines (20 lines of 17 nm inside a 680 nm slot, read as a whole by the phase of the printed pattern): does it
   move with the device lines or with a plain mark?
3. On the mirror maps (nine points, the machines of profile17.py): if the offset and rotation of a layer come from marks and not from
   the device patterns, what is added; with plain marks at all nine points, at the two ends only, and with the cut mark for the lines.
Checks: the general image against edge17.py's own (coma 11.09); tilt for every reader; the cut mark's image against a brute-force sum.
Run: python3 marks17.py (about eight minutes). Writes marks17.results.json."""
import sys, os, math, json, hashlib, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); D17 = HERE + '/direct17.py'; sys.path.insert(0, HERE)
import contact17 as CT, edge17 as ED, profile17 as PF
NA, LAM = 0.25, 13.5; DFINE = LAM / (34.0 * NA)
def slot(sx, sy, Wf, width, period, tone="clear", level=None, read="mid", span=14.0):
    """A slot (or dark line) of the given width in the given period, imaged from source points (sx, sy) through wavefront Wf (nm).
    The edge is where the image crosses `level` x the clear-field intensity (None: the level it crosses at the nominal edge with
    perfect optics). read: 'mid' (mid-point of the two edges), 'left' or 'right' (that edge's own shift). nm."""
    dc = LAM / (period * NA); N = int(2.0 / dc) + 2; o = np.arange(-N, N + 1); a = (width / period) * np.sinc(o * width / period)
    if tone == "dark": a = -a; a[N] += 1.0
    px = sx[:, None] + o[None, :] * dc; py = np.repeat(sy[:, None], len(o), 1); inp = px ** 2 + py ** 2 <= 1.0
    xg = np.linspace(-span, span, int(40 * span) + 1); xs = np.concatenate([-width / 2 + xg, width / 2 + xg]); E = np.exp(2j * np.pi * np.outer(o, xs) / period)
    def img(W): return (np.abs(np.where(inp, a * np.exp(2j * np.pi * W / LAM), 0) @ E) ** 2).mean(0)
    I0 = img(np.zeros(px.shape)); n = len(xg); clear = float((np.abs(np.where(inp, a, 0).sum(1)) ** 2).mean()) if tone == "clear" else 1.0
    thr = float(I0[n // 2]) if level is None else level * max(I0.max(), 1e-12) if tone == "clear" else level * I0.max()
    def edges(I):
        l, r = I[:n], I[n:]; sl = 1 if l[-1] > l[0] else -1
        return float(np.interp(thr, l[::sl], xg[::sl])), float(np.interp(thr, r[::-sl], xg[::-sl]))
    l0, r0 = edges(I0); l1, r1 = edges(img(Wf(px, py)))
    return {"mid": 0.5 * ((l1 - l0) + (r1 - r0)), "left": l1 - l0, "right": r1 - r0}[read]
def centroid(sx, sy, Wf, width, period):
    """The same slot placed by the centre of gravity of its light (out to 40 nm beyond each edge) instead of by its edges. nm."""
    dc = LAM / (period * NA); N = int(2.0 / dc) + 2; o = np.arange(-N, N + 1); a = (width / period) * np.sinc(o * width / period)
    px = sx[:, None] + o[None, :] * dc; py = np.repeat(sy[:, None], len(o), 1); inp = px ** 2 + py ** 2 <= 1.0; x = np.arange(-width / 2 - 40, width / 2 + 40.01, 1.0); E = np.exp(2j * np.pi * np.outer(o, x) / period)
    c = lambda W: float(np.sum(x * (np.abs(np.where(inp, a * np.exp(2j * np.pi * W / LAM), 0) @ E) ** 2).mean(0)) / np.sum((np.abs(np.where(inp, a * np.exp(2j * np.pi * W / LAM), 0) @ E) ** 2).mean(0)))
    return c(Wf(px, py)) - c(np.zeros(px.shape))
# ---- the mark cut into fine lines ----
PC, NL = 1360.0, 20; DCS = LAM / (PC * NA); KS = np.arange(-95, 96); XC = np.arange(-PC / 2, PC / 2, 0.5) + 0.2      # off the lines' edges, so that no sample sits exactly on the level
def cut_amp():
    c = np.zeros(len(KS))
    for m in (-1, 0, 1):
        af = 0.5 * np.sinc(m * 0.5) * (-1) ** m; n = KS - 40 * m; c += af * (NL * 34.0 / PC) * np.sinc(n * NL * 34.0 / PC)
    return c
CAMP = cut_amp(); ECUT = np.exp(2j * np.pi * np.outer(KS, XC) / PC)
def cut_points(sx, sy): px = sx[:, None] + KS[None, :] * DCS; py = np.repeat(sy[:, None], len(KS), 1); return px, py, px ** 2 + py ** 2 <= 1.0
def cut_image(Wsn, inp): return (np.abs(np.where(inp, CAMP * np.exp(2j * np.pi * Wsn / LAM), 0) @ ECUT) ** 2).mean(0)
def cut_read(I, thr):
    """The printed pattern (image above thr) read as a whole: the phase of its fundamental at the mark's period. nm."""
    s = I - thr; k = np.where(s[:-1] * s[1:] < 0)[0]; xc = XC[k] - s[k] * 0.5 / (s[k + 1] - s[k]); up = s[k + 1] > 0
    z = np.sum(np.where(up, -1.0, 1.0) * np.exp(2j * np.pi * xc / PC)); return float(np.angle(z * np.exp(-1j * np.pi / 2) * 1j) * PC / (2 * np.pi))
if __name__ == "__main__":
    t0 = time.time(); RES = {}; ok = True
    _src = open(D17).read(); ns = {'__file__': D17, '__name__': 'direct17_setup'}; exec(compile(_src[:_src.index("\nR={}")], D17, 'exec'), ns)
    geo, rad, rap, XS, PHI, pm, sg, rotm, basis, allh, cen, Ap, Pinv, SX, SY = (ns[k] for k in ("geo", "rad", "rap", "XS", "PHI", "pm", "sg", "rotm", "basis", "allh", "cen", "Ap", "Pinv", "sx", "sy"))
    p6 = np.where(SX > 0)[0][::6]; d6x = np.concatenate([SX[p6], -SX[p6]]); d6y = np.concatenate([SY[p6], SY[p6]]); p12 = np.where(SX > 0)[0][::12]; dx_ = np.concatenate([SX[p12], -SX[p12]]); dy_ = np.concatenate([SY[p12], SY[p12]])
    Z = lambda kind, amp=0.05: (lambda x, y: amp * CT.zern(kind, x, y)); per = lambda v: abs(v) / 0.05
    # ---- 1. which reading gives which figure ----
    print("1. A COARSE FEATURE UNDER THE LINES' TWO POLES: nm of placement per nm of coma / of trefoil")
    base = [per(slot(d6x, d6y, Z(k), 675.0, 1350.0)) for k in ("coma", "trefoil")]; E17 = json.load(open(HERE + '/edge17.results.json'))["per_nm"]
    t = abs(base[0] - E17["coma"]["edges"][0]) < 0.03 and abs(base[1] - E17["trefoil"]["edges"][0]) < 0.03 and abs(slot(d6x, d6y, lambda x, y: 0.5 * CT.zern("tilt", x, y), 675.0, 1350.0) + 4) < 0.01; ok &= t
    print("   check: this script's image against edge17.py's own: coma %.2f (%.2f), trefoil %.2f (%.2f); tilt -4 nm per half nanometre -> %s" % (base[0], E17["coma"]["edges"][0], base[1], E17["trefoil"]["edges"][0], "PASS" if t else "FAIL"))
    pt = (np.array([0.794, -0.794]), np.array([0.0, 0.0])); CASES = [("as in edge17.py: clear 675 nm slot, period 1350, mid-point of the edges, level of the nominal edge", dict()),
        ("edge taken at 0.2 of the brightest level", dict(level=0.2)), ("edge taken at 0.3", dict(level=0.3)), ("edge taken at 0.5", dict(level=0.5)),
        ("dark line instead of clear slot", dict(tone="dark")), ("dark line, edge at 0.3", dict(tone="dark", level=0.3)),
        ("width 135 nm", dict(width=135.0)), ("width 270 nm", dict(width=270.0)), ("width 2000 nm in a period of 5400", dict(width=2000.0, period=5400.0)),
        ("675 nm slot alone in a period of 5400", dict(period=5400.0)), ("one edge only (left)", dict(read="left")), ("one edge only (right)", dict(read="right")),
        ("source: one point at the centre of each pole", dict(src=pt)), ("source: every point of both poles", dict(src=(SX, SY))),
        ("one point per pole, dark line", dict(src=pt, tone="dark")), ("one point per pole, one edge (right)", dict(src=pt, read="right"))]
    RES["readings"] = {}
    for label, kw in CASES:
        kw = dict(kw); sx_, sy_ = kw.pop("src", (d6x, d6y)); w = kw.pop("width", 675.0); p = kw.pop("period", 1350.0); v = [per(slot(sx_, sy_, Z(k), w, p, **kw)) for k in ("coma", "trefoil")]
        RES["readings"][label] = [round(v[0], 2), round(v[1], 2)]; print("   %-98s %6.2f / %6.2f" % (label, v[0], v[1]))
    v = [per(centroid(d6x, d6y, Z(k), 675.0, 1350.0)) for k in ("coma", "trefoil")]; RES["readings"]["placed by the centre of gravity of its light, not by its edges"] = [round(v[0], 2), round(v[1], 2)]; print("   %-98s %6.2f / %6.2f" % ("placed by the centre of gravity of its light, not by its edges", v[0], v[1]))
    sgn = np.sign(SX); sl = [abs(float(np.mean(-(sgn * (CT.zern(k, SX, SY) - CT.zern(k, SX - sgn * 0.04, SY))))) / (0.04 * NA)) for k in ("coma", "trefoil")]; RES["slope_model"] = [round(sl[0], 2), round(sl[1], 2)]
    v = np.array(list(RES["readings"].values())); RES["range"] = dict(coma=[float(v[:, 0].min()), float(v[:, 0].max())], trefoil=[float(v[:, 1].min()), float(v[:, 1].max())])
    near = min(RES["readings"].items(), key=lambda kv: abs(kv[1][0] - 26.8) / 26.8 + abs(kv[1][1] - 10.3) / 10.3); RES["nearest_to_referee"] = dict(reading=near[0], per_nm=near[1])
    print("   the local-slope model: %.2f / %.2f; the eighth referee's image: 26.8 / 10.3; nearest reading here: '%s' (%.2f / %.2f)" % (sl[0], sl[1], near[0], near[1][0], near[1][1]))
    # ---- 2. the mark cut into fine lines ----
    cpx, cpy, cinp = cut_points(dx_, dy_); I0 = cut_image(np.zeros(cpx.shape), cinp); CTHR = float(np.interp(17.0 + 8.5, XC, I0)); nprint = int((np.diff(np.sign(I0 - CTHR)) != 0).sum() // 2); assert not np.any(I0 == CTHR)
    b = np.zeros(len(XC));
    for s_x, s_y in zip(dx_[:6], dy_[:6]):
        A = sum(CAMP[j] * np.exp(2j * np.pi * k * XC / PC) for j, k in enumerate(KS) if (s_x + k * DCS) ** 2 + s_y ** 2 <= 1.0); b += abs(A) ** 2
    cp6 = cut_points(dx_[:6], dy_[:6]); t1 = np.abs(b / 6 - cut_image(np.zeros(cp6[0].shape), cp6[2])).max() < 1e-9
    tl = cut_read(cut_image(0.5 * CT.zern("tilt", cpx, cpy), cinp), CTHR) - cut_read(I0, CTHR); cut = [per(cut_read(cut_image(Z(k)(cpx, cpy), cinp), CTHR) - cut_read(I0, CTHR)) for k in ("coma", "trefoil")]
    ln = [abs(float(np.mean(-(np.sign(dx_) * (CT.zern(k, dx_, dy_) - CT.zern(k, dx_ - np.sign(dx_) * DFINE, dy_))))) / (DFINE * NA)) for k in ("coma", "trefoil")]; pl = [per(slot(dx_, dy_, Z(k), 675.0, 1350.0)) for k in ("coma", "trefoil")]
    t = bool(t1) and nprint == NL and abs(tl + 4) < 0.02; ok &= t; RES["cut_mark"] = dict(lines_printed=nprint, per_nm=[round(cut[0], 2), round(cut[1], 2)], device_lines=[round(ln[0], 2), round(ln[1], 2)], plain_mark=[round(pl[0], 2), round(pl[1], 2)])
    print("\n2. A MARK CUT INTO %d LINES OF 17 nm, read by the phase of the whole printed pattern. Checks: image against a brute-force sum, %d lines print, tilt %.3f nm per half nanometre -> %s" % (NL, nprint, tl, "PASS" if t else "FAIL"))
    print("   per nm of coma / trefoil: the cut mark %.2f / %.2f; the device lines %.2f / %.2f; a plain mark %.2f / %.2f" % (cut[0], cut[1], ln[0], ln[1], pl[0], pl[1]))
    # ---- 3. on the mirror maps ----
    lx, ly = d6x, d6y; lsg = np.sign(lx); lx2 = lx - lsg * DFINE; BM = PF.beams(54.0, 27.0, 0.18); I54, place54 = PF.placer(54.0, 27.0); THR = I54(PF.Hof(BM, [np.zeros(b_[0].shape) for b_ in BM]), 13.5, 0)
    qx, qy = CT.quad(0.18); qxs, qys = qx[::8], qy[::8]; ORD, DC = ED.ORD, ED.DC
    def mpts(sx_, sy_): px = sx_[:, None] + ORD[None, :] * DC; py = np.repeat(sy_[:, None], len(ORD), 1); return px, py, px ** 2 + py ** 2 <= 1.0
    MK = dict(dip=mpts(dx_, dy_), quad=mpts(qxs, qys)); A675 = ED.amp(675.0); XE, EE = ED.edges_setup(675.0); MTHR = {k: float(ED.image(np.zeros(v_[0].shape), v_[2], A675, EE)[len(ED.XG) // 2]) for k, v_ in MK.items()}
    MAP = []
    for m, p in enumerate(PHI):
        u = pm @ rotm(p).T; px, py = sg * u[:, 1], u[:, 0]; B = basis(px, py); row = []
        for i in range(6):
            c = np.linalg.lstsq(B, geo[m][1][i], rcond=None)[0]
            row.append(dict(l1=basis(lx, ly) @ c, l2=basis(lx2, ly) @ c, pat=[basis(b_[0].ravel(), b_[1].ravel()) @ c for b_ in BM], mk={k: basis(v_[0][v_[2]], v_[1][v_[2]]) @ c for k, v_ in MK.items()}, cut=basis(cpx[cinp], cpy[cinp]) @ c))
        MAP.append(row)
    def run(beta, n, seed=21, fmax=1.25, fminfac=8.0):
        rs = np.random.default_rng(seed); O = {k: np.zeros((n, 9)) for k in ("L", "C", "Mdip", "Mquad", "Scut")}
        for t_ in range(n):
            wl = np.zeros((9, 2, len(lx))); wp = [np.zeros((9,) + b_[0].shape) for b_ in BM]; wm = {k: np.zeros((9, int(v_[2].sum()))) for k, v_ in MK.items()}; wc = np.zeros((9, int(cinp.sum())))
            for i in range(6):
                f = np.exp(rs.uniform(math.log(1 / (fminfac * rap[i])), math.log(fmax / rad[i]), 300)); an = rs.uniform(0, 2 * math.pi, 300); am = f ** ((2 - beta) / 2) * rs.normal(size=300); ph = rs.uniform(0, 2 * math.pi, 300)
                kx, ky = 2 * math.pi * f * np.cos(an), 2 * math.pi * f * np.sin(an)
                ev = lambda h: np.cos(np.outer(h[:, 0], kx) + np.outer(h[:, 1], ky) + ph) @ am
                w = ev(allh[i]); co = Pinv[i] @ w; res = w - Ap[i] @ co; sc = 0.08 / math.sqrt((res ** 2).mean())
                def W(h): return sc * (ev(h) - np.stack([np.ones(len(h)), h[:, 0] - cen[i][0], h[:, 1] - cen[i][1], ((h - cen[i]) ** 2).sum(1)], 1) @ co)
                for m in range(9):
                    d = MAP[m][i]; wl[m, 0] += W(d["l1"]); wl[m, 1] += W(d["l2"]); wc[m] += W(d["cut"])
                    for z in range(4): wp[z][m] += W(d["pat"][z]).reshape(BM[z][0].shape)
                    for k in MK: wm[k][m] += W(d["mk"][k])
            for m in range(9):
                O["L"][t_, m] = -np.mean(lsg * (wl[m, 0] - wl[m, 1])) / (DFINE * NA); O["C"][t_, m] = place54(PF.Hof(BM, [wp[z][m] for z in range(4)]), THR)[0]
                for k, v_ in MK.items():
                    Wsn = np.zeros(v_[0].shape); Wsn[v_[2]] = wm[k][m]; O["M" + k][t_, m] = ED.centre(ED.image(Wsn, v_[2], A675, EE), MTHR[k])
                Wsn = np.zeros(cpx.shape); Wsn[cinp] = wc[m]; O["Scut"][t_, m] = cut_read(cut_image(Wsn, cinp), CTHR) - cut_read(I0, CTHR)
        return O
    sd = lambda v_: float(np.sqrt(np.mean(np.array(v_) ** 2)))
    def lin(e): return np.array([np.polyval(np.polyfit(XS, r, 1), XS) for r in e])
    def ends(e): return np.array([r[0] + (r[-1] - r[0]) * (XS - XS[0]) / (XS[-1] - XS[0]) for r in e])
    P17 = json.load(open(HERE + '/profile17.results.json'))
    print("\n3. ON THE MIRROR MAPS, nine points (nm, 1 sigma; 3 sigma in brackets)")
    for key, beta, n in (("f2", 2.0, 40), ("f3", 3.0, 30)):
        O = run(beta, n); d = O["L"] - O["C"]; mk = O["Mdip"] - O["Mquad"]; R = dict(n=n)
        t = abs(sd(d - lin(d)) / P17[key]["marks"]["device_pair"] - 1) < 0.1 and abs(sd(mk - lin(mk)) / P17[key]["marks"]["mark_pair"] - 1) < 0.1; ok &= t
        R["ideal"] = round(sd(d - lin(d)), 4); R["from_marks_nine"] = round(sd(d - lin(mk)), 4); R["from_marks_ends"] = round(sd(d - ends(mk)), 4); R["bias_marks_to_device"] = round(sd(lin(d - mk)), 4)
        R["lines_minus_plain_mark"] = dict(raw=round(sd(O["L"] - O["Mdip"]), 4), lin=round(sd((O["L"] - O["Mdip"]) - lin(O["L"] - O["Mdip"])), 4)); R["lines_minus_cut_mark"] = dict(raw=round(sd(O["L"] - O["Scut"]), 4), lin=round(sd((O["L"] - O["Scut"]) - lin(O["L"] - O["Scut"])), 4))
        R["contacts_minus_plain_mark"] = dict(raw=round(sd(O["C"] - O["Mquad"]), 4), lin=round(sd((O["C"] - O["Mquad"]) - lin(O["C"] - O["Mquad"])), 4))
        print("   spectrum 1/f^%d, %d machines. Check against profile17.py (same machines): device pair %.3f (%.3f), mark pair %.3f (%.3f) -> %s" % (beta, n, sd(d - lin(d)), P17[key]["marks"]["device_pair"], sd(mk - lin(mk)), P17[key]["marks"]["mark_pair"], "PASS" if t else "FAIL"))
        print("      lines against contacts, offset and rotation fitted to the device patterns themselves: %.3f (%.2f); taken from plain marks at nine points: %.3f (%.2f); from marks at the two ends only: %.3f (%.2f)" % (R["ideal"], 3 * R["ideal"], R["from_marks_nine"], 3 * R["from_marks_nine"], R["from_marks_ends"], 3 * R["from_marks_ends"]))
        print("      the offset and rotation that marks get wrong (fixed; to be calibrated once): %.3f (%.2f)" % (R["bias_marks_to_device"], 3 * R["bias_marks_to_device"]))
        print("      the lines against their own mark: plain %.3f as it stands, %.3f after offset and rotation; cut into fine lines %.3f and %.3f. Contacts against a plain mark: %.3f and %.3f" % (R["lines_minus_plain_mark"]["raw"], R["lines_minus_plain_mark"]["lin"], R["lines_minus_cut_mark"]["raw"], R["lines_minus_cut_mark"]["lin"], R["contacts_minus_plain_mark"]["raw"], R["contacts_minus_plain_mark"]["lin"]))
        RES[key] = R; print("      (%.0f s so far)" % (time.time() - t0), flush=True)
    RES["validation_ok"] = bool(ok); RES["script_sha256"] = hashlib.sha256(open(__file__, 'rb').read()).hexdigest(); json.dump(RES, open(HERE + '/marks17.results.json', 'w'), indent=1, sort_keys=True)
    print("\nvalidation: %s   (%.0f s)" % ("ALL PASS" if ok else "FAIL", time.time() - t0)); sys.exit(0 if ok else 1)
