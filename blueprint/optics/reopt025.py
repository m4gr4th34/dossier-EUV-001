#!/usr/bin/env python3
"""Stage 1, third pass: can the traced six-mirror NA 0.25 design be corrected better?

Damped least squares from the patent's first embodiment (US 6,033,079). Free:
every mirror's radius, conic and five aspheric terms, the six spacings and the
image distance (49 variables). Merit: optical path difference of every ray
against the ideal image point (object height / 4) at nine field heights across
the 2 mm ring, so wavefront error, distortion and focus are penalised together,
plus image-side telecentricity. The vectorised tracer of design033.py is
reused; results are then re-checked with the independent tracer raytrace.py.
Writes hudyma_reopt_na025.json. Run from this directory: python3 reopt025.py"""
import sys, json, math, copy
import numpy as np
sys.argv = [sys.argv[0], "0.25"]
import design033 as D
D.FIELDS = np.linspace(116.0, 124.0, 9)
LAM = D.P["wavelength_nm"]; M0 = copy.deepcopy(D.P["mirrors"]); ZV0 = list(D.zv); ZI0 = D.Z_IMG
HIGH = False                                                  # True adds r^14 and r^16 terms (12 more variables)
NV = 61 if HIGH else 49
RINGS, SPOKES = 8, 16                                         # pupil sampling for the optimiser. A first attempt with 4 x 10 rays
D.PUP = np.array([(0.0, 0.0)] + [(math.sqrt((k + 0.5) / RINGS) * math.cos(2 * math.pi * (j + 0.5 * (k % 2)) / SPOKES),   # OVERFITTED: it reported 0.006-0.022 waves,
                                  math.sqrt((k + 0.5) / RINGS) * math.sin(2 * math.pi * (j + 0.5 * (k % 2)) / SPOKES))   # but between its own rays the error was 0.7-1.2 waves
                                 for k in range(RINGS) for j in range(SPOKES)])                                             # (caught by the independent tracer).
def _sag(m, u):
    c = 1.0 / m["R"]; s = np.sqrt(1 - (1 + m["K"]) * c * c * u); F = m.get("F", 0.0); G = m.get("G", 0.0)
    return (c * u / (1 + s) + m["A"] * u**2 + m["B"] * u**3 + m["C"] * u**4 + m["D"] * u**5 + m["E"] * u**6 + F * u**7 + G * u**8,
            c / (2 * s) + 2 * m["A"] * u + 3 * m["B"] * u**2 + 4 * m["C"] * u**3 + 5 * m["D"] * u**4 + 6 * m["E"] * u**5 + 7 * F * u**6 + 8 * G * u**7)
D.sag = _sag
def build(x):
    M = D.build(x[:42], M0)
    if HIGH:
        for i in range(6):
            M[i]["F"] = x[49 + 2 * i] * 1e-3 / D.HREF[i] ** 14; M[i]["G"] = x[50 + 2 * i] * 1e-3 / D.HREF[i] ** 16
    z = D.P["object_to_M1"] + 1e-2 * x[42]; zv = [z]
    for i in range(5):
        z += M0[i]["t"] + 1e-2 * x[43 + i] * (1 if M0[i]["t"] > 0 else -1); zv.append(z)
    D.zv[:] = zv; D.Z_IMG = z + M0[5]["t"] + 1e-2 * x[48]
    return M
def resid(x):
    W, tele, hits, p, d = D.opd(build(x))
    return np.concatenate([W.ravel(), tele * 0.02])
def stats(x, tag):
    W, tele, hits, p, d = D.opd(build(x)); n = len(D.PUP)
    rms = np.sqrt((W ** 2).mean(1)) / LAM
    A = np.stack([np.ones(n), D.PUP[:, 0], D.PUP[:, 1]], 1)                      # remove tilt as well: pure wavefront shape
    Wt = np.array([w - A @ np.linalg.lstsq(A, w, rcond=None)[0] for w in W]); rt = np.sqrt((Wt ** 2).mean(1)) / LAM
    print("%s: RMS against the ideal image point %.4f-%.4f waves (mean %.4f); with tilt removed %.4f-%.4f; telecentricity <= %.0f urad" % (tag, rms.min(), rms.max(), rms.mean(), rt.min(), rt.max(), np.abs(tele).max()))
    return rms, rt, hits, p
