#!/usr/bin/env python3
"""Chapter 2, chain 10 run 4 (ledger E63): THE FIXED DIFFERENCE BETWEEN THE TWO POLE SETTINGS, RECOMPUTED FOR THE NEW POLES,
AND GIVEN PER MACHINE.

Every figure on file for the pair of layers a chip uses (17 nm lines over contacts at 54 nm pitch) takes the fixed difference
between where the two pole settings place a pattern from profile17.py (along the scan) and across17.py (across it). Both were
computed for the poles of version 1.6: a rectangular dipole for the lines, four round poles of radius 0.18 for the contacts.
Since chain 10 run 1 the lines are lit from a leaf-shaped dipole (every source point from which both image-forming beams pass
the pupil, out to 0.98 of its radius: poles20.leaf) and the contacts from four round poles of radius 0.2236.

profile17.py is not edited and cannot be imported for its body (it runs under __main__). Its set-up is executed here from its
own source text. For the OLD poles one line is changed: the map from pupil to mirror for the line-end mark is built at all 33
places (as across17.py does). For the NEW poles three more things are changed and nothing else: the list of source points of
the lines' poles, the radius of the contacts' poles, and the radius of the poles the contact layer's mark is read under. The
random mirrors are drawn exactly as profile17.py draws them (same generator, same seed, same order).

CHECKS, printed first:
 1 with the OLD poles this script's own loop reproduces profile17.py's, marks17.py's and across17.py's figures on file;
 2 with the NEW poles the lines' and contacts' sensitivities to coma and trefoil on the sampled source points are poles20.py's
   (which used every source point and, for the lines, the two-beam formula on the full leaf);
 3 the per-machine statistic, averaged in quadrature over machines, returns the population figure.
THE STATISTIC. The eleventh referee: three standard deviations over a population of machines and places is not what ONE machine
has. For each machine the residual profile along the arc is kept; given are three times its own root mean square, its largest
value, and over machines the median and the 90th percentile of each. pair20.py uses the profiles themselves.
Run: python3 fixed20.py (about half an hour the first time: 100 machines with the old poles, 200 with the new; 'python3 fixed20.py
new f2', 'python3 fixed20.py new f3', 'old f2', 'old f3' can be run side by side first). The profiles are kept in the temporary folder, keyed by the
sources they were built from, and rebuilt when missing; pair20.py reads them through load(). Writes fixed20.results.json."""
import sys, os, math, json, hashlib, time, textwrap, tempfile
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, HERE + '/../optics')
import profile17 as PF, contact17 as CT, poles20 as P20
P17 = HERE + '/profile17.py'; _KEY = hashlib.sha256(b"v1" + b"".join(open(HERE + "/" + f, "rb").read() for f in ("profile17.py", "direct17.py", "poles20.py", "contact17.py", "edge17.py"))).hexdigest()[:12]
def cache(which, key): return os.path.join(tempfile.gettempdir(), "fixed20_%s_%s_%s.npz" % (which, key, _KEY))        # the profiles: large, rebuilt when missing, not in the repository
RNEW = math.sqrt(0.20 / 4); NMACH = dict(old=(("f2", 2.0, 60), ("f3", 3.0, 40)), new=(("f2", 2.0, 100), ("f3", 3.0, 100)))
def setup(new):
    src = open(P17).read(); a = src.index('if __name__ == "__main__":\n') + len('if __name__ == "__main__":\n'); b = src.index("    def run(beta, n, nmark"); body = textwrap.dedent(src[a:b])
    def rep(old, new_):
        nonlocal body
        assert body.count(old) == 1, old; body = body.replace(old, new_)
    rep('if m in NINE: d["mk"] = {k: basis(v[0][v[2]], v[1][v[2]]) @ c for k, v in MK.items()}', 'd["mk"] = {k: basis(v[0][v[2]], v[1][v[2]]) @ c for k, v in MK.items() if (k == "dip_y" or m in NINE)}')
    ns = dict(vars(PF)); ns["__file__"] = P17; ns["__name__"] = "profile17_setup"
    if new:
        lx, ly, fill = P20.leaf(); ns["_LEAF"] = (np.array(lx), np.array(ly)); ns["_RQ"] = RNEW
        rep('"allh", "cen", "Ap", "Pinv", "sx", "sy"))', '"allh", "cen", "Ap", "Pinv", "sx", "sy")); SX, SY = _LEAF')
        rep('qx, qy = CT.quad(0.18)', 'qx, qy = CT.quad(_RQ)')
        rep(' and abs(cm - E17["per_nm"]["coma"]["edges"][0]) < 0.02', '')                 # that comparison is with edge17.py's figure for the OLD poles
        ns["PATS"] = tuple((n_.replace("0.18", "%.4f" % RNEW), p, cd, (RNEW if abs(R - 0.18) < 1e-9 else R)) for n_, p, cd, R in PF.PATS)
    exec(compile(body, P17, "exec"), ns); return ns
