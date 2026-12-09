#!/usr/bin/env python3
"""Chapter 2: the PROPOSED overlay budget for the 17 nm machine, and the heat and frame figures behind three of its rows.

Target: 1.18 nm between two machines - the same share of the line width as a 0.9 nm machine printing 13 nm lines
(0.9 x 17 / 13). That is this dossier's choice of target, not a published specification.
Every row says where its number comes from: SIMULATED (a time-domain or field model in this repository),
COMPUTED (a validated calculation times an allowance), or ALLOWANCE (a specification this budget hands to a part).
Nothing here is ASML's budget.

CHAIN 4, RUN 3 (2026-12-09): the fourth row below is SUPERSEDED and the table is rebuilt in run 4 on one convention.
RUN3 holds what replaces it. The table is a budget of errors that CHANGE; the fixed, as-built pattern shift of the
finest lines is not in it and by itself is 0.9 to 1.0 nm between two machines (imaging/shift17.py, ledger E24)."""
import math
import numpy as np
TARGET = 0.9 * 17 / 13
ROWS = [  # name, nm, kind, specification on, ledger
 ("wafer table, when exposure starts",            0.19, "SIMULATED", "wafer stage: 300 Hz loop, 16 ms settling, mass to 0.03%",        "E4, E19"),
 ("mask table, at wafer scale",                   0.19, "SIMULATED", "mask stage: same loop at 4x speed (simulated: 0.17)",            "E4, E19"),
 ("wafer heating left after per-field correction",0.20, "SIMULATED", "cooling plates 2.5 mm long either side of the strip",            "E5, E15"),
 ("pattern shift from lens errors that change",   0.28, "COMPUTED",  "drift 0.035, heat 0.035, wavefront sensor 0.02 nm",              "E13, E14"),
 ("focus error sliding other line widths",        0.23, "COMPUTED",  "46 nm of focus error x 5.1 thousandths (34 nm lines)",           "E13, E14"),
 ("mirror drift between calibrations",            0.28, "ALLOWANCE", "per mirror 0.03-0.5 nm sideways, 0.06-0.23 nrad",                "D8"),
 ("wafer alignment",                              0.28, "ALLOWANCE", "alignment sensor and mark quality",                             "G2"),
 ("mask height, 16 nm at the mask",               0.27, "ALLOWANCE", "mask clamp flatness and mask stage height",                      "G2"),
 ("wafer clamp",                                  0.20, "ALLOWANCE", "burl heights matched to 2.6 nm over 5 mm unless repeatable",     "E9"),
 ("mask heating left after correction",           0.20, "ALLOWANCE", "substrate 5 ppb/K, back-side cooling, temperature model",        "H6"),
 ("frame drift between alignments",               0.15, "ALLOWANCE", "0.5 m of 20 ppb/K frame held to 15 mK",                          "B3, H6"),
 ("mask alignment, at wafer scale",               0.10, "ALLOWANCE", "0.4 nm at the mask",                                             "E9"),
]
RUN3 = dict(  # nm; inputs for the rebuilt table of run 4
    drift_pattern_shift=0.0005,        # rigid mirror drift inside D8: pattern-dependent part (E23)
    heat_pattern_shift=0.033,          # every mirror using its whole heat share, upper loads (H7)
    heat_image_shift_along_strip=0.105,  # whole-image shift differing between middle and end of the strip, upper loads (H7)
    heat_image_shift_offset=0.028,     # the part an alignment removes if re-measured (H7)
    asbuilt_one_machine_1sigma=(0.213, 0.231),  # 17 nm lines, after an offset and a rotation per layer, two assumed spectra (E24)
    asbuilt_two_machines_3sigma=(0.90, 0.98))   # sqrt(2) x 3 x the line above (E24)
