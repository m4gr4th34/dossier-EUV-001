#!/usr/bin/env python3
"""Chapter 2: the overlay budget of the 17 nm candidate, rebuilt on ONE convention (chain 4, run 4).

Fifth referee pass, finding 2: the v1.0 table mixed errors of one exposure with a target for two machines, mixed
maxima with standard deviations, and closed only after its target was moved and its allowances cut.
CONVENTION. Every row is the largest error - or three standard deviations, whichever its source gives - that ONE
exposure on ONE machine adds to the position of 17 nm lines on the wafer. Rows are taken as independent and add in
quadrature (that independence is itself a build test, BT-21). From the same rows:
  * two layers printed on the SAME machine differ by sqrt(2) x the total (nothing is assumed to cancel);
  * a SECOND machine adds its own fixed placement error (FIXED below), which no row above contains;
  * the plain sum is printed as the bound if nothing were independent.
TARGETS. The maker reports, for its 13 nm machine, targets of 0.8 nm on one machine and 0.9 nm between two (ledger
M4, R1: REPORTED, targets not measurements). Scaled by line width, 17/13, they are 1.05 and 1.18 nm. That scaling is
this dossier's choice. The budget is also shown against the unscaled 0.8 and 0.9.
Every row says where its number comes from: SIMULATED (a model in this repository), COMPUTED (a validated calculation
times an allowance), or ALLOWANCE (a specification this budget hands to a part). Nothing here is ASML's budget."""
import math
import numpy as np
SCALE = 17.0 / 13.0
TARGET_ONE, TARGET_TWO = 0.8 * SCALE, 0.9 * SCALE          # 1.05 and 1.18 nm
TARGET = TARGET_TWO                                        # the name older code uses
MASK_HEIGHT_NM = 11.0
ROWS = [  # name, nm, kind, specification on, ledger
 ("wafer table, when exposure starts",            0.19, "SIMULATED", "wafer stage: 300 Hz loop, 16 ms settling, mass to 0.03% (simulated: 0.18)", "E4, E19"),
 ("mask table, at wafer scale",                   0.19, "SIMULATED", "mask stage: same loop at 4x speed (simulated: 0.17)",                    "E4, E19"),
 ("wafer heating left after per-field correction",0.20, "SIMULATED", "cooling plates; heat removal matched to the dose within 5%",              "E5, E15, H9"),
 ("mirror heating, image and pattern",            0.11, "COMPUTED",  "heaters hold each mirror's load to its share (0.105, 0.033 and 0.028 in quadrature)", "H7, H8"),
 ("focus error sliding 17 nm lines",              0.03, "COMPUTED",  "46 nm of focus error x 0.6 thousandths",                                 "E13, E14"),
 ("unequal poles times focus error",              0.054,"COMPUTED",  "poles equal to 2% (computed for 34 nm lines; taken as the figure for 17)", "E22"),
 ("mirror drift between calibrations",            0.20, "ALLOWANCE", "per mirror 0.02-0.37 nm sideways, 0.04-0.17 nrad; sensors 4 pm",          "D8, G8"),
 ("wafer alignment",                              0.20, "ALLOWANCE", "alignment sensor and mark quality",                                      "G2"),
 ("mask height, 11 nm at the mask",               0.19, "ALLOWANCE", "mask clamp flatness and mask stage height",                              "G2"),
 ("wafer clamp",                                  0.20, "ALLOWANCE", "burl heights matched to 2.6 nm over 5 mm unless repeatable",             "E9"),
 ("mask heating left after correction",           0.20, "ALLOWANCE", "substrate 5 ppb/K, back-side cooling, temperature model",                "H6"),
 ("frame drift between alignments",               0.10, "ALLOWANCE", "0.5 m of 20 ppb/K frame, mean temperature held to 10 mK",                "B3, G6"),
 ("mask alignment, at wafer scale",               0.10, "ALLOWANCE", "0.4 nm at the mask",                                                     "E9"),
]
# what each machine adds that does not change: the placement of 17 nm lines along the strip after an offset, a rotation and a bow
# (imaging/distort17.py; nm, three standard deviations per machine; low and high over two assumed spectra of polishing error)
FIXED = dict(used_area=(0.55, 0.59),       # the mirror's 0.04 nm is its figure over all the area the strip uses (the blueprint's definition)
             every_footprint=(0.77, 0.81)) # harsher reading: 0.04 nm within every single beam footprint
WAS = {"mirror drift between calibrations": 0.28, "wafer alignment": 0.28, "mask height, 11 nm at the mask": 0.27, "frame drift between alignments": 0.15}   # the v1.0 allowances these replace
RUN3 = dict(  # nm; run 3's inputs, now used in the rows above
    drift_pattern_shift=0.0005, heat_pattern_shift=0.033, heat_image_shift_along_strip=0.105, heat_image_shift_offset=0.028,
    asbuilt_one_machine_1sigma=(0.213, 0.231), asbuilt_two_machines_3sigma=(0.90, 0.98))   # run 3's estimate (no image distortion, offset and rotation only); superseded by FIXED
