#!/usr/bin/env python3
"""Tolerances of the 1 mm-ring NA 0.25 prescription (hudyma_reopt_na025_ring1mm.json, ledger D7).

For each mirror, one at a time: a tilt of 1 microradian about x, a sideways shift of
1 micrometre, an axial shift of 1 micrometre, and a change of the base radius of one
part in a million. For each, at three field heights:
  - the wavefront error the change ADDS (RMS of the difference between the perturbed
    and the nominal wavefront maps, piston and tilt removed; and again with focus
    removed, since the wafer height is a free adjustment);
  - how far the image point moves.
Validation first: (1) a zero perturbation adds nothing; (2) the added wavefront is
linear in the perturbation (half the size gives half the error); (3) moving every
mirror AND the object and image sideways together is a shift of the whole system and
must add (almost) no wavefront error, and with the object fixed the image must move by
(1 - m) times the shift, m being the magnification read from the nominal trace. (A first
version of this test assumed m = -1/4 and failed; the design has an intermediate image,
so the final image is upright and m = +1/4. The test was wrong, not the tracer.)
Uses the independent tracer raytrace.py. Run from this directory."""
import sys, math, copy
HERE = __file__.rsplit('/', 1)[0] if '/' in __file__ else '.'
sys.argv = [sys.argv[0], HERE + '/hudyma_reopt_na025_ring1mm.json']
import numpy as np, raytrace as rt
LAM_NM = rt.P["wavelength_nm"]; FIELDS = (118.0, 120.0, 122.0)
yc = 120.0; ch = rt.aim(yc, 0, 0); RSTOP = abs(rt.trace(yc, ch[0] + rt.P["NA_object"], ch[1])[3][1][0])
def wmap(y0, pert={}, rings=6, spokes=16):
    """Wavefront map (mm of path) at the nominal ray set, referenced to the chief ray; and the image point."""
    rt._cache.clear(); chief = rt.aim(y0, 0, 0, pert); p, d, opl0, _ = rt.trace(y0, chief[0], chief[1], pert)
    Q = p + (rt.Z_IMG - p[2]) / d[2] * d; W = []; rows = []
    for k in range(rings):
        r = RSTOP * math.sqrt((k + 0.5) / rings)
        for j in range(spokes):
            th = 2 * math.pi * (j + 0.5 * (k % 2)) / spokes
            lm = rt.aim(y0, r * math.cos(th), r * math.sin(th), pert, guess=chief); pp, dd, opl, _ = rt.trace(y0, lm[0], lm[1], pert)
            W.append(opl + (Q - pp) @ dd - (opl0 + (Q - p) @ d)); rows.append([1.0, dd[0], dd[1], dd[2]])
    return np.array(W), np.array(rows), Q
NOM = {y: wmap(y) for y in FIELDS}
def added(pert=None, radius=None):
    """RMS wavefront added (nm), without and with refocus, worst over the field; image shift (nm) at the centre."""
    old = None
    if radius is not None: i, f = radius; old = rt.M[i]["R"]; rt.M[i]["R"] = old * (1 + f)
    out = []; shift = None
    for y in FIELDS:
        W, A, Q = wmap(y, pert or {}); W0, A0, Q0 = NOM[y]; dW = W - W0
        r3 = dW - A0[:, :3] @ np.linalg.lstsq(A0[:, :3], dW, rcond=None)[0]; r4 = dW - A0 @ np.linalg.lstsq(A0, dW, rcond=None)[0]
        out.append((math.sqrt((r3 ** 2).mean()) * 1e6, math.sqrt((r4 ** 2).mean()) * 1e6))
        if y == 120.0: shift = (Q[1] - Q0[1]) * 1e6
    if old is not None: rt.M[radius[0]]["R"] = old
    return max(o[0] for o in out), max(o[1] for o in out), shift