if __name__ == "__main__":
    x = np.zeros(NV); rms0, rt0, hits, p = stats(x, "patent prescription   ")
    g, where = D.clearance(build(x), hits, p); print("   clearance %.1f mm (%s)" % (g, where))
    lam = 1e-2; r = resid(x); best = (r @ r)
    for it in range(300):
        J = np.zeros((len(r), NV)); h = 0.02
        for k in range(NV):
            e = np.zeros(NV); e[k] = h; J[:, k] = (resid(x + e) - resid(x - e)) / (2 * h)
        s = np.linalg.norm(J, axis=0); s[s == 0] = 1; Js = J / s
        improved = False
        for _ in range(8):
            dx = np.linalg.solve(Js.T @ Js + lam * np.eye(NV), -Js.T @ r) / s
            try: r2 = resid(x + dx); val = r2 @ r2
            except Exception: val = np.inf
            if np.isfinite(val) and val < best:
                x = x + dx; r = r2; gain = best / val; best = val; lam = max(lam / 3, 1e-9); improved = True; break
            lam *= 5
        if not improved or gain < 1.00001: break
    print("iterations: %d; merit fell %.1f-fold" % (it + 1, (rms0 ** 2).sum() / ((np.sqrt((r[:-len(D.FIELDS)].reshape(len(D.FIELDS), -1) ** 2).mean(1)) / LAM) ** 2).sum()))
    rms1, rt1, hits, p = stats(x, "after re-optimisation ")
    print("   by field height (waves, tilt removed): before " + " ".join("%.4f" % v for v in rt0) + "\n                                          after  " + " ".join("%.4f" % v for v in rt1))
    M1 = build(x); g, where = D.clearance(M1, hits, p); print("   clearance %.1f mm (%s)" % (g, where))
    print("   largest changes: radius %.4f%%, spacing %.3f mm" % (100 * max(abs(M1[i]["R"] / M0[i]["R"] - 1) for i in range(6)), 1e-2 * np.abs(x[42:49]).max()))
    # check on a pupil sampling the optimiser never saw
    keep = D.PUP.copy(); r_, s_ = 16, 32
    D.PUP = np.array([(0.0, 0.0)] + [(math.sqrt((k + 0.5) / r_) * math.cos(2 * math.pi * (j + 0.5 * (k % 2)) / s_), math.sqrt((k + 0.5) / r_) * math.sin(2 * math.pi * (j + 0.5 * (k % 2)) / s_)) for k in range(r_) for j in range(s_)])
    stats(np.zeros(NV), "CHECK, 513 unseen rays, patent prescription")
    rmsc, rtc, _, _ = stats(x, "CHECK, 513 unseen rays, re-optimised       ")
    print("   by field height (waves, tilt removed), unseen rays: " + " ".join("%.4f" % v for v in rtc))
    D.PUP = keep; build(x)
    out = dict(D.P); mir = []
    for i, m in enumerate(M1):
        mm = dict(m); mm["t"] = (D.zv[i + 1] - D.zv[i]) if i < 5 else (D.Z_IMG - D.zv[5]); mir.append(mm)
    out["mirrors"] = mir; out["object_to_M1"] = D.zv[0]
    out["source"] = "DERIVED by blueprint/optics/reopt025.py (2026-12-09) from the first embodiment of US 6,033,079 by damped least squares over all radii, conics, aspheric terms and spacings at NA 0.25. This dossier's own prescription, not from any patent. Not toleranced, not checked for manufacturability."
    json.dump(out, open(D.HERE + "/hudyma_reopt_na025.json", "w"), indent=1)
