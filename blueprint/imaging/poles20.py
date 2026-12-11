#!/usr/bin/env python3
"""Chapter 2, chain 10 run 1 (ledger E59): THE IMAGE WITH POLES THAT FILL A FIFTH OF THE PUPIL.

The eleventh referee pass showed that the light budget counted the illuminator's 66% twice: the makers report an illuminator that
changes setting without loss only down to a pupil fill of 20% (ledger U24, U32), and the design's poles fill 13%. This script asks
what the image costs if the poles are enlarged to 20%, with the models on file and none of them edited:

 LINES (17 nm, two poles; margin17.py's routine: rigorous mask, both polarisations, the traced design's own wavefront at five field
   heights, random lens errors of 0.21 nm, flare 5%, resist blur 3 nm, jitter 0.2 nm; 100 trials):
     - the rectangular poles of version 1.6;
     - a 'leaf': every source point from which BOTH beams that form the image pass the pupil (the overlap of the pupil with itself
       shifted by one diffraction order), out to 0.98 of the pupil's radius. It fills a fifth of the pupil;
     - the same leaf cut down to the present fill, and the rectangle enlarged to a fifth, for comparison.
   For each: steepness in focus, the range of focus over which it stays above 2.0, and how far the pattern moves per nanometre of
   coma, of trefoil, and of a mixed lens error (33 terms, equal weights).
 CONTACTS (54 nm pitch, four round poles on the diagonals; contact17.py's thin-mask image): radius 0.18 as in version 1.6 and the
   radius that fills a fifth.

CHECKS, printed first; nothing may quote this script unless every line says PASS:
 1 the rectangular poles reproduce the focus range version 1.6 states (140 nm at the fifth percentile) and contact17.py's figures
   for coma and trefoil;
 2 an INDEPENDENT answer for the new source: the loss of contrast with focus from a scalar two-beam sum over the source points
   (no mask model, no polarisation, no Zernike code) against the full routine, for both sources at 50 and 100 nm;
 3 every source point of the leaf has both beams inside the pupil;
 4 the contacts at radius 0.18 reproduce contact17.results.json.
NOT IN THE MODEL: the mask solver takes the angle of incidence along the pattern's repeat direction only, so what a source point
far off that axis (the leaf reaches 0.58 of the pupil's radius) does at the mask is not followed; the contacts' mask is thin.
Run: python3 poles20.py (under a minute). Writes poles20.results.json."""
import sys, os, math, json, hashlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, HERE + '/../optics')
import margin17 as M, system as SY, contact17 as CT
N = 81; G = np.linspace(-1, 1, N); X, Y = np.meshgrid(G, G); RR = np.hypot(X, Y); D = M.LAM / (M.P * M.NA); C0 = D / 2; TOT = int((RR <= 1).sum())
def leaf(fill=None):
    """Source points with both image-forming beams inside the pupil, nearest the symmetric position first; all of them if fill is None."""
    ok = (RR <= 0.98) & (np.hypot(np.abs(X) - D, Y) <= 1.0); idx = np.argwhere(ok); key = np.abs(np.abs(X[ok]) - C0) + 1e-3 * np.abs(Y[ok]); order = np.argsort(key, kind='stable')
    k = len(order) if fill is None else min(int(round(fill * TOT)), len(order)); sel = idx[order[:k]]; return X[sel[:, 0], sel[:, 1]], Y[sel[:, 0], sel[:, 1]], k / TOT
def per_nm(sx, sy, kind):
    sg = np.sign(sx); return abs(float(np.mean(sg * (CT.zern(kind, sx, sy) - CT.zern(kind, sx - sg * D, sy)))) / (D * M.NA))
def thin(sx, sy, dz):
    """Independent: contrast left at a focus error dz, as a share of the contrast in focus, from the two beams' path difference alone."""
    sg = np.sign(sx); x1 = sx - sg * D; ph = 2 * math.pi / M.LAM * dz * (np.sqrt(1 - M.NA ** 2 * (x1 ** 2 + sy ** 2)) - np.sqrt(1 - M.NA ** 2 * (sx ** 2 + sy ** 2))); return float(abs(np.mean(np.exp(1j * ph))))
