#!/usr/bin/env python3
"""Chapter 2, chain 6 run 4 (ledger E34): THE REAL LAYER PAIR, BY THE DIRECT METHOD, AND WHAT A MASK WRITTEN FOR THE MACHINE LEAVES.

The seventh referee pass (finding 3) showed the one-machine overlay claim keeps its fifth only for identical layers. A real device puts
17 nm lines over a coarse pattern (contacts), and the mirrors' fixed errors place the two differently. So far that term (0.50-0.58 nm)
came from the 36-term model of unlike17.py. Here it is computed DIRECTLY on the mirror maps, as direct17.py does for fine lines:
for patterns of several pitches. A pattern of pitch p sends each pole's light into two beams a distance D = wavelength / (p NA) apart
in the pupil; the pattern sits where their path difference puts it: shift = -(W(pole) - W(pole - D)) / (D NA), averaged over the source
points of both poles. D = 1.59 for 17 nm lines (the two beams sit on the two poles), 1.0 for contacts at a pitch of 54 nm (an ASSUMED,
representative lower layer), 0.79 for 34 nm lines (their second order, which also enters the pupil, is ignored), and nearly 0 for a
coarse feature (the local slope at the poles). A plain tilt moves all of them alike (checked), so only what differs is left.
Then: what an offset and a rotation per layer leave; what a bow leaves; and what is left if the remaining profile along the arc is
measured once and written into the mask (or applied as a fixed correction for that pair of masks) as a smooth curve of a given order.
Also the coarse feature alone, for two machines. Uses direct17.py's own set-up (its source is executed up to its sweep).
Run: python3 pair17.py   (about ten minutes). Writes pair17.results.json."""
import sys, os, math, json, hashlib, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); D17 = HERE + '/direct17.py'
_src = open(D17).read(); ns = {'__file__': D17, '__name__': 'direct17_setup'}; exec(compile(_src[:_src.index("\nR={}")], D17, 'exec'), ns)
np_, geo, rad, rap, XS, PHI, pm, sg, rotm, basis, hi, lo, sy, allh, cen, Ap, Pinv = (ns[k] for k in ("np", "geo", "rad", "rap", "XS", "PHI", "pm", "sg", "rotm", "basis", "hi", "lo", "sy", "allh", "cen", "Ap", "Pinv"))
NA, PITCH, LAM = 0.25, 34.0, 13.5; DFINE = LAM / (PITCH * NA)
PATS = (("17 nm lines", DFINE), ("contacts at 54 nm pitch", LAM / (54.0 * NA)), ("34 nm lines (first pair of beams)", LAM / (68.0 * NA)), ("coarse feature", 0.04))
PTS = []                                                              # for each field point and mirror: where the beams land (for each pattern: hi, hi - D, lo + D, lo)
for m, p in enumerate(PHI):
    u = pm @ rotm(p).T; px, py = sg * u[:, 1], u[:, 0]; B = basis(px, py); row = []
    for i in range(6):
        c = np.linalg.lstsq(B, geo[m][1][i], rcond=None)[0]; row.append([[basis(x_, sy) @ c for x_ in (hi, hi - D_, lo + D_, lo)] for _, D_ in PATS])
    PTS.append(row)
def run(beta, fmax=1.25, fminfac=8.0, n=300, seed=21):
    """Placement along the scan (nm) of each pattern in PATS at the nine field points, for n random machines; the random numbers are drawn exactly as direct17.run draws them."""
    rs = np.random.default_rng(seed); out = np.zeros((len(PATS), n, 9))
    for t in range(n):
        for i in range(6):
            f = np.exp(rs.uniform(math.log(1 / (fminfac * rap[i])), math.log(fmax / rad[i]), 300)); an = rs.uniform(0, 2 * math.pi, 300); amp = f ** ((2 - beta) / 2) * rs.normal(size=300); ph = rs.uniform(0, 2 * math.pi, 300)
            kx, ky = 2 * math.pi * f * np.cos(an), 2 * math.pi * f * np.sin(an)
            ev = lambda h: np.cos(np.outer(h[:, 0], kx) + np.outer(h[:, 1], ky) + ph) @ amp
            w = ev(allh[i]); co = Pinv[i] @ w; res = w - Ap[i] @ co; sc = 0.08 / math.sqrt((res ** 2).mean())
            def W(h): return sc * (ev(h) - np.stack([np.ones(len(h)), h[:, 0] - cen[i][0], h[:, 1] - cen[i][1], ((h - cen[i]) ** 2).sum(1)], 1) @ co)
            for m in range(9):
                for q, (_, D_) in enumerate(PATS):
                    a, a2, b2, b = (W(h) for h in PTS[m][i][q]); out[q, t, m] += -0.5 * ((a - a2).mean() + (b2 - b).mean()) / (D_ * NA)
    return out
sd = lambda v: float(np.sqrt(np.mean(np.array(v) ** 2)))
fit = lambda e, o: np.array([r - np.polyval(np.polyfit(XS, r, o), XS) for r in e])
def stats(d):
    out = {"raw": sd(d)}
    for o, k in ((1, "lin"), (2, "bow"), (3, "o3"), (4, "o4"), (6, "o6")): out[k] = sd(fit(d, o))
    out["lin_p90"] = float(np.percentile(np.abs(fit(d, 1)).max(1), 90)); return out
