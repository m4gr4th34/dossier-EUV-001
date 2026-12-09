#!/usr/bin/env python3
"""Stage 8, second pass: fit ONE consistent machine to both published throughputs.

ASML's NXE:3400C page gives >= 170 wafers/hour at 20 mJ/cm2 and >= 135 at 30.
Model of a wafer: swap + 96 fields x (scan + turnaround + settle), with
  scan       = (33 mm field + 2 mm slit) / v
  turnaround = 2 v / a + t_jerk        (stop and come back at acceleration a)
and the light-limited assumption v(30) = v(20) / 1.5 (same watts at the wafer).
Two throughputs, two unknowns: the scan speed and the swap time. Everything
else is an assumption, varied below. This replaces the simpler estimate of
ledger K3 (equal non-exposing time at both doses), which the second referee
pass showed to be inconsistent with the turnaround model of H2.
Scope: light-limited at BOTH doses (not established); 96 full fields;
acceleration, jerk time and settling are assumed; 250 W at the doorway."""
import math
def fit(a=15.0, tj=0.010, settle=0.016, L=0.035, fields=96, w170=170.0, w135=135.0, step=False):
    T1, T2 = 3600 / w170, 3600 / w135
    t_step = 2 * math.sqrt(0.026 / a) if step else 0.0          # the 26 mm sideways move to the next field, done during the turnaround
    f = lambda v: fields * (L / v + max(2 * v / a, t_step) + tj + settle)
    lo, hi = 0.05, 1.0                          # solve f(v/1.5) - f(v) = T2 - T1 for v by bisection
    g = lambda v: f(v / 1.5) - f(v) - (T2 - T1)
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if g(mid) > 0: lo = mid
        else: hi = mid
    v = 0.5 * (lo + hi); swap = T1 - f(v)
    P = 200.0 * v * 0.026                       # J/m2 x m/s x slit length = watts on the wafer while exposing
    return v, swap, P, 100 * P / 250.0
if __name__ == "__main__":
    print("Model A: dead time between fields = scan reversal only (depends on speed)")
    print("accel  jerk-time settle   ->  speed at 20 mJ  swap    watts at wafer  share of 250 W")
    for a, tj, st in ((15, 0.010, 0.016), (20, 0.010, 0.016), (30, 0.010, 0.016)):
        v, swap, P, share = fit(a, tj, st)
        print("%4.0f   %5.0f ms   %3.0f ms  ->  %.3f m/s      %5.2f s   %.2f W        %.2f%%" % (a, tj * 1e3, st * 1e3, v, swap, P, share))
    print("Model B (third referee pass): the 26 mm sideways step, 2 sqrt(d/a), is longer than the reversal and does not depend on dose")
    for a, tj, st in ((15, 0.010, 0.016), (20, 0.010, 0.016), (30, 0.010, 0.016)):
        v, swap, P, share = fit(a, tj, st, step=True)
        print("%4.0f   step %3.0f ms, reversal %3.0f ms  ->  %.3f m/s      %5.2f s   %.2f W        %.2f%%" % (a, 2e3 * math.sqrt(0.026 / a), 2e3 * v / a, v, swap, P, share))
    print("Published throughputs are lower bounds; +-2 wafers/hour on either moves the share by about 0.05 points.")
    print("Honest range across both models: 0.49-0.64% of 250 W, 0.24-0.31 m/s, 1.2-1.6 W.")
