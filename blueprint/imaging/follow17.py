#!/usr/bin/env python3
"""Chapter 2, chain 9 run 1 (ledger E50): CAN A MARK BE DESIGNED TO MOVE AS THE DEVICE DOES?

The tenth referee showed that the pair of layers had been placed from the device patterns, where a machine places a layer from marks,
and marks sit 1.23-1.50 nm from the device (E41). The obvious remedy is a mark built out of the device's own fine lines. marks17.py
tried one (20 lines of 17 nm in a dark surround) and found it worse than a plain mark. This script asks whether ANY mark that an
optical sensor can read - one that sees only the coarse period, not the 34 nm lines - can follow the lines, by imaging five designs
under the lines' two poles with the same thin-mask model and reading each one two ways:
   coarse : the position of the printed pattern's fundamental at the mark's own period (what an alignment or overlay sensor reads);
   fine   : the position of its harmonic at the 34 nm pitch (what only an instrument that resolves the lines reads).
Designs, all of period 1360 nm:  plain   a clear slot 680 nm wide;
                                 cut     20 lines of 17 nm, dark around them (marks17.py's);
                                 grey    the same 20 lines, the surround filled to the lines' own mean transmission (no coarse light);
                                 width   40 lines, none missing, widths swinging 17 +- 3 nm over the period;
                                 step    40 lines, one half displaced +4.25 nm and the other -4.25 nm.
The argument tested: the coarse reading is carried by the side-bands of each beam, so it moves with the SLOPE of the wavefront at
the beams (a group delay), while the lines move with the DIFFERENCE of the wavefront between the two beams (a phase delay). If that is
right, every coarse reading sits near the slope figure of marks17.py and far from the lines, and every fine reading sits on the lines.
Checks: tilt moves every reading alike; the cut mark reproduces marks17.py's stored figure; the device grating's fine reading
reproduces the lines' own figure; the image against a brute-force sum. Run: python3 follow17.py (seconds). Writes follow17.results.json."""
import sys, os, math, json, hashlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); D17 = HERE + '/direct17.py'; sys.path.insert(0, HERE)
import contact17 as CT
NA, LAM, PC, PITCH = 0.25, 13.5, 1360.0, 34.0; NF = int(PC / PITCH); DCS = LAM / (PC * NA); KS = np.arange(-60, 61); DX = 0.25
XM = (np.arange(int(PC / DX)) + 0.5) * DX - PC / 2                                    # mask samples, cell centres; every edge below falls on a cell boundary
XC = np.arange(-PC / 2, PC / 2, 0.5) + 0.2                                             # image samples, off the edges
def lines(x, shift=0.0, width=17.0): return (np.mod(x - shift - (PITCH - width) / 2, PITCH) < width).astype(float)     # clear lines centred on 17 nm + n 34 nm
def design(name):
    blk = np.abs(XM) < 340.0
    if name == "device": return lines(XM)
    if name == "plain": return blk.astype(float)
    if name == "cut": return lines(XM) * blk
    if name == "grey": return np.where(blk, lines(XM), 0.5)
    if name == "width":
        t = np.zeros(len(XM))
        for j in range(-NF // 2, NF // 2):
            c = 17.0 + PITCH * j; w = 17.0 + 3.0 * math.cos(2 * math.pi * c / PC); w = round(w / (2 * DX)) * 2 * DX; t[np.abs(XM - c) < w / 2] = 1.0
        return t
    if name == "step": return np.where(XM < 0, lines(XM, -4.25), lines(XM, 4.25)) * (np.abs(np.abs(XM) - 0.0) >= 0)
    raise KeyError(name)
def coeff(t): return np.array([np.mean(t * np.exp(-2j * np.pi * k * XM / PC)) for k in KS])
EC = np.exp(2j * np.pi * np.outer(KS, XC) / PC)
def image(c, sx, sy, Wf=None):
    px = sx[:, None] + KS[None, :] * DCS; py = np.repeat(sy[:, None], len(KS), 1); inp = px ** 2 + py ** 2 <= 1.0
    ph = np.exp(2j * np.pi * Wf(px, py) / LAM) if Wf is not None else 1.0
    return (np.abs(np.where(inp, c * ph, 0) @ EC) ** 2).mean(0)
def read(I, thr, h=1):
    """Position (nm) of harmonic h of the printed pattern (image above thr) of period PC: h = 1 the mark as a whole, h = 40 its 34 nm lines."""
    s = I - thr; s2 = np.append(s, s[0]); x2 = np.append(XC, XC[0] + PC); k = np.where(s2[:-1] * s2[1:] < 0)[0]
    xc = x2[k] - s2[k] * 0.5 / (s2[k + 1] - s2[k]); up = s2[k + 1] > 0
    z = np.sum(np.where(up, -1.0, 1.0) * np.exp(2j * np.pi * h * xc / PC)); return float(np.angle(z) * PC / (2 * np.pi * h)), abs(z), len(k) // 2
def wrap(d, h): p = PC / h; return (d + p / 2) % p - p / 2
if __name__ == "__main__":
    RES = {}; ok = True
    _src = open(D17).read(); ns = {'__file__': D17, '__name__': 'direct17_setup'}; exec(compile(_src[:_src.index("\nR={}")], D17, 'exec'), ns)
    SX, SY = ns["sx"], ns["sy"]; p12 = np.where(SX > 0)[0][::12]; sx = np.concatenate([SX[p12], -SX[p12]]); sy = np.concatenate([SY[p12], SY[p12]])
    M17 = json.load(open(HERE + '/marks17.results.json')); Z = lambda kind, amp=0.05: (lambda x, y: amp * CT.zern(kind, x, y)); AMP = 0.05
    NAMES = ("plain", "cut", "grey", "width", "step"); C = {n: coeff(design(n)) for n in NAMES + ("device",)}
    I0 = {n: image(C[n], sx, sy) for n in C}; THR = float(np.interp(17.0 + 8.5, XC, I0["device"]))                    # the level at the nominal edge of a dense line
    # check: the image against a brute-force sum over the first six source points, for the grey mark
    b = np.zeros(len(XC))
    for s_x, s_y in zip(sx[:6], sy[:6]):
        A = sum(C["grey"][j] * np.exp(2j * np.pi * k * XC / PC) for j, k in enumerate(KS) if (s_x + k * DCS) ** 2 + s_y ** 2 <= 1.0); b += abs(A) ** 2
    t1 = bool(np.abs(b / 6 - image(C["grey"], sx[:6], sy[:6])).max() < 1e-9); ok &= t1
    def shift(n, Wf, h): return wrap(read(image(C[n], sx, sy, Wf), THR, h)[0] - read(I0[n], THR, h)[0], h)
    # the lines themselves, two ways: the printed device grating's fine harmonic, and the two-beam formula of marks17.py
    dev = [abs(shift("device", Z(k), NF)) / AMP for k in ("coma", "trefoil")]; DF = LAM / (PITCH * NA); sg = np.sign(sx)
    two = [abs(float(np.mean(-(sg * (CT.zern(k, sx, sy) - CT.zern(k, sx - sg * DF, sy))))) / (DF * NA)) for k in ("coma", "trefoil")]
    ins = (sx - sg * DF) ** 2 + sy ** 2 <= 1.0                                         # source points whose first order passes the pupil: the only ones that form lines
    twoi = [abs(float(np.mean(-(sg * (CT.zern(k, sx, sy) - CT.zern(k, sx - sg * DF, sy)))[ins])) / (DF * NA)) for k in ("coma", "trefoil")]
    slope = M17["slope_model"]; t2 = abs(dev[0] - twoi[0]) < 0.03 and abs(dev[1] - twoi[1]) < 0.03 and abs(two[0] - M17["cut_mark"]["device_lines"][0]) < 0.02 and abs(two[1] - M17["cut_mark"]["device_lines"][1]) < 0.02; ok &= bool(t2)
    RES["two_beam_inside_pupil_only"] = [round(v, 2) for v in twoi]; RES["source_points_clipped_percent"] = round(100 * (1 - float(ins.mean())), 1)
    print("THE LINES THEMSELVES, nm per nm of coma / of trefoil: printed grating read at its own pitch %.2f / %.2f; two-beam formula over the source points whose first order passes the pupil %.2f / %.2f -> %s" % (*dev, *twoi, "PASS" if t2 else "FAIL"))
    print("   (a catch: the two-beam formula as marks17.py and pair17.py use it counts every source point, %.1f%% of which here send their first order outside the pupil and form no lines: %.2f / %.2f, marks17.py's own %.2f / %.2f. The difference is %.2f nm per nm of coma and %.2f per nm of trefoil.)" % (RES["source_points_clipped_percent"], *two, *M17["cut_mark"]["device_lines"], abs(two[0] - twoi[0]), abs(two[1] - twoi[1])))
    print("the slope figure (how far the envelope of a pattern moves; marks17.py): %.2f / %.2f.  Image against a brute-force sum -> %s\n" % (*slope, "PASS" if t1 else "FAIL"))
    RES["device_lines"] = [round(v, 2) for v in dev]; RES["two_beam"] = [round(v, 2) for v in two]; RES["slope_model"] = slope; RES["designs"] = {}
    print("%-7s %-9s %-22s %-22s %-26s %s" % ("design", "printed", "coarse reading, nm/nm", "fine reading, nm/nm", "coarse minus lines, nm/nm", "tilt (coarse, fine) per 0.5 nm"))
    for n in NAMES:
        r0 = read(I0[n], THR, 1); f0 = read(I0[n], THR, NF); fine_ok = n != "plain" and f0[1] > 2.0
        co = [abs(shift(n, Z(k), 1)) / AMP for k in ("coma", "trefoil")]; fi = [abs(shift(n, Z(k), NF)) / AMP for k in ("coma", "trefoil")] if fine_ok else [float("nan")] * 2
        sco = [shift(n, Z(k), 1) / AMP for k in ("coma", "trefoil")]; sdev = [shift("device", Z(k), NF) / AMP for k in ("coma", "trefoil")]
        tl = shift(n, lambda x, y: 0.5 * CT.zern("tilt", x, y), 1); tf = shift(n, lambda x, y: 0.5 * CT.zern("tilt", x, y), NF) if fine_ok else float("nan")
        t = abs(tl + 4) < 0.03 and (not fine_ok or abs(tf + 4) < 0.03); ok &= bool(t)
        off = [abs(sco[i] - sdev[i]) for i in (0, 1)]
        RES["designs"][n] = dict(printed_features=r0[2], coarse_per_nm=[round(v, 2) for v in co], fine_per_nm=[round(v, 2) for v in fi] if fine_ok else None, coarse_minus_lines=[round(v, 2) for v in off], tilt=[round(tl, 3), round(tf, 3) if fine_ok else None], strength=round(r0[1], 1))
        print("%-7s %-9d %6.2f / %-13.2f %-22s %6.2f / %-17.2f %.3f, %s  %s" % (n, r0[2], co[0], co[1], ("%6.2f / %.2f" % (fi[0], fi[1])) if fine_ok else "   (no fine lines)", off[0], off[1], tl, ("%.3f" % tf) if fine_ok else "-", "PASS" if t else "FAIL"))
    D = RES["designs"]
    t3 = abs(D["cut"]["coarse_per_nm"][0] / M17["cut_mark"]["per_nm"][0] - 1) < 0.05 and abs(D["cut"]["coarse_per_nm"][1] / M17["cut_mark"]["per_nm"][1] - 1) < 0.05; ok &= bool(t3)
    print("\ncheck: the cut mark here %.2f / %.2f against marks17.py's own %.2f / %.2f -> %s" % (*D["cut"]["coarse_per_nm"], *M17["cut_mark"]["per_nm"], "PASS" if t3 else "FAIL"))
    seg = ("cut", "grey", "width", "step")
    RES["least_coarse_minus_lines"] = [min(D[n]["coarse_minus_lines"][i] for n in NAMES) for i in (0, 1)]; RES["best_design"] = [min(NAMES, key=lambda n: D[n]["coarse_minus_lines"][i]) for i in (0, 1)]
    RES["fine_follows"] = bool(all(abs(D[n]["fine_per_nm"][i] - dev[i]) <= max(0.35, 0.25 * dev[i]) for n in ("grey", "width", "step") for i in (0, 1)))
    RES["no_coarse_reading_follows"] = bool(all(D[n]["coarse_minus_lines"][0] > 5 * dev[0] for n in NAMES))
    RES["segmented_no_better_than_plain"] = bool(min(D[n]["coarse_minus_lines"][0] for n in seg) >= 0.9 * D["plain"]["coarse_minus_lines"][0])
    print("the fine reading of the grey, width and step marks follows the lines (coma within 0.35 nm/nm, trefoil within a quarter): %s" % RES["fine_follows"])
    print("no coarse reading follows the lines (each is more than five times the lines' own movement away, per nm of coma): %s; the nearest is '%s' at %.2f nm per nm of coma, '%s' at %.2f per nm of trefoil" % (RES["no_coarse_reading_follows"], RES["best_design"][0], RES["least_coarse_minus_lines"][0], RES["best_design"][1], RES["least_coarse_minus_lines"][1]))
    RES["validation_ok"] = bool(ok); RES["script_sha256"] = hashlib.sha256(open(__file__, 'rb').read()).hexdigest(); json.dump(RES, open(HERE + '/follow17.results.json', 'w'), indent=1, sort_keys=True)
    print("\nvalidation: %s" % ("ALL PASS" if ok else "FAIL")); sys.exit(0 if ok else 1)