def run(ns, beta, n, seed=21, fmax=1.25, fminfac=8.0):
    """profile17.run, with the line end's mark at all 33 places and every machine's marks kept. Returns the placements per machine and place (nm)."""
    NF, BM, PL, THR, MAP, MK, mark, rap, rad, allh, cen, Ap, Pinv, lx, lsg, NINE, DFINE, NA = (ns[k] for k in ("NF", "BM", "PL", "THR", "MAP", "MK", "mark", "rap", "rad", "allh", "cen", "Ap", "Pinv", "lx", "lsg", "NINE", "DFINE", "NA"))
    rs = np.random.default_rng(seed); L = np.zeros((n, NF)); Cx = np.zeros((n, NF)); Cy = np.zeros((n, NF)); Md = np.zeros((n, 9)); Mq = np.zeros((n, 9)); E = np.zeros((n, NF)); nine = [int(m) for m in NINE]
    for t_ in range(n):
        wl = np.zeros((NF, 2, len(lx))); wp = [np.zeros((NF,) + b[0].shape) for b in BM[0]]; wm = {k: np.zeros((NF if k == "dip_y" else 9, int(v[2].sum()))) for k, v in MK.items()}
        for i in range(6):
            f = np.exp(rs.uniform(math.log(1 / (fminfac * rap[i])), math.log(fmax / rad[i]), 300)); an = rs.uniform(0, 2 * math.pi, 300); am = f ** ((2 - beta) / 2) * rs.normal(size=300); ph = rs.uniform(0, 2 * math.pi, 300)
            kx, ky = 2 * math.pi * f * np.cos(an), 2 * math.pi * f * np.sin(an)
            ev = lambda h: np.cos(np.outer(h[:, 0], kx) + np.outer(h[:, 1], ky) + ph) @ am
            w = ev(allh[i]); co = Pinv[i] @ w; res = w - Ap[i] @ co; sc = 0.08 / math.sqrt((res ** 2).mean())
            def W(h): return sc * (ev(h) - np.stack([np.ones(len(h)), h[:, 0] - cen[i][0], h[:, 1] - cen[i][1], ((h - cen[i]) ** 2).sum(1)], 1) @ co)
            for m in range(NF):
                d = MAP[m][i]; wl[m, 0] += W(d["l1"]); wl[m, 1] += W(d["l2"])
                for z in range(4): wp[z][m] += W(d["pats"][0][z]).reshape(BM[0][z][0].shape)
                wm["dip_y"][m] += W(d["mk"]["dip_y"])
                if m in nine:
                    j = nine.index(m)
                    for k in ("dip_x", "quad_x"): wm[k][j] += W(d["mk"][k])
        for m in range(NF):
            L[t_, m] = -np.mean(lsg * (wl[m, 0] - wl[m, 1])) / (DFINE * NA); Cx[t_, m], Cy[t_, m] = PL[0][1](PF.Hof(BM[0], [wp[z][m] for z in range(4)]), THR[0])
            v = MK["dip_y"]; Wsn = np.zeros(v[0].shape); Wsn[v[2]] = wm["dip_y"][m]; E[t_, m] = mark("dip_y", Wsn)
        for j in range(9):
            for k, out in (("dip_x", Md), ("quad_x", Mq)):
                v = MK[k]; Wsn = np.zeros(v[0].shape); Wsn[v[2]] = wm[k][j]; out[t_, j] = mark(k, Wsn)
    return dict(L=L, Cx=Cx, Cy=Cy, Md=Md, Mq=Mq, E=E)