def zern(n, x, y):
    r = np.hypot(x, y); t = np.arctan2(y, x); return math.sqrt(8) * ((3 * r ** 3 - 2 * r) * np.cos(t) if n == 8 else r ** 3 * np.cos(3 * t))
if __name__ == "__main__":
    t0 = time.time(); RES = {}; ok = True
    print("VALIDATION")
    tl = [float(np.mean(0.5 * ((2 * hi - 2 * (hi - D_)) + (2 * (lo + D_) - 2 * lo))) / (D_ * NA)) for _, D_ in PATS]; t1 = all(abs(x - 8.0) < 1e-9 for x in tl); ok &= t1
    print("1. a 1 nm tilt of the wavefront moves every pattern %s nm (2/NA = 8): no difference between patterns -> %s" % (" / ".join("%.3f" % x for x in tl), "PASS" if t1 else "FAIL"))
    SH_ = json.load(open(HERE + '/shift17.results.json')); cm = abs(float(np.mean(zern(8, hi, sy) - zern(8, lo, sy)) / (DFINE * NA))); tr = abs(float(np.mean(zern(10, hi, sy) - zern(10, lo, sy)) / (DFINE * NA)))
    t3 = abs(cm / SH_["coma"] - 1) < 0.06 and abs(tr / SH_["slope"]["Z10"] - 1) < 0.06; ok &= t3
    print("2. the two-beam formula against the image model of shift17.py, 17 nm lines: coma %.3f nm per nm (%.3f there), trefoil %.3f (%.3f) -> %s" % (cm, SH_["coma"], tr, SH_["slope"]["Z10"], "PASS" if t3 else "FAIL"))
    SAVED = json.load(open(HERE + '/direct17.results.json')); CASES = (("f2", 2.0, 300), ("f3", 3.0, 150)); names = [n_ for n_, _ in PATS]
    for key, beta, n in CASES:
        o = run(beta, n=n); S = {nm_: stats(o[q]) for q, nm_ in enumerate(names)}; U = {nm_: stats(o[0] - o[q]) for q, nm_ in enumerate(names) if q}
        RES[key] = dict(n=n, alone={k: {kk: round(vv, 4) for kk, vv in v.items()} for k, v in S.items()}, under_17nm_lines={k: {kk: round(vv, 4) for kk, vv in v.items()} for k, v in U.items()}, two_machines={})
        if key == "f2":
            sv = SAVED["seed21"]; t2 = abs(S[names[0]]["lin"] - sv[0]) < 0.002 and abs(S[names[0]]["bow"] - sv[1]) < 0.002; ok &= t2
            print("3. 17 nm lines, same random machines as direct17.py's first case: %.3f / %.3f nm after offset+rotation / bow, %.3f / %.3f on file -> %s" % (S[names[0]]["lin"], S[names[0]]["bow"], sv[0], sv[1], "PASS" if t2 else "FAIL"))
        print("\nspectrum 1/f^%d, %d machines (nm; 1 sigma along the strip, 3 sigma in brackets):" % (beta, n))
        line = lambda nm_, s: print("   %-48s as built %.3f; offset+rotation %.3f (%.2f; worst point exceeds %.2f on one machine in ten); +bow %.3f (%.2f); a smooth curve of order 3 / 4 / 6 leaves %.3f / %.3f / %.3f (%.2f / %.2f / %.2f)"
                                      % (nm_, s["raw"], s["lin"], 3 * s["lin"], s["lin_p90"], s["bow"], 3 * s["bow"], s["o3"], s["o4"], s["o6"], 3 * s["o3"], 3 * s["o4"], 3 * s["o6"]))
        for nm_ in names: line(nm_ + ", alone", S[nm_])
        for nm_ in names[1:]: line("17 nm lines over " + nm_, U[nm_])
        for nm_ in names:
            two = 3 * math.hypot(S[names[0]]["lin"], S[nm_]["lin"]); twob = 3 * math.hypot(S[names[0]]["bow"], S[nm_]["bow"]); RES[key]["two_machines"][nm_] = dict(lin3=round(two, 3), bow3=round(twob, 3))
            print("   two machines, fixed part, 17 nm lines on one over %-36s on the other: %.2f (3 sigma), %.2f with a bow each" % (nm_, two, twob))
        print("   (%.0f s so far)" % (time.time() - t0), flush=True)
    RES["validation_ok"] = bool(ok); print("\nvalidation: %s" % ("ALL PASS" if ok else "FAIL"))
    RES["patterns"] = {n_: round(D_, 4) for n_, D_ in PATS}; RES["script_sha256"] = hashlib.sha256(open(__file__, 'rb').read()).hexdigest(); RES["direct17_sha256"] = hashlib.sha256(open(D17, 'rb').read()).hexdigest()
    json.dump(RES, open(HERE + '/pair17.results.json', 'w'), indent=1, sort_keys=True); sys.exit(0 if ok else 1)
