#!/usr/bin/env python3
"""Chapter 2, chain 7 run 3 (ledger E41): DO THE TABLES' ERRORS REPEAT FROM ONE LAYER TO THE NEXT?

The overlay budget books each table's largest error in one exposure (0.19 nm) and then treats the two layers as unrelated (a factor
of the square root of two). But most of a table's error after it accelerates into a scan is the same every time: the same motion, the
same controller, the same error in the mass the feedforward assumes. Between two layers on one machine only what differs is seen.
Here blueprint/stage/flex.py is run at the design point of point17.py (0.30 m/s and 20 m/s2 at the wafer, four times that at the mask,
mass known to 0.03%, exposure from 16 ms after the end of acceleration) for six different noise seeds, and the moving-average error
(what overlay sees) is compared: each run's largest value (the row), the part common to all runs, and the largest difference between
two runs (what two layers see), for (a) the same mass error in both layers and (b) the mass error of opposite sign in the two layers
(recalibrated in between, the worst case) and (c) the mass error differing by 0.01% of the mass between the layers. Writes repeat17.results.json."""
import sys, os, json, hashlib, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import flex, design17 as DS
V, A, MASS, T0, SEEDS = 0.30, 20.0, 3e-4, 0.016, (1, 2, 3, 4, 5, 6)
def traces(base, ff):
    out = []
    for s in SEEDS:
        r = flex.run(ff_err=ff, notch_err=0.0, seed=s, **base); assert r["stable"]; j = r["i0"] + int(round(T0 * r["fs"])); out.append(r["ma"][j:] * 1e9)
    n = min(len(t) for t in out); return np.array([t[:n] for t in out])
if __name__ == "__main__":
    RES = {}; ok = True
    print("TABLE ERROR SEEN BY OVERLAY (moving average over the strip), from 16 ms after the end of acceleration, nm; six noise seeds")
    for name, base in (("wafer table", dict(DS.WAFER, v=V, amax=A)), ("mask table, at wafer scale", dict(DS.MASK, v=4 * V, amax=4 * A))):
        P = traces(base, MASS); N = traces(base, -MASS); Q = traces(base, MASS - 1e-4); each = float(np.abs(P).max()); common = float(np.abs(P.mean(0)).max())
        same = max(float(np.abs(P[i] - P[j]).max()) for i, j in itertools.combinations(range(len(SEEDS)), 2)); flip = max(float(np.abs(P[i] - N[j]).max()) for i in range(len(SEEDS)) for j in range(len(SEEDS))); near = max(float(np.abs(P[i] - Q[j]).max()) for i in range(len(SEEDS)) for j in range(len(SEEDS)) if i != j)
        RES[name] = dict(largest_one_exposure=round(each, 3), common_part=round(common, 3), two_layers_same_mass_error=round(same, 3), two_layers_opposite_mass_error=round(flip, 3), two_layers_mass_error_changed_by_0p01_percent=round(near, 3), booked_two_layers=round(2 ** 0.5 * 0.19, 3))
        print("   %-28s largest in one exposure %.3f (row: 0.19); the part common to all runs %.3f; between two layers: %.3f with the same mass error, %.3f if it differs by 0.01%% of the mass, %.3f if it changed sign in between (the budget books %.3f)" % (name, each, common, same, near, flip, 2 ** 0.5 * 0.19))
    w, m = RES["wafer table"], RES["mask table, at wafer scale"]; t = abs(w["largest_one_exposure"] - 0.188) < 0.01 and abs(m["largest_one_exposure"] - 0.189) < 0.01; ok &= t
    print("CHECK: the largest errors reproduce point17.py's 0.188 and 0.189 nm (three of these seeds there) -> %s" % ("PASS" if t else "FAIL"))
    RES["scan_group_two_layers"] = dict(booked=round(2 ** 0.5 * 0.38, 3), same_mass_error=round(w["two_layers_same_mass_error"] + m["two_layers_same_mass_error"], 3), changed_by_0p01_percent=round(w["two_layers_mass_error_changed_by_0p01_percent"] + m["two_layers_mass_error_changed_by_0p01_percent"], 3), opposite_mass_error=round(w["two_layers_opposite_mass_error"] + m["two_layers_opposite_mass_error"], 3))
    g = RES["scan_group_two_layers"]; print("THE SCAN GROUP between two layers, the two tables added linearly: booked %.3f; %.3f if the mass calibration is unchanged between the layers; %.3f if its error moved by 0.01%% of the mass; %.3f if it changed sign" % (g["booked"], g["same_mass_error"], g["changed_by_0p01_percent"], g["opposite_mass_error"]))
    RES["validation_ok"] = bool(ok); RES["script_sha256"] = hashlib.sha256(open(__file__, "rb").read()).hexdigest(); json.dump(RES, open(HERE + "/repeat17.results.json", "w"), indent=1, sort_keys=True); sys.exit(0 if ok else 1)
