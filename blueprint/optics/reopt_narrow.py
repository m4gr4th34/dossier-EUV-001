#!/usr/bin/env python3
"""Stage 1, fourth pass (after the fourth referee): the same re-optimisation on a narrower ring.

The fourth referee pass showed that reopt025.py's stall is a trade against the
width of the ring field, not a wall: with the same 49 variables and merit, a
stock scipy solver reaches about 0.1 nm when the ring is narrowed. This script
repeats that for ring widths of 2.0, 1.5 and 1.0 mm at the wafer, checks each
result on 513 rays the optimiser never saw, and writes the 1.0 mm prescription
to hudyma_reopt_na025_ring1mm.json for the independent tracer.
It does not rewrite hudyma_reopt_na025.json. Run from this directory."""
import sys, json, math, copy
import numpy as np
from scipy.optimize import least_squares
import reopt025 as R
D = R.D; LAM = R.LAM
def pupil(r_, s_):
    return np.array([(0.0, 0.0)] + [(math.sqrt((k + 0.5) / r_) * math.cos(2 * math.pi * (j + 0.5 * (k % 2)) / s_), math.sqrt((k + 0.5) / r_) * math.sin(2 * math.pi * (j + 0.5 * (k % 2)) / s_)) for k in range(r_) for j in range(s_)])
if __name__ == "__main__":
    for lo, hi in ((116.0, 124.0), (117.0, 123.0), (118.0, 122.0)):
        D.FIELDS = np.linspace(lo, hi, 9); D.PUP = pupil(8, 16)
        sol = least_squares(R.resid, np.zeros(R.NV), method="trf", x_scale="jac", diff_step=1e-3, xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=2000)
        D.FIELDS = np.linspace(lo, hi, 17); D.PUP = pupil(16, 32)
        W, tele, hits, p, d = D.opd(R.build(sol.x)); n = len(D.PUP)
        A = np.stack([np.ones(n), D.PUP[:, 0], D.PUP[:, 1]], 1); Wt = np.array([w - A @ np.linalg.lstsq(A, w, rcond=None)[0] for w in W])
        rms = np.sqrt((Wt ** 2).mean(1)); M1 = R.build(sol.x); g, where = D.clearance(M1, hits, p)
        print("ring %.1f mm wide at the wafer: %d evaluations (%s); on 513 unseen rays at 17 field heights RMS %.3f-%.3f nm (mean %.3f); clearance %.1f mm; telecentricity <= %.0f urad" % ((hi - lo) / 4, sol.nfev, sol.message[:28], rms.min(), rms.max(), rms.mean(), g, np.abs(tele).max()))
        if hi - lo == 4.0:
            out = dict(D.P); mir = []
            for i, m in enumerate(M1):
                mm = dict(m); mm["t"] = (D.zv[i + 1] - D.zv[i]) if i < 5 else (D.Z_IMG - D.zv[5]); mir.append(mm)
            out["mirrors"] = mir; out["object_to_M1"] = D.zv[0]; out["object_heights_mm"] = [118.0, 120.0, 122.0]
            out["source"] = "DERIVED by blueprint/optics/reopt_narrow.py (2026-12-09) from the first embodiment of US 6,033,079: all radii, conics, aspheric terms and spacings re-optimised at NA 0.25 for a ring field 1.0 mm wide at the wafer (object heights 118-122 mm). This dossier's own prescription, not from any patent. Not toleranced, not checked for manufacturability."
            json.dump(out, open(D.HERE + "/hudyma_reopt_na025_ring1mm.json", "w"), indent=1)
