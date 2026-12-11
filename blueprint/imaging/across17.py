#!/usr/bin/env python3
"""Chapter 2, chain 9 run 4 (ledger E54): THE PAIR OF LAYERS ACROSS THE SCAN, AT 33 PLACES ALONG THE ARC.

profile17.py (E39) has the contacts at 33 places along the arc and the END of an upper-layer line (a coarse edge under the
lines' two poles, placed by its printed edges) at nine. So placed17.py could give the pair across the scan only 'calibrated
on device patterns and nothing else'; its corrected cases (the profile written into a mask to a curve of order 8, or taken as
measured at 17 places) were NOT computed. This script computes the line end at all 33 places and gives what those corrections
leave.

profile17.py is not edited and cannot be imported for its body (it runs under __main__): its set-up is executed here from its
own source text, with ONE change - the map from pupil to mirror for the line-end mark is built at every one of the 33 places,
not at nine. The random mirrors are drawn exactly as profile17.py draws them (same generator, same seed, same order), so at
the nine original places the figures here must equal profile17.py's own: that is the check.
Run: python3 across17.py (some minutes). Writes across17.results.json."""
import sys, os, math, json, hashlib, time, textwrap
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import profile17 as PF
P17 = HERE + '/profile17.py'
def setup():
    src = open(P17).read(); a = src.index('if __name__ == "__main__":\n') + len('if __name__ == "__main__":\n'); b = src.index("    def run(beta, n, nmark")
    body = textwrap.dedent(src[a:b]); old = 'if m in NINE: d["mk"] = {k: basis(v[0][v[2]], v[1][v[2]]) @ c for k, v in MK.items()}'; new = 'd["mk"] = {"dip_y": basis(MK["dip_y"][0][MK["dip_y"][2]], MK["dip_y"][1][MK["dip_y"][2]]) @ c}'
    assert body.count(old) == 1; ns = dict(vars(PF)); ns["__file__"] = P17; ns["__name__"] = "profile17_setup"; exec(compile(body.replace(old, new), P17, "exec"), ns); return ns
def run(ns, beta, n, seed=21, fmax=1.25, fminfac=8.0):
    """Contacts (pattern 0, across the scan) and the line end, at the 33 places, for n machines drawn as profile17.run draws them."""
    NF, BM, PL, THR, MAP, MK, mark, rap, rad, allh, cen, Ap, Pinv, PATS, lx = (ns[k] for k in ("NF", "BM", "PL", "THR", "MAP", "MK", "mark", "rap", "rad", "allh", "cen", "Ap", "Pinv", "PATS", "lx"))
    rs = np.random.default_rng(seed); Cy = np.zeros((n, NF)); E = np.zeros((n, NF)); v = MK["dip_y"]
    for t_ in range(n):
        wp = [np.zeros((NF,) + b[0].shape) for b in BM[0]]; wm = np.zeros((NF, int(v[2].sum())))
        for i in range(6):
            f = np.exp(rs.uniform(math.log(1 / (fminfac * rap[i])), math.log(fmax / rad[i]), 300)); an = rs.uniform(0, 2 * math.pi, 300); am = f ** ((2 - beta) / 2) * rs.normal(size=300); ph = rs.uniform(0, 2 * math.pi, 300)
            kx, ky = 2 * math.pi * f * np.cos(an), 2 * math.pi * f * np.sin(an)
            ev = lambda h: np.cos(np.outer(h[:, 0], kx) + np.outer(h[:, 1], ky) + ph) @ am
            w = ev(allh[i]); co = Pinv[i] @ w; res = w - Ap[i] @ co; sc = 0.08 / math.sqrt((res ** 2).mean())
            def W(h): return sc * (ev(h) - np.stack([np.ones(len(h)), h[:, 0] - cen[i][0], h[:, 1] - cen[i][1], ((h - cen[i]) ** 2).sum(1)], 1) @ co)
            for m in range(NF):
                d = MAP[m][i]
                for z in range(4): wp[z][m] += W(d["pats"][0][z]).reshape(BM[0][z][0].shape)
                wm[m] += W(d["mk"]["dip_y"])
        for m in range(NF):
            Cy[t_, m] = PL[0][1](PF.Hof(BM[0], [wp[z][m] for z in range(4)]), THR[0])[1]
            Wsn = np.zeros(v[0].shape); Wsn[v[2]] = wm[m]; E[t_, m] = mark("dip_y", Wsn)
    return Cy, E
