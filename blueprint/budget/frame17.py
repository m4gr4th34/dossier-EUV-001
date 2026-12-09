#!/usr/bin/env python3
"""Chapter 2 rework: sensor and frame specifications DERIVED from the mirror tolerances, and a calibration interval.

Fifth referee pass, finding 8: sensors of 0.01 nm and a frame held to 15 mK were stated without being derived; two
0.01 nm sensors 0.3 m apart already carry 0.047 nrad of noise against a 0.06 nrad tolerance. Here each mirror's drift
tolerance (D8: 24 motions sharing one 0.28 nm overlay share) is split three ways in quadrature - position sensors, the
frame the sensors stand on, and what the mirror servo leaves - and turned into numbers for each.
These are this dossier's PROPOSED specifications. Nothing here shows that such sensors or such a frame can be made.
Scope: one tilt axis and two translations per mirror (the motions the tracer has); tilt sensed by two sensors across the
beam footprint; frame expansion coefficient and the path between sensor mounts are assumed; drift rate is an allowance."""
import sys, math
HERE = __file__.rsplit('/', 1)[0] if '/' in __file__ else '.'
sys.path.insert(0, HERE + '/../optics')
sys.path.insert(0, HERE)
import overlay17 as OV
D8_SHARE = 0.9 / math.sqrt(10) / math.sqrt(24)       # nm of image shift each motion was allowed in D8 (a 0.28 nm row shared among 24 motions)
ROW = dict((r[0], r[1]) for r in OV.ROWS)["mirror drift between calibrations"]   # the overlay table's row, tightened to 0.20 nm in run 4
SHARE = ROW / math.sqrt(24)
FOOT = [47, 68, 34, 67, 30, 117]                     # mm, beam footprint radius of one field point on each mirror (ray trace: the outermost ring of rays, 0.97 of the marginal ray)
WPH = 130.4                                          # wafers/hour of the reworked light budget (G11)
FRAME_PPB, FRAME_PATH, LOT_MIN = 20.0, 0.5, 25 / WPH * 60
def save(name, res):
    """Write the headline results beside the script, with the script's own hash, so blueprint/consistency.py can check the text against them without re-running the model."""
    import json, hashlib
    res = dict(res); res["script_sha256"] = hashlib.sha256(open(__file__, 'rb').read()).hexdigest()
    json.dump(res, open(HERE + '/' + name, 'w'), indent=1, sort_keys=True)
def tolerances(share=None):
    import tolerance_ring1mm as T
    share = SHARE if share is None else share; out = []
    for i in range(6):
        t = abs(T.added({i: (1e-6, 0, 0)})[2]); s = abs(T.added({i: (0, 1e-3, 0)})[2]); a = abs(T.added({i: (0, 0, 1e-3)})[2])
        out.append((share / t * 1e3, share / s * 1e3, share / a * 1e3))      # nrad, nm, nm
    return out
if __name__ == "__main__":
    told = tolerances(D8_SHARE); tol = [tuple(x * SHARE / D8_SHARE for x in t) for t in told]; ok = True; print("VALIDATION of frame17.py")
    t1 = abs(told[5][0] - 0.0597) < 0.001 and abs(told[5][1] - 0.032) < 0.001; print("1. the last mirror's tolerances at D8's share, recomputed from the ray trace: tilt %.4f nrad, sideways %.4f nm (D8: 0.0597 and 0.032) -> %s" % (told[5][0], told[5][1], "PASS" if t1 else "FAIL")); ok &= t1
    ref = math.sqrt(2) * 0.01 / 0.3; t2 = abs(ref - 0.047) < 0.001; print("2. the referee's figure: two 0.01 nm sensors 0.3 m apart read tilt to %.3f nrad -> %s" % (ref, "PASS" if t2 else "FAIL")); ok &= t2
    print("ALL PASS" if ok else "VALIDATION FAILED"); 
    if not ok: sys.exit(1)
    third = 1 / math.sqrt(3)
    print("\nThe mirror-drift row of the overlay table is %.2f nm (it was 0.28 in D8): every tolerance below is %.2f of D8's." % (ROW, SHARE / D8_SHARE))
    print("PER MIRROR, each tolerance split in three (sensors, frame, servo), in quadrature")
    worst_s = 1e9; worst_f = 1e9
    for i, (t, s, a) in enumerate(tol):
        B = 2 * FOOT[i] * 1e-3; sens_tilt = t * 1e-9 * third * B / math.sqrt(2) * 1e12; frame = t * 1e-9 * third * B * 1e12; sens = min(sens_tilt, s * third * 1e3, a * third * 1e3)
        worst_s = min(worst_s, sens); worst_f = min(worst_f, frame)
        print("   M%d: tilt %.3f nrad, sideways %.3f nm, along the axis %.2f nm; two sensors %.0f mm apart must each hold %.1f pm for the tilt (sideways alone would allow %.0f pm, axial %.0f pm); their mounts on the frame must not move against each other by more than %.1f pm"
              % (i + 1, t, s, a, B * 1e3, sens_tilt, s * third * 1e3, a * third * 1e3, frame))
    dT = worst_f * 1e-12 / (FRAME_PPB * 1e-9 * FRAME_PATH) * 1e3
    print("\nSENSORS: %.1f pm at each mirror's edge, held over a calibration interval (drift included), on every mirror - not the 10 pm stated before the fifth referee pass" % worst_s)
    print("FRAME: %.1f pm between a mirror's sensor mounts; over %.1f m of frame at %.0f ppb/K that is a temperature difference steady to %.2f mK (%.2f mK at 10 ppb/K) - not the 15 mK stated before, which is a limit on the frame's mean temperature for a different row"
          % (worst_f, FRAME_PATH, FRAME_PPB, dT, 2 * dT))
    print("CALIBRATION: the image position is re-measured through the optics once per lot of 25 wafers, every %.1f minutes at 130 wafers/hour; temperature differences in the frame may then wander at up to %.1f mK per hour, and each sensor may drift %.0f pm per hour"
          % (LOT_MIN, dT / (LOT_MIN / 60), worst_s / (LOT_MIN / 60)))
    print("   per wafer instead (%.0f s): %.0f mK per hour and %.0f pm per hour" % (3600 / WPH, dT / (1 / WPH), worst_s / (1 / WPH)))
    save("frame17.results.json", dict(sensor_pm=round(worst_s, 1), mounts_pm=round(worst_f, 1), frame_mK=round(dT, 2), lot_min=round(LOT_MIN, 1), frame_mK_per_hour=round(dT / (LOT_MIN / 60), 1), sensor_pm_per_hour=round(worst_s / (LOT_MIN / 60)), tolerances=[[round(x, 4) for x in t] for t in tol]))
