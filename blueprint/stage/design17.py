#!/usr/bin/env python3
"""Chapter 2: the two tables of the 17 nm design, simulated at the DESIGN'S OWN parameters.

The fifth referee pass found that the overlay budget's stage rows came from runs at another speed,
acceleration and strip width, and were read at a threshold instead of at the settling time the
throughput budget books. This script runs blueprint/stage/flex.py at
  wafer table: 0.25 m/s, 20 m/s2, strip 1 mm           mask table: 1.0 m/s, 80 m/s2, strip 4 mm, error divided by 4
and reads, for points that ENTER the strip a given time after the end of acceleration, the largest
moving-average error (what overlay sees) and moving standard deviation (what blurs the image) from
that time on. Mass calibration = how well the feedforward knows the moving mass."""
import flex, numpy as np
WAFER = dict(v=0.25, amax=20.0, slit=1e-3, nwidth=0.1)
MASK = dict(m=10.0, v=1.0, amax=80.0, slit=4e-3, demag=4.0, nwidth=0.1)
TIMES = (0.010, 0.016, 0.020, 0.026)
def at(r, t0):
    j = r["i0"] + int(round(t0 * r["fs"])); return np.abs(r["ma"][j:]).max() * 1e9, r["msd"][j:].max() * 1e9
def table(name, base, seeds=(1, 2, 3)):
    print("%s" % name); out = {}
    for ff in (1e-3, 3e-4, 1e-4):
        for ne in (0.0, 0.01, -0.02):
            rs = [flex.run(ff_err=ff, notch_err=ne, seed=s, **base) for s in seeds]
            if not all(r["stable"] for r in rs): print("   mass to %.2f%%, notch %+.0f%%: UNSTABLE" % (100 * ff, 100 * ne)); continue
            vals = [(max(at(r, t)[0] for r in rs), max(at(r, t)[1] for r in rs)) for t in TIMES]; out[(ff, ne)] = vals
            print("   mass to %.2f%%, notch %+.0f%%: margin %2.0f deg, peak %.1f; error entering at 10/16/20/26 ms: %s nm (jitter %s nm); floor %.3f" % (
                100 * ff, 100 * ne, rs[0]["pm"], rs[0]["ms"], " / ".join("%.3f" % a for a, _ in vals), " / ".join("%.2f" % b for _, b in vals), max(r["ma_floor"] for r in rs) * 1e9))
    return out
if __name__ == "__main__":
    w = table("WAFER TABLE (0.25 m/s, 20 m/s2, 1 mm strip)", WAFER); m = table("MASK TABLE at wafer scale (1.0 m/s, 80 m/s2, 4 mm strip)", MASK)