if __name__ == "__main__":
    v = np.array([r[1] for r in ROWS]); q1 = math.sqrt(sum(x * x for x in v)); q2 = float(np.linalg.norm(v)); assert abs(q1 - q2) < 1e-12
    print("PROPOSED OVERLAY BUDGET, 17 nm machine; target %.2f nm" % TARGET)
    for n_, x, k, s, l in ROWS: print("   %-46s %.2f  %-9s  %-58s %s" % (n_, x, k, s, l))
    var = v ** 2
    print("   in quadrature %.2f nm = %.0f%% of the target (%.0f%% to spare); as a plain sum %.2f nm = %.1f times the target" % (q1, 100 * q1 / TARGET, 100 * (1 - q1 / TARGET), v.sum(), v.sum() / TARGET))
    for kind in ("SIMULATED", "COMPUTED", "ALLOWANCE"):
        sel = np.array([r[2] == kind for r in ROWS]); print("   %-9s %d rows, %.0f%% of the variance" % (kind, sel.sum(), 100 * var[sel].sum() / var.sum()))
    print("   against the 0.9 nm of a 13 nm machine the same rows would leave %.0f%% to spare" % (100 * (1 - q1 / 0.9)))
    print("   not in a machine-to-machine budget: the mask's own pattern placement (the mask maker's; about 2 nm at the mask is 0.5 nm at the wafer)")
    print("\nMASK HEIGHT: 16 nm x tan(3.86 deg) / 4 = %.3f nm" % (16 * math.tan(math.radians(3.86)) / 4))
    print("FRAME: 0.5 m x 20 ppb/K x 15 mK = %.3f nm" % (0.5 * 20e-9 * 0.015 * 1e9))
    print("WAFER CLAMP: the earlier 0.73 urad for 0.285 nm scales to %.2f urad for 0.20 nm, burl heights matched to %.1f nm over 5 mm" % (0.73 * 0.20 / 0.285, 0.73e-6 * 0.20 / 0.285 * 5e-3 * 1e9))
    print("\nMASK HEAT (conduction through the 6.35 mm plate to a cooled back; conductivity 1.31 W/m.K, assumed)")
    k, d, A = 1.31, 6.35e-3, 0.104 * 0.132; duty = 96 * 0.136 / (3600 / 136.0)
    old = 6 * d / (k * 0.152 ** 2); print("   check against the dossier's earlier figure (6 W spread over the whole 152 mm plate): %.2f K (earlier: 1.3)" % old)
    print("   the light falls on the 104 x 132 mm pattern area, not the whole plate: %.3f K per watt; the mask is lit %.0f%% of the time" % (d / (k * A), 100 * duty))
    for name, lo, hi in (("counted backward from the wafer, half covered", 10.6, 18.4), ("counted forward from the doorway, half covered", 34.0, 41.0)):
        a, b = duty * lo, duty * hi; ta, tb = a * d / (k * A), b * d / (k * A)
        print("   %s: %.1f-%.1f W on average; front %.1f-%.1f K warmer than the back; at 5 ppb/K the field edge (52 mm) moves %.2f-%.2f nm at the wafer if nothing is corrected" % (name, a, b, ta, tb, 5e-9 * ta * 0.052 / 4 * 1e9, 5e-9 * tb * 0.052 / 4 * 1e9))
    print("   per kelvin: %.3f nm at the wafer" % (5e-9 * 0.052 / 4 * 1e9))
    print("\nWAFER COOLING PLATES: dose 200 J/m2 x 0.25 m/s = %.0f W per metre of strip; two plates 2.5 mm long: %.0f W/m2 each; at 1,800 W/m2.K they sit %.1f K below the wafer" % (200 * 0.25, 200 * 0.25 / 2 / 2.5e-3, 200 * 0.25 / 2 / 2.5e-3 / 1800))
    print("\nMIRROR HEAT, an order-of-magnitude bound only: a warm patch absorbing P raises a bump of about (1 + 0.17) x expansion x P / (pi x conductivity)")
    c = 1.17 / (math.pi * 1.31)
    print("   = %.3f nm per watt at 1 ppb/K. Budget for heat: 0.035 nm of wavefront = 0.0175 nm of surface." % (c * 1e-9 * 1e9))
    print("   so the heat that is NOT balanced by the heaters must stay under %.2f W at 1 ppb/K if none of the bump can be adjusted out, %.1f W if nine tenths can" % (0.0175 / c, 0.175 / c))
    print("   the first projection mirror absorbs 3-12 W while exposing (H5), %.1f-%.1f W on average; at a slope of 1.6 ppb/K2, 1 ppb/K means holding the surface within %.1f K of its zero-expansion temperature" % (3 * duty, 12 * duty, 1 / 1.6))