def lines(sx, sy, fill, d5):
    S = M.basis(SY.setup(M.HP, M.NA, M.ANG, (sx, sy))); b, w = M.case(S, d5, flare=0.05, blur=3.0, jitter=0.2, trials=100, seed=9); bl, wl = M.case(S, d5, rms=0.28, flare=0.05, blur=3.0, jitter=0.2, trials=40)
    rng = np.random.default_rng(7); z = np.zeros(M.NZ); base = M.nils(S, z, [0.0], flare=0.05, blur=3.0)[0]; sh = []
    for v in rng.normal(size=(400, 33)):
        r = np.zeros(M.NZ); r[M.RAND] = v / np.sqrt((v ** 2).sum()) * 0.1; sh.append(M.nils(S, r, [0.0], flare=0.05, blur=3.0)[0][1] - base[1])
    f0 = M.nils(S, z, [0.0], flare=0.0, blur=0.0)[0][0]; full = {dz: float(M.nils(S, z, [dz], flare=0.0, blur=0.0)[0][0] / f0) for dz in (50.0, 100.0)}
    return dict(fill_percent=round(100 * fill, 1), points=int(len(sx)), both_beams_share=round(float((S["inp"] | S["inm"]).mean()), 4), reach_across=round(float(np.abs(sy).max()), 2), reach_from_centre=round(float(np.abs(np.abs(sx) - C0).max()), 3),
                in_focus=round(float(b), 2), range_mean=round(float(w[2.0][0])), range_p5=round(float(w[2.0][1])), range_worst=round(float(w[2.0][2])), range_p5_at_limit=round(float(wl[2.0][1])),
                coma=round(per_nm(sx, sy, "coma"), 3), trefoil=round(per_nm(sx, sy, "trefoil"), 3), mixed=round(float(np.std(sh) / 0.1), 2),
                focus_check={("%d" % dz): dict(full=round(full[dz], 4), two_beam=round(thin(sx, sy, dz), 4)) for dz in (50.0, 100.0)})
def contacts(R):
    x, y = CT.quad(R); H0 = CT.harmonics(x, y); a = CT.nils(H0); b = CT.nils(CT.harmonics(x, y, dz=46.0), blur=3.0, flare=0.05); c = CT.nils(CT.harmonics(x, y, dz=70.0), blur=3.0, flare=0.05); thr = CT.image(H0)(CT.CD / 2, 0)
    pc = [abs(CT.place(CT.harmonics(x, y, Wf=lambda u, v, kk=kk: 0.05 * CT.zern(kk, u, v)), thr)[0]) / 0.05 for kk in ("coma", "trefoil")]
    return dict(radius=round(R, 4), fill_percent=round(400 * R * R, 1), in_focus=[round(v, 2) for v in a], allowances_46nm=[round(v, 2) for v in b], allowances_70nm=[round(v, 2) for v in c], coma=round(pc[0], 3), trefoil=round(pc[1], 3))