def main():
    t0 = time.time(); ns = setup(); ok = bool(ns["ok"]); XS, NINE, NF = ns["XS"], ns["NINE"], ns["NF"]; P = json.load(open(HERE + "/profile17.results.json")); R = {}
    sd = lambda v: float(np.sqrt(np.mean(np.array(v) ** 2)))
    def fit(e, o, xs=XS): return np.array([r - np.polyval(np.polyfit(xs, r, o), xs) for r in e])
    def sampled(e, K):
        idx = np.round(np.linspace(0, NF - 1, K)).astype(int); return np.array([r - np.interp(XS, XS[idx], r[idx]) for r in e])
    for key, beta, n in (("f2", 2.0, 40), ("f3", 3.0, 30)):
        Cy, E = run(ns, beta, n); x9 = XS[NINE]; f9 = lambda e: sd(fit(e, 1, x9)); ref = P[key]["across"]
        nine = f9((Cy - E)[:, NINE]); le = f9(E[:, NINE]); t = abs(nine - ref["contacts_minus_line_end"]) < 2e-3 and abs(le - ref["line_end"]) < 2e-3; ok &= t
        print("spectrum 1/f^%d, %d machines: at the nine original places contacts against line ends %.4f nm (profile17.py: %.4f), line end alone %.4f (%.4f) -> %s   (%.0f s)" % (beta, n, nine, ref["contacts_minus_line_end"], le, ref["line_end"], "PASS" if t else "FAIL", time.time() - t0), flush=True)
        d = fit(Cy - E, 1)
        R[key] = dict(n=n, pair_lin=round(sd(d), 4), line_end_lin=round(sd(fit(E, 1)), 4), contacts_lin=round(sd(fit(Cy, 1)), 4), orders={str(o): round(sd(fit(Cy - E, o)), 4) for o in (1, 2, 3, 4, 6, 8)}, sampled={str(K): round(sd(sampled(d, K)), 4) for K in (5, 9, 17)},
                      line_end_orders={str(o): round(sd(fit(E, o)), 4) for o in (2, 4, 8)}, correlation=round(float(np.corrcoef(fit(Cy, 1).ravel(), fit(E, 1).ravel())[0, 1]), 3))
        r = R[key]; print("   33 places, after a scale and an offset per layer: contacts against line ends %.3f (3 sigma %.2f); line end alone %.3f, contacts alone %.3f, correlation %.2f" % (r["pair_lin"], 3 * r["pair_lin"], r["line_end_lin"], r["contacts_lin"], r["correlation"]))
        print("   a smooth curve of order 2 / 3 / 4 / 6 / 8 leaves %s; known at 5 / 9 / 17 places %s" % (" / ".join("%.3f" % r["orders"][str(o)] for o in (2, 3, 4, 6, 8)), " / ".join("%.3f" % r["sampled"][str(K)] for K in (5, 9, 17))))
    s3 = lambda *path: sorted(3 * _dig(R[k], path) for k in ("f2", "f3"))
    R["fixed3"] = dict(calibrated=[round(x, 3) for x in s3("pair_lin")], order8=[round(x, 3) for x in s3("orders", "8")], at17=[round(x, 3) for x in s3("sampled", "17")], at9=[round(x, 3) for x in s3("sampled", "9")])
    print("fixed term across the scan, 3 sigma: calibrated only %.2f-%.2f nm; to a curve of order 8 %.2f-%.2f; as measured at 17 places %.2f-%.2f" % (*R["fixed3"]["calibrated"], *R["fixed3"]["order8"], *R["fixed3"]["at17"]))
    R["field_points"] = int(NF); R["validation_ok"] = bool(ok); R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest()
    json.dump(R, open(HERE + "/across17.results.json", "w"), indent=1, sort_keys=True); print("validation: %s   (%.0f s)" % ("ALL PASS" if ok else "FAIL", time.time() - t0)); return 0 if ok else 1
def _dig(d, path):
    for p in path: d = d[p]
    return d
if __name__ == "__main__": sys.exit(main())