def one_exposure(rows=None): return math.sqrt(sum(r[1] ** 2 for r in (rows or ROWS)))
def same_machine(rows=None): return math.sqrt(2) * one_exposure(rows)
def two_machines(fixed, rows=None): return math.sqrt(2 * one_exposure(rows) ** 2 + 2 * fixed ** 2)
def margin(total, target): return 100 * (1 - total / target)
if __name__ == "__main__":
    v = np.array([r[1] for r in ROWS]); q1 = one_exposure(); q2 = float(np.linalg.norm(v)); assert abs(q1 - q2) < 1e-12
    assert abs(ROWS[3][1] - math.sqrt(sum(RUN3[k] ** 2 for k in ("heat_image_shift_along_strip", "heat_pattern_shift", "heat_image_shift_offset")))) < 0.006
    assert abs(ROWS[8][1] - MASK_HEIGHT_NM * math.tan(math.radians(3.86)) / 4) < 0.006
    print("OVERLAY BUDGET, 17 nm candidate, one convention: each row the largest (or 3-sigma) error of ONE exposure on ONE machine, nm")
    for n_, x, k, s, l in ROWS: print("   %-46s %-5s  %-9s  %-80s %s" % (n_, ("%.3f" % x).rstrip("0").ljust(4, "0") if x < 0.1 else "%.2f" % x, k, s, l))
    var = v ** 2
    print("   one exposure, in quadrature: %.2f nm; as a plain sum %.2f nm" % (q1, v.sum()))
    for kind in ("SIMULATED", "COMPUTED", "ALLOWANCE"):
        sel = np.array([r[2] == kind for r in ROWS]); print("   %-9s %d rows, %.0f%% of the variance" % (kind, sel.sum(), 100 * var[sel].sum() / var.sum()))
    print("\nTWO LAYERS ON ONE MACHINE: sqrt(2) x %.3f = %.2f nm" % (q1, same_machine()))
    for name, t in (("scaled target %.2f nm" % TARGET_ONE, TARGET_ONE), ("the 13 nm machine's own 0.8 nm", 0.8)):
        print("   against %s: %+.0f%% to spare -> %s" % (name, margin(same_machine(), t), "CLOSES with the 20% rule" if margin(same_machine(), t) >= 20 else ("inside, but under the 20% rule" if margin(same_machine(), t) >= 0 else "DOES NOT CLOSE")))
    print("\nTWO MACHINES: each adds its fixed placement of 17 nm lines (after an offset, a rotation and a bow)")
    for label, (lo, hi) in (("0.04 nm over the area the strip uses", FIXED["used_area"]), ("0.04 nm within every beam footprint", FIXED["every_footprint"])):
        a, b = two_machines(lo), two_machines(hi)
        print("   %s: %.2f-%.2f nm per machine -> %.2f-%.2f nm; against %.2f: %+.0f%% to %+.0f%%; against 0.9: %+.0f%% to %+.0f%%" % (label, lo, hi, a, b, TARGET_TWO, margin(b, TARGET_TWO), margin(a, TARGET_TWO), margin(b, 0.9), margin(a, 0.9)))
    need = math.sqrt(max(0.0, (0.8 * TARGET_TWO) ** 2 / 2 - FIXED["used_area"][1] ** 2)); 
    print("   for two machines to close with 20%% to spare at %.2f nm, the changing errors of one exposure would have to total %.2f nm instead of %.2f, or the fixed part fall to %.2f nm per machine"
          % (TARGET_TWO, need, q1, math.sqrt(max(0.0, (0.8 * TARGET_TWO) ** 2 / 2 - q1 ** 2))))
    old = math.sqrt(sum((WAS.get(r[0], r[1])) ** 2 for r in ROWS)); print("\nWHAT WAS TIGHTENED to close on one machine: " + "; ".join("%s %.2f -> %.2f" % (k, w, dict((r[0], r[1]) for r in ROWS)[k]) for k, w in WAS.items()))
    print("   with the v1.0 allowances the same table gives %.2f nm per exposure and %.2f nm on one machine (%+.0f%% against %.2f)" % (old, math.sqrt(2) * old, margin(math.sqrt(2) * old, TARGET_ONE), TARGET_ONE))
    print("   not in a machine's budget: the mask's own pattern placement (the mask maker's; about 2 nm at the mask is 0.5 nm at the wafer)")
    print("\nMASK HEIGHT: %.0f nm x tan(3.86 deg) / 4 = %.3f nm" % (MASK_HEIGHT_NM, MASK_HEIGHT_NM * math.tan(math.radians(3.86)) / 4))
    print("FRAME: 0.5 m x 20 ppb/K x 10 mK = %.3f nm" % (0.5 * 20e-9 * 0.010 * 1e9))
    print("WAFER CLAMP: the earlier 0.73 urad for 0.285 nm scales to %.2f urad for 0.20 nm, burl heights matched to %.1f nm over 5 mm" % (0.73 * 0.20 / 0.285, 0.73e-6 * 0.20 / 0.285 * 5e-3 * 1e9))
    print("\nMASK HEAT (conduction through the 6.35 mm plate to a cooled back; conductivity 1.31 W/m.K, assumed)")
    k, d, A = 1.31, 6.35e-3, 0.104 * 0.132; duty = 96 * 0.136 / (3600 / 136.0)
    old = 6 * d / (k * 0.152 ** 2); print("   check against the dossier's earlier figure (6 W spread over the whole 152 mm plate): %.2f K (earlier: 1.3)" % old)
    print("   the light falls on the 104 x 132 mm pattern area, not the whole plate: %.3f K per watt; the mask is lit %.0f%% of the time" % (d / (k * A), 100 * duty))
    for name, lo, hi in (("counted backward from the wafer, half covered", 10.6, 18.4), ("counted forward from the doorway, half covered", 34.0, 41.0)):
        a, b = duty * lo, duty * hi; ta, tb = a * d / (k * A), b * d / (k * A)
        print("   %s: %.1f-%.1f W on average; front %.1f-%.1f K warmer than the back; at 5 ppb/K the field edge (52 mm) moves %.2f-%.2f nm at the wafer if nothing is corrected" % (name, a, b, ta, tb, 5e-9 * ta * 0.052 / 4 * 1e9, 5e-9 * tb * 0.052 / 4 * 1e9))
    print("   per kelvin: %.3f nm at the wafer" % (5e-9 * 0.052 / 4 * 1e9))