def build():
    d5 = []
    for y0 in (118.0, 119.0, 120.0, 121.0, 122.0):
        c, _, _, _, _ = SY.traced(y0); c = c.copy(); c[:3] = 0; d5.append(c)
    rx, ry, rf = M.poles(81); lx, ly, lf = leaf(); kx, ky, kf = leaf(rf); bx, by, bf = M.poles(81, wx=0.18, wy=0.50)
    R = dict(order_separation=round(D, 4), lines={"rect13": lines(rx, ry, rf, d5), "leaf20": lines(lx, ly, lf, d5), "leaf13": lines(kx, ky, kf, d5), "rect20": lines(bx, by, bf, d5)})
    R20 = math.sqrt(0.20 / 4); R["contacts"] = {"r018": contacts(0.18), "r0224": contacts(R20)}
    C17 = json.load(open(HERE + '/contact17.results.json')); ok = True; L = R["lines"]; ck = {}
    t = L["rect13"]["range_p5"] == 140 and abs(L["rect13"]["coma"] - C17["per_nm"]["coma"]["lines"]) < 2e-3 and abs(L["rect13"]["trefoil"] - C17["per_nm"]["trefoil"]["lines"]) < 2e-3; ok &= t; ck["1"] = bool(t)
    print("check 1: the rectangular poles of version 1.6 give a focus range of %d nm at the fifth percentile (version 1.6 states 140) and move %.3f / %.3f nm per nm of coma / trefoil (contact17.py: %.3f / %.3f) -> %s"
          % (L["rect13"]["range_p5"], L["rect13"]["coma"], L["rect13"]["trefoil"], C17["per_nm"]["coma"]["lines"], C17["per_nm"]["trefoil"]["lines"], "PASS" if t else "FAIL"))
    worst = max(abs(v["full"] / v["two_beam"] - 1) for k in ("rect13", "leaf20") for v in L[k]["focus_check"].values()); t = worst < 0.015; ok &= t; ck["2"] = bool(t); R["focus_check_worst_percent"] = round(100 * worst, 2)
    print("check 2: contrast left at 50 and 100 nm of focus error, full routine against a scalar two-beam sum, both sources: largest difference %.2f%% (allowed 1.5%%) -> %s" % (100 * worst, "PASS" if t else "FAIL"))
    t = L["leaf20"]["both_beams_share"] == 1.0 and L["leaf13"]["both_beams_share"] == 1.0 and L["rect20"]["both_beams_share"] < 0.95; ok &= t; ck["3"] = bool(t)
    print("check 3: every source point of the leaf has both beams inside the pupil (share %.4f; the rectangle enlarged to a fifth: %.4f) -> %s" % (L["leaf20"]["both_beams_share"], L["rect20"]["both_beams_share"], "PASS" if t else "FAIL"))
    c0 = C17["settings"]["four poles on the diagonals, radius 0.18"]; c1 = R["contacts"]["r018"]; t = c1["in_focus"] == c0["in_focus"] and c1["allowances_70nm"] == c0["allowances_70nm"] and abs(c1["coma"] - C17["per_nm"]["coma"]["contacts_four_poles"]) < 2e-3; ok &= t; ck["4"] = bool(t)
    print("check 4: the contacts at radius 0.18 reproduce contact17.results.json (%.2f in focus, %.2f with every allowance at 70 nm, coma %.3f) -> %s" % (c1["in_focus"][0], c1["allowances_70nm"][0], c1["coma"], "PASS" if t else "FAIL"))
    R["checks"] = ck; R["validation_ok"] = bool(ok); return R
def table(R):
    L, C = R["lines"], R["contacts"]; names = (("rect13", "Rectangular poles, as in version 1.6"), ("leaf20", "**Leaf-shaped poles filling a fifth (the position taken)**"), ("leaf13", "The leaf cut down to the present fill"), ("rect20", "The rectangle enlarged to a fifth"))
    out = ["| Lines 17 nm wide, two poles | Fill of the pupil | Source points with both beams in the pupil | Steepness in focus | Focus range above 2.0: mean / fifth percentile / worst (nm) | The same at the wavefront limit, fifth percentile (nm) | Pattern moves, per nm of coma / trefoil / mixed lens error (nm) |", "|---|---|---|---|---|---|---|"]
    for k, n in names:
        v = L[k]; out.append("| %s | %.1f%% | %.1f%% | %.2f | %d / %d / %d | %d | %.2f / %.2f / %.2f |" % (n, v["fill_percent"], 100 * v["both_beams_share"], v["in_focus"], v["range_mean"], v["range_p5"], v["range_worst"], v["range_p5_at_limit"], v["coma"], v["trefoil"], v["mixed"]))
    out += ["", "| Contacts at 54 nm pitch, four round poles | Fill of the pupil | Steepness in focus | With 5% flare, 3 nm blur and 46 nm of focus error | The same at 70 nm | Contacts move, per nm of coma / trefoil (nm) |", "|---|---|---|---|---|---|"]
    for k, n in (("r018", "Radius 0.18, as in version 1.6"), ("r0224", "**Radius 0.224 (the position taken)**")):
        v = C[k]; out.append("| %s | %.1f%% | %.2f | %.2f | %.2f | %.2f / %.2f |" % (n, v["fill_percent"], min(v["in_focus"]), min(v["allowances_46nm"]), min(v["allowances_70nm"]), v["coma"], v["trefoil"]))
    return "\n".join(out)
if __name__ == "__main__":
    R = build(); R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest(); json.dump(R, open(HERE + '/poles20.results.json', 'w'), indent=1, sort_keys=True)
    print(table(R)); print("\nvalidation: %s" % ("ALL PASS" if R["validation_ok"] else "FAIL")); sys.exit(0 if R["validation_ok"] else 1)