if __name__ == "__main__":
    print("VALIDATION")
    a0 = added({}); t1 = a0[0] < 1e-9; print("1. no perturbation adds %.1e nm -> %s" % (a0[0], "PASS" if t1 else "FAIL"))
    a1 = added({0: (1e-6, 0, 0)}); a2 = added({0: (0.5e-6, 0, 0)}); t2 = abs(a1[0] / a2[0] - 2) < 0.01 and abs(a1[2] / a2[2] - 2) < 0.01
    print("2. linearity, M1 tilt 1 and 0.5 urad: added wavefront %.5f and %.5f nm, image shift %.2f and %.2f nm -> %s" % (a1[0], a2[0], a1[2], a2[2], "PASS" if t2 else "FAIL"))
    s = 1e-3; allm = {i: (0.0, s, 0.0) for i in range(6)}; a3 = added(allm); mag = NOM[120.0][2][1] / 120.0; t3 = a3[0] < 0.02 * max(added({i: (0.0, s, 0.0)})[0] for i in range(6)) and abs(a3[2] / (s * 1e6) - (1 - mag)) < 0.002
    print("3. all six mirrors shifted sideways together by 1 um: added wavefront %.5f nm (single mirrors give far more), image moves %.4f of the shift (a rigid system of magnification %+.4f must give 1 - m = %.4f) -> %s" % (a3[0], a3[2] / (s * 1e6), mag, 1 - mag, "PASS" if t3 else "FAIL"))
    ok = t1 and t2 and t3; print("ALL PASS" if ok else "VALIDATION FAILED - do not use")
    if ok:
        print("\nSENSITIVITIES, one mirror at a time. Added wavefront in nm RMS (worst of three field heights): as is / after refocus. Image shift in nm at the field centre.")
        print("mirror | tilt 1 urad            | sideways 1 um           | along axis 1 um         | radius 1 ppm")
        S = {"tilt": [], "side": [], "axis": [], "rad": []}
        for i in range(6):
            t = added({i: (1e-6, 0, 0)}); d = added({i: (0, 1e-3, 0)}); z = added({i: (0, 0, 1e-3)}); r = added(radius=(i, 1e-6))
            S["tilt"].append(t); S["side"].append(d); S["axis"].append(z); S["rad"].append(r)
            print("M%d     | %.4f / %.4f, %8.1f | %.4f / %.4f, %8.1f | %.4f / %.4f, %8.1f | %.4f / %.4f, %7.2f" % ((i + 1,) + t + d + z + r))
        # allocation: errors that stay fixed after the machine is set up are adjusted out with the mirrors' own actuators,
        # guided by a wavefront measurement; what must be HELD between measurements is drift. Budget for drift:
        WF, OV = 0.05, 0.9 / math.sqrt(10)   # nm RMS wavefront for all mirror drift together; image shift: the dossier's one overlay share, 0.28 nm, for all mirror drift together
        print("\nDRIFT ALLOWED between calibrations, if all 24 motions share %.2f nm of wavefront (after refocus) and %.2f nm of image shift equally and add in quadrature:" % (WF, OV))
        wf_each, ov_each = WF / math.sqrt(24), OV / math.sqrt(24)
        units = {"tilt": ("nrad", 1e3), "side": ("nm", 1e3), "axis": ("nm", 1e3), "rad": ("ppb", 1e3)}
        for k, name in (("tilt", "tilt"), ("side", "sideways"), ("axis", "along axis"), ("rad", "radius")):
            u, f = units[k]; byw = [wf_each / s_[1] * f if s_[1] > 0 else float("inf") for s_ in S[k]]; byo = [ov_each / abs(s_[2]) * f if abs(s_[2]) > 0 else float("inf") for s_ in S[k]]
            print("   %-10s (%s): from wavefront %s ; from image shift %s" % (name, u, " ".join("%.3g" % v for v in byw), " ".join("%.3g" % v for v in byo)))
        rss = lambda k, j: math.sqrt(sum(s_[j] ** 2 for s_ in S[k]))
        print("   root-sum-square over six mirrors: tilt %.3f nm wavefront and %.0f nm shift per urad; sideways %.3f and %.0f per um; axis %.3f and %.0f per um; radius %.3f and %.1f per ppm" % (rss("tilt", 1), rss("tilt", 2), rss("side", 1), rss("side", 2), rss("axis", 1), rss("axis", 2), rss("rad", 1), rss("rad", 2)))