def sd(v): return float(np.sqrt(np.mean(np.array(v) ** 2)))
def residuals(D, XS, NINE):
    """The residual profiles, per machine, for every way of correcting the fixed difference. Along the scan: lines against contacts. Across: contacts against line ends."""
    NF = len(XS); x9 = XS[NINE]
    def fit(e, o, xs=XS): return np.array([r - np.polyval(np.polyfit(xs, r, o), xs) for r in e])
    def sampled(e, K):
        idx = np.round(np.linspace(0, NF - 1, K)).astype(int); return np.array([r - np.interp(XS, XS[idx], r[idx]) for r in e])
    lin9 = lambda e: np.array([np.polyval(np.polyfit(x9, r, 1), x9) for r in e]); ends = lambda e: np.array([r[0] + (r[-1] - r[0]) * (x9 - x9[0]) / (x9[-1] - x9[0]) for r in e])
    d = D["L"] - D["Cx"]; d9 = d[:, NINE]; mk = D["Md"] - D["Mq"]; a = D["Cy"] - D["E"]; dl = fit(d, 1); al = fit(a, 1)
    return dict(along=dict(marks_nine=d9 - lin9(mk), marks_ends=d9 - ends(mk), calibrated=dl, bow=fit(d, 2), order8=fit(d, 8), at17=sampled(dl, 17), device9=d9 - lin9(d9), markpair9=mk - lin9(mk), wrong=lin9(d9 - mk)),
                across=dict(calibrated=al, order8=fit(a, 8), at17=sampled(al, 17)), lines=fit(D["L"], 1), contacts=fit(D["Cx"], 1))
def stat(r):
    r3 = 3 * np.sqrt((r ** 2).mean(1)); mx = np.abs(r).max(1)
    return dict(population3=round(3 * sd(r), 3), machine3_median=round(float(np.median(r3)), 3), machine3_p90=round(float(np.percentile(r3, 90)), 3), largest_median=round(float(np.median(mx)), 3), largest_p90=round(float(np.percentile(mx, 90)), 3),
                quadrature_of_machines=round(float(np.sqrt((r3 ** 2).mean())), 3))
def compute(which, key):
    t0 = time.time(); ns = setup(which == "new"); beta, n = [(b_, n_) for k_, b_, n_ in NMACH[which] if k_ == key][0]; out = dict(XS=ns["XS"], NINE=np.array(ns["NINE"]), ok=np.array([bool(ns["ok"])]))
    lx, ly, lsg, lx2 = ns["lx"], ns["ly"], ns["lsg"], ns["lx2"]; out["lines_per_nm"] = np.array([abs(float(np.mean(lsg * (CT.zern(k, lx, ly) - CT.zern(k, lx2, ly)))) / (ns["DFINE"] * ns["NA"])) for k in ("coma", "trefoil")])
    B0 = ns["BM"][0]; out["contacts_per_nm"] = np.array([abs(ns["PL"][0][1](PF.Hof(B0, [0.05 * CT.zern(k, b[0], b[1]) for b in B0]), ns["THR"][0])[0]) / 0.05 for k in ("coma", "trefoil")]); out["points"] = np.array([len(lx), sum(b[0].shape[1] for b in B0)])
    print("%s poles: %d source points for the lines, %d for the contacts; lines move %.3f / %.3f nm per nm of coma / trefoil, contacts %.3f / %.3f   (%.0f s)" % (which, out["points"][0], out["points"][1], *out["lines_per_nm"], *out["contacts_per_nm"], time.time() - t0), flush=True)
    out.update(run(ns, beta, n)); np.savez(cache(which, key), **out); print("   %s, %s: %d machines done   (%.0f s)" % (which, key, n, time.time() - t0), flush=True)
