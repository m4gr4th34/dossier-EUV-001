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
# Chain 6 run 1 (ledger U1-U5): a second pair of targets, carried BESIDE the strict pair and never in place of it until the
# author rules. The strict pair above is scaled from the maker's NEWEST 13 nm machine. The 'useful' pair is what the maker
# specified for the machine it sold for 16 nm lines and described as supporting 7 nm logic (NXE:3350B: under 1.5 nm on one
# machine, under 2.5 nm matched; REPORTED), taken as it stands with no scaling up to 17 nm.
TARGET_USEFUL_ONE, TARGET_USEFUL_TWO = 1.5, 2.5
MASK_HEIGHT_NM = 11.0
ROWS = [  # name, nm, kind, specification on, ledger
 ("wafer table, when exposure starts",            0.19, "SIMULATED", "wafer stage: 300 Hz loop, 16 ms settling, mass to 0.03% (simulated: 0.18)", "E4, E19"),
 ("mask table, at wafer scale",                   0.19, "SIMULATED", "mask stage: same loop at 4x speed (simulated: 0.17)",                    "E4, E19"),
 ("wafer heating left after per-field correction",0.20, "SIMULATED", "cooling plates; heat removal matched to the dose within 5%",              "E5, E15, H9"),
 ("mirror heating, image and pattern",            0.11, "COMPUTED",  "heaters hold each mirror's load to its share (0.105, 0.033 and 0.028 in quadrature)", "H7, H8"),
 ("focus error sliding 17 nm lines",              0.03, "COMPUTED",  "46 nm of focus error x 0.6 thousandths",                                 "E13, E14"),
 ("unequal poles times focus error",              0.054,"COMPUTED",  "poles equal to 2% (computed for 34 nm lines; taken as the figure for 17)", "E22"),
 ("mirror drift between calibrations",            0.20, "ALLOWANCE", "per mirror 0.02-0.36 nm sideways, 0.04-0.16 nrad; sensors 4 pm",          "D8, G8"),
 ("wafer alignment",                              0.20, "ALLOWANCE", "alignment sensor and mark quality",                                      "G2"),
 ("mask height, 11 nm at the mask",               0.19, "ALLOWANCE", "mask clamp flatness and mask stage height",                              "G2"),
 ("wafer clamp",                                  0.20, "ALLOWANCE", "burl heights matched to 2.6 nm over 5 mm unless repeatable",             "E9"),
 ("mask heating left after correction",           0.20, "ALLOWANCE", "substrate 5 ppb/K, back-side cooling, temperature model",                "H6"),
 ("frame drift between alignments",               0.10, "ALLOWANCE", "0.5 m of 20 ppb/K frame, mean temperature held to 10 mK",                "B3, G6"),
 ("mask alignment, at wafer scale",               0.10, "ALLOWANCE", "0.4 nm at the mask",                                                     "E9"),
]
# ---- ACROSS THE SCAN (chain 5, run 2; sixth referee pass, findings 2 and 4). The same convention, for a feature whose position
# across the scan matters (a coarse feature: the 17 nm lines run across the scan and have no position of their own in that direction).
# Each row is the counterpart of the scan row of the same name; the numbers come from budget/crossrows17.py unless they are allowances.
SCALE_SENSOR = 0.05 / math.sqrt(2)   # nm at the arc's ends: an image sensor repeatable to 0.05 nm read at both ends of the arc gives the scale to 0.035 nm there
SCALE_HEAT = 0.080                   # nm: what a step of every mirror's heat by its steadiness figure develops in the 28 s between two measurements (heat/mask17.py, the larger of the two load cases)
SCALE_ROW = 0.09                     # the two in quadrature
CROSS_ROWS = [
 ("wafer table, after the sideways step",          0.19, "SIMULATED", "26 mm step between fields at 20 m/s2, 16 ms settling, mass to 0.03% (simulated: 0.19)", "E19, E29"),
 ("mask table, standing error",                    0.04, "SIMULATED", "the mask table does not step sideways (simulated: 0.03)",                 "E19, E29"),
 ("wafer heating left after per-field correction", 0.07, "SIMULATED", "the cross-scan part of the same residual (simulated: 0.06-0.07; straight strip)", "E5, H9, E29"),
 ("mirror heating, shape left when scale is removed", 0.21, "COMPUTED", "each mirror's heat held to its steadiness figure (0.11 at the low loads)",   "H10, H11"),
 ("mirror heating, scale between measurements",    0.09, "COMPUTED",  "scale measured through the optics at every wafer, sensor to 0.05 nm (measured once a lot: 0.37-0.44)", "H10, H11"),
 ("focus error",                                   0.00, "COMPUTED",  "central ray square to the wafer; the poles lie along the scan",           "E29"),
 ("mirror drift between calibrations",             0.18, "COMPUTED",  "the same per-mirror tolerances, all five movements of each mirror",       "D8, G8, E29"),
 ("wafer alignment",                               0.20, "ALLOWANCE", "alignment sensor and mark quality",                                      "G2"),
 ("mask height, 11 nm at the mask",                0.08, "COMPUTED",  "a height error is a change of scale: 0.19 x sin(25.7 deg) at the arc's ends", "G2, E29"),
 ("wafer clamp",                                   0.20, "ALLOWANCE", "burl heights matched to 2.6 nm over 5 mm unless repeatable",             "E9"),
 ("mask heating left after correction",            0.20, "ALLOWANCE", "substrate 5 ppb/K, back-side cooling, temperature model",                "H6"),
 ("frame drift between alignments",                0.10, "ALLOWANCE", "0.5 m of 20 ppb/K frame, mean temperature held to 10 mK",                "B3, G6"),
 ("mask alignment, at wafer scale",                0.10, "ALLOWANCE", "0.4 nm at the mask",                                                     "E9"),
]
# ROWS THAT SHARE A CAUSE (sixth referee pass, finding 4). Quadrature assumes the rows are independent. These groups share a cause, and
# no model here shows them independent; added linearly inside a group they give the bound. The two tables are NOT grouped: each table's
# error comes from its own mass calibration, two separate numbers with no common cause.
GROUPS = {"heat (the same light heats wafer, mask and mirrors)": ("wafer heating", "mirror heating", "mask heating"),
          "frame temperature (mirror drift and frame)": ("mirror drift", "frame drift"),
          "focus (both rows scale with the focus error)": ("focus error", "unequal poles")}