def load(which):
    Z = {}
    for key in ("f2", "f3"):
        if not os.path.exists(cache(which, key)): compute(which, key)
        Z[key] = np.load(cache(which, key))
    return Z, {key: residuals({k: Z[key][k] for k in ("L", "Cx", "Cy", "Md", "Mq", "E")}, Z[key]["XS"], Z[key]["NINE"]) for key in ("f2", "f3")}
def join():
    ok = True; R = {}; PFR, MKR, AXR, P2R = (json.load(open(HERE + "/" + p)) for p in ("profile17.results.json", "marks17.results.json", "across17.results.json", "poles20.results.json"))
    Zo, Ro = load("old"); Zn, Rn = load("new"); worst = worstm = 0.0
    for key in ("f2", "f3"):
        r = Ro[key]; al = r["along"]; nm = PFR[key]["marks_n"]; na = AXR[key]["n"]; x = Ro[key]["across"]
        cmp_ = [(sd(al["calibrated"]), PFR[key]["pair_lin"]), (sd(al["order8"]), PFR[key]["orders"]["8"]), (sd(al["bow"]), PFR[key]["orders"]["2"]), (sd(al["at17"]), PFR[key]["sampled"]["17"]), (sd(r["lines"]), PFR[key]["lines_lin"]), (sd(r["contacts"]), PFR[key]["contacts_lin"]),
                (sd(al["device9"][:nm]), PFR[key]["marks"]["device_pair"]), (sd(al["markpair9"][:nm]), PFR[key]["marks"]["mark_pair"]), (sd(al["marks_nine"][:nm]), MKR[key]["from_marks_nine"]), (sd(al["marks_ends"][:nm]), MKR[key]["from_marks_ends"]), (sd(al["wrong"][:nm]), MKR[key]["bias_marks_to_device"]),
                (sd(x["calibrated"][:na]), AXR[key]["pair_lin"]), (sd(x["order8"][:na]), AXR[key]["orders"]["8"]), (sd(x["at17"][:na]), AXR[key]["sampled"]["17"])]
        mk3 = cmp_[8:11]; del cmp_[8:11]; worst = max(worst, max(abs(a - b) for a, b in cmp_)); worstm = max(worstm, max(abs(a / b - 1) for a, b in mk3))
    t = worst < 2e-3 and worstm < 0.02 and all(bool(Zo[k]["ok"][0]) for k in Zo); ok &= t; R["reproduction_worst_nm"] = float("%.1e" % worst); R["reproduction_marks_worst_percent"] = round(100 * worstm, 1)
    print("check 1: with the old poles, 11 figures of profile17.py and across17.py on file for each of two spectra are reproduced (largest difference %.1e nm, 1 sigma), and marks17.py's three, which images its marks with a routine of its own, within %.1f%% (allowed 2%%) -> %s" % (worst, 100 * worstm, "PASS" if t else "FAIL"))
    L20, C20 = P2R["lines"]["leaf20"], P2R["contacts"]["r0224"]; ln, cn = Zn["f2"]["lines_per_nm"], Zn["f2"]["contacts_per_nm"]; lo, co = Zo["f2"]["lines_per_nm"], Zo["f2"]["contacts_per_nm"]
    t = abs(ln[0] / L20["coma"] - 1) < 0.03 and abs(ln[1] / L20["trefoil"] - 1) < 0.03 and abs(cn[0] / C20["coma"] - 1) < 0.05 and abs(cn[1] / C20["trefoil"] - 1) < 0.03 and all(bool(Zn[k]["ok"][0]) for k in Zn); ok &= t
    print("check 2: with the new poles the sampled source points give %.3f / %.3f nm per nm of coma / trefoil for the lines (poles20.py, every source point: %.3f / %.3f) and %.3f / %.3f for the contacts (%.3f / %.3f; within 5%%: the 33-place calculation samples each round pole on a grid of 0.045, as profile17.py does) -> %s" % (*ln, L20["coma"], L20["trefoil"], *cn, C20["coma"], C20["trefoil"], "PASS" if t else "FAIL"))
    R["per_nm"] = dict(old=dict(lines=[round(float(v), 3) for v in lo], contacts=[round(float(v), 3) for v in co]), new=dict(lines=[round(float(v), 3) for v in ln], contacts=[round(float(v), 3) for v in cn]))
    w3 = 0.0
    for which, RR, Z in (("old", Ro, Zo), ("new", Rn, Zn)):
        R[which] = dict(points=[int(v) for v in Z["f2"]["points"]], machines={key: int(len(Z[key]["L"])) for key in ("f2", "f3")})
        for key in ("f2", "f3"):
            r = RR[key]; S = dict(along={k: stat(v) for k, v in r["along"].items() if k not in ("device9", "markpair9")}, across={k: stat(v) for k, v in r["across"].items()}, lines=stat(r["lines"]), contacts=stat(r["contacts"]))
            S["correlation_lines_contacts"] = round(float(np.corrcoef(r["lines"].ravel(), r["contacts"].ravel())[0, 1]), 3); R[which][key] = S
            for g in ("along", "across"):
                for k, v in S[g].items(): w3 = max(w3, abs(v["quadrature_of_machines"] - v["population3"]))
        rng_ = lambda g, k, q: sorted(R[which][key][g][k][q] for key in ("f2", "f3"))
        R[which]["range"] = {g: {k: {q: rng_(g, k, q) for q in ("population3", "machine3_median", "machine3_p90", "largest_median", "largest_p90")} for k in R[which]["f2"][g]} for g in ("along", "across")}
    t = w3 < 2e-3; ok &= t; print("check 3: the machines' own three-sigma figures, added in quadrature over machines, give the population figure in every case (largest difference %.1e nm) -> %s" % (w3, "PASS" if t else "FAIL"))
    R["ratio_new_to_old"] = {g: {k: [round(R["new"]["range"][g][k]["population3"][i] / R["old"]["range"][g][k]["population3"][i], 2) for i in (0, 1)] for k in R["new"]["range"][g]} for g in ("along", "across")}
    R["radius_new"] = round(RNEW, 4); R["validation_ok"] = bool(ok); return R
NAMES = dict(along=(("marks_nine", "each layer placed from plain marks at nine places"), ("marks_ends", "each layer placed from plain marks at the two ends"), ("calibrated", "offset and rotation measured once on device patterns"), ("bow", "and a bow"), ("order8", "the profile to a smooth curve of order 8"), ("at17", "the profile as measured at 17 places")),
             across=(("calibrated", "scale and offset measured once on device patterns"), ("order8", "the profile to a smooth curve of order 8"), ("at17", "the profile as measured at 17 places")))
def table(R):
    out = ["| Fixed difference between lines and contacts, nm | Old poles: 3 sigma over all machines and places | New poles: the same | New poles, one machine: 3 x its own RMS, median machine | 90th percentile of machines | Its largest value on the arc, median machine | 90th percentile of machines |", "|---|---|---|---|---|---|---|"]
    f = lambda v: "%.2f-%.2f" % tuple(v)
    for g, head in (("along", "Along the scan"), ("across", "Across the scan")):
        for k, name in NAMES[g]:
            o, n = R["old"]["range"][g][k], R["new"]["range"][g][k]; out.append("| %s: %s | %s | %s | %s | %s | %s | %s |" % (head, name, f(o["population3"]), f(n["population3"]), f(n["machine3_median"]), f(n["machine3_p90"]), f(n["largest_median"]), f(n["largest_p90"])))
    return "\n".join(out)
if __name__ == "__main__":
    if len(sys.argv) > 2: compute(sys.argv[1], sys.argv[2]); sys.exit(0)
    R = join(); R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest(); json.dump(R, open(HERE + '/fixed20.results.json', 'w'), indent=1, sort_keys=True)
    print(table(R)); print("\nvalidation: %s" % ("ALL PASS" if R["validation_ok"] else "FAIL")); sys.exit(0 if R["validation_ok"] else 1)