def grouped(rows, groups=None, between="random"):
    """Two layers on one machine with the rows of each group added linearly. between='random': the group's error is unrelated in the
    two layers (sqrt 2 applies to it); between='same': it has the same sign in both layers, so the layers differ by at most one group sum."""
    groups = GROUPS if groups is None else groups; used = set(); s_ind = 0.0; s_grp = []
    for g, keys in groups.items():
        m = [r for r in rows if any(r[0].startswith(k) for k in keys)]; used |= set(r[0] for r in m); s_grp.append(sum(r[1] for r in m))
    s_ind = sum(r[1] ** 2 for r in rows if r[0] not in used)
    if between == "random": return math.sqrt(2 * (s_ind + sum(g * g for g in s_grp)))
    return math.sqrt(2 * s_ind + sum(g * g for g in s_grp))
# what is left between two layers on ONE machine when they carry different patterns (imaging/unlike17.py; nm, 3 sigma along the strip,
# after each layer's own offset and rotation; low and high over the two assumed spectra)
UNLIKE = {"17 nm lines over 34 nm lines": (0.06, 0.07), "17 nm lines over a coarse feature": (0.50, 0.58)}
def with_fixed(changing, fixed): return math.hypot(changing, fixed)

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
    import json, os
    CR = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/crossrows17.results.json')); cr = dict((r[0], r[1]) for r in CROSS_ROWS)
    assert abs(cr["wafer table, after the sideways step"] - CR["wafer_table_x"]) < 0.006 and cr["mask table, standing error"] >= CR["mask_table_x"] and abs(cr["mask table, standing error"] - CR["mask_table_x"]) < 0.011
    assert max(v_[1] for v_ in CR["wafer_heat"].values()) <= cr["wafer heating left after per-field correction"] + 0.004
    mh = CR["mirror_heat"]; assert abs(cr["mirror heating, shape left when scale is removed"] - max(mh["coarse_cross_shape"])) < 0.006 and abs(cr["mirror drift between calibrations"] - CR["drift_x_total"]) < 0.006
    assert abs(SCALE_HEAT - max(mh["scale_per_wafer"])) < 0.0006 and abs(SCALE_ROW - math.hypot(SCALE_HEAT, SCALE_SENSOR)) < 0.006 and abs(cr["mirror heating, scale between measurements"] - SCALE_ROW) < 1e-9
    assert abs(cr["mask height, 11 nm at the mask"] - CR["mask_height_x"]) < 0.006 and CR["focus_x"] < 0.001 and abs(ROWS[6][1] - CR["drift_y_total"]) < 0.006
    assert max(CR["mirror_heat"]["lines_scan"]) <= ROWS[3][1]      # the direct figure for 17 nm lines along the scan is inside the row computed from the fitted terms
    for kind in ("SIMULATED", "COMPUTED", "ALLOWANCE"):
        sel = np.array([r[2] == kind for r in ROWS]); print("   %-9s %d rows, %.0f%% of the variance" % (kind, sel.sum(), 100 * var[sel].sum() / var.sum()))
    print("\nTWO LAYERS ON ONE MACHINE: sqrt(2) x %.3f = %.2f nm" % (q1, same_machine()))
    for name, t in (("scaled target %.2f nm" % TARGET_ONE, TARGET_ONE), ("the 13 nm machine's own 0.8 nm", 0.8)):
        print("   against %s: %+.0f%% to spare -> %s" % (name, margin(same_machine(), t), "CLOSES with the 20% rule" if margin(same_machine(), t) >= 20 else ("inside, but under the 20% rule" if margin(same_machine(), t) >= 0 else "DOES NOT CLOSE")))
    c = np.array([r[1] for r in CROSS_ROWS]); qc = one_exposure(CROSS_ROWS)
    print("\nACROSS THE SCAN, a feature whose sideways position matters; same convention, nm")
    for n_, x, k, s, l in CROSS_ROWS: print("   %-50s %-5s  %-9s  %-80s %s" % (n_, "%.2f" % x, k, s, l))
    print("   one exposure, in quadrature: %.2f nm; as a plain sum %.2f nm; two layers on one machine: %.2f nm, %+.1f%% against %.2f" % (qc, c.sum(), same_machine(CROSS_ROWS), margin(same_machine(CROSS_ROWS), TARGET_ONE), TARGET_ONE))
    low = [(r[0], round(min(mh["coarse_cross_shape"]), 2) if r[0].startswith("mirror heating, shape") else r[1]) + r[2:] for r in CROSS_ROWS]
    print("   at the low end of the absorbed-power bracket (mirror-heat shape row %.2f): %.2f nm, %+.1f%%" % (min(mh["coarse_cross_shape"]), same_machine(low), margin(same_machine(low), TARGET_ONE)))
    lot = [(r[0], math.hypot(max(mh["scale_per_lot"]), SCALE_SENSOR) if r[0].startswith("mirror heating, scale") else r[1]) + r[2:] for r in CROSS_ROWS]
    print("   if the scale is measured once a lot instead of at every wafer (scale row %.2f instead of %.2f): %.2f nm, %+.1f%%" % (math.hypot(max(mh["scale_per_lot"]), SCALE_SENSOR), SCALE_ROW, same_machine(lot), margin(same_machine(lot), TARGET_ONE)))
    need_ = math.sqrt((0.8 * TARGET_ONE) ** 2 / 2 - (qc ** 2 - cr["mirror heating, shape left when scale is removed"] ** 2)); print("   the mirror-heat shape row could be as large as %.2f nm before the 20%% is lost" % need_)
    print("\nROWS THAT SHARE A CAUSE added linearly inside each group (two layers on one machine, nm; target %.2f)" % TARGET_ONE)
    for label, rows_ in (("along the scan", ROWS), ("across the scan", CROSS_ROWS)):
        ind = same_machine(rows_); print("   %s: independent %.2f (%+.0f%%)" % (label, ind, margin(ind, TARGET_ONE)))
        for g, keys in GROUPS.items():
            t_ = grouped(rows_, {g: keys}); print("      %-52s %.2f (%+.0f%%)" % (g + ":", t_, margin(t_, TARGET_ONE)))
        ta, tb = grouped(rows_), grouped(rows_, between="same")
        print("      all three groups: %.2f (%+.0f%%); if each group's error has the same sign in both layers: %.2f (%+.0f%%)" % (ta, margin(ta, TARGET_ONE), tb, margin(tb, TARGET_ONE)))
    print("\nUNLIKE PATTERNS ON ONE MACHINE (along the scan): the mirrors' fixed error does not cancel between two layers of different patterns")
    for name, (lo, hi) in UNLIKE.items():
        a_, b_ = with_fixed(same_machine(), lo), with_fixed(same_machine(), hi); print("   %-36s fixed %.2f-%.2f nm -> %.2f-%.2f nm in all, %+.0f%% to %+.0f%%" % (name + ":", lo, hi, a_, b_, margin(b_, TARGET_ONE), margin(a_, TARGET_ONE)))
    print("\nTWO MACHINES (a stated LIMIT since the author's ruling of 2026-12-09, not part of the claim): each adds its fixed placement of 17 nm lines (after an offset, a rotation and a bow)")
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
    k, d, A = 1.31, 6.35e-3, 0.104 * 0.132; duty = 96 * (0.03696 / 0.25) / (3600 / 130.4)      # lit while a field is scanned: 36.96 mm at 0.25 m/s, 96 fields, 130.4 wafers/hour
    old = 6 * d / (k * 0.152 ** 2); print("   check against the dossier's earlier figure (6 W spread over the whole 152 mm plate): %.2f K (earlier: 1.3)" % old)
    print("   the light falls on the 104 x 132 mm pattern area, not the whole plate: %.3f K per watt; the mask is lit %.0f%% of the time" % (d / (k * A), 100 * duty))
    for name, lo, hi in (("counted backward from the wafer, half covered", 10.6, 18.4), ("counted forward from the doorway, half covered", 34.0, 41.0)):
        a, b = duty * lo, duty * hi; ta, tb = a * d / (k * A), b * d / (k * A)
        print("   %s: %.1f-%.1f W on average; front %.1f-%.1f K warmer than the back; at 5 ppb/K the field edge (52 mm) moves %.2f-%.2f nm at the wafer if nothing is corrected" % (name, a, b, ta, tb, 5e-9 * ta * 0.052 / 4 * 1e9, 5e-9 * tb * 0.052 / 4 * 1e9))
    print("   per kelvin: %.3f nm at the wafer" % (5e-9 * 0.052 / 4 * 1e9))
