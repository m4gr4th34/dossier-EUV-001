#!/usr/bin/env python3
"""Stage 1c: the mask is not thin. A double-pass estimate of what its thickness costs.

An EUV mask is a mirror with a patterned absorber on top, lit at an angle.
Light passes the absorber on the way in, is reflected some way down inside the
mirror coating, and passes the absorber again on the way out. Model: the
absorber is a thin screen at its mid-height (complex transmission tau in the
lines, 1 in the gaps); between the two passes each diffracted wave travels a
distance 2 L at its own angle (L = half the absorber + the depth of the
effective mirror plane). So for a wave arriving at angle theta_i the reflected
order k has amplitude
   A_k = sum_m a_m a_(k-m) exp(i 2 pi / lambda * 2 L cos(theta_m)),  sin(theta_m) = sin(theta_i) + m lambda / p_mask.
With L = 0 this is the thin mask of aerial.py squared. The lines run across the
plane of incidence (the orientation that suffers shadowing); the dipole's poles
lie in that plane. Then Abbe summation as in aerial.py.

Scope: scalar; absorber optical constants (n = 0.95, k = 0.031), thickness
60 nm and mirror depth 40 nm are ASSUMED typical values, not sourced; the
coating reflects equally at all angles here (its fall-off is estimated
separately in D5); best focus only; one pattern; no resist."""
import math, cmath
import numpy as np
from aerial import source, LAM
def orders(theta_i_sin, p_mask, h=60.0, zeff=40.0, n=0.95, k=0.031, duty=0.5, M=9, thin=False):
    tau = cmath.exp(-2 * math.pi * k * h / LAM) * cmath.exp(-1j * 2 * math.pi * (1 - n) * h / LAM)
    a = {m: (duty + (1 - duty) * tau) if m == 0 else (1 - tau) * math.sin(math.pi * m * duty) / (math.pi * m) for m in range(-M, M + 1)}
    L = 0.0 if thin else h / 2 + zeff
    out = {}
    for kk in (-1, 0, 1):
        s = 0j
        for m in range(-M, M + 1):
            if abs(kk - m) > M: continue
            sm = theta_i_sin + m * LAM / p_mask
            if abs(sm) >= 1: continue
            s += a[m] * a[kk - m] * cmath.exp(1j * 2 * math.pi / LAM * 2 * L * math.sqrt(1 - sm * sm))
        out[kk] = s
    return out
def image(hp, NA, chief_deg, kind="dipole", flare=0.085, thin=False, **kw):
    p = 2 * hp; d = LAM / (p * NA); sx, sy = source(kind); Z = 0j; B = 0.0; bal = []
    for x, y in zip(sx, sy):
        A = orders(math.sin(math.radians(chief_deg)) + x * NA / 4, 4 * p, thin=thin, **kw)
        B += abs(A[0]) ** 2
        for nn in (-1, 1):
            if math.hypot(x + nn * d, y) <= 1.0:
                B += abs(A[nn]) ** 2
                Z += (A[0].conjugate() * A[1]) if nn == 1 else (A[0] * A[-1].conjugate())
                bal.append((x, abs(A[nn]) / abs(A[0])))
    C = 2 * abs(Z) / B * (1 - flare); shift = -math.atan2(Z.imag, Z.real) / (2 * math.pi) * p
    left = np.mean([b for x, b in bal if x < 0]); right = np.mean([b for x, b in bal if x > 0])
    return C, math.pi * C, shift, left, right
if __name__ == "__main__":
    print("Dipole illumination, 8.5% flare. 'thin' = the mask of aerial.py passed twice; 'thick' = 60 nm absorber, mirror plane 40 nm down.")
    for name, hp, NA, angles in (("first rung, 17 nm lines, NA 0.25", 17.0, 0.25, (4.0, 6.0)), ("second rung, 14.4 nm lines, NA 0.30", 14.4, 0.30, (6.0, 9.3)), ("second rung, 13 nm lines, NA 0.30", 13.0, 0.30, (6.0, 9.3))):
        print(name)
        C, N, S, l, r = image(hp, NA, angles[0], thin=True)
        print("   thin:               contrast %.2f  steepness %.2f" % (C, N))
        for ang in angles:
            C, N, S, l, r = image(hp, NA, ang)
            pole = math.degrees(math.asin(0.79 * NA / 4))
            print("   thick, %4.1f deg:     contrast %.2f  steepness %.2f  lines displaced %+.2f nm  side-beam strength from the two poles %.2f / %.2f  (rays at %.1f and %.1f deg)" % (ang, C, N, S, l, r, ang - pole, ang + pole))
        for ang in angles:
            C, N, S, l, r = image(hp, NA, ang, kind="dipole20")
            print("   thick, %4.1f deg, poles of 20%% fill (the case quoted in the paper): contrast %.2f  steepness %.2f  displaced %+.2f nm" % (ang, C, N, S))
        for h in (40.0, 80.0):
            C, N, S, l, r = image(hp, NA, angles[-1], h=h)
            print("   thick, %4.1f deg, absorber %2.0f nm: contrast %.2f  steepness %.2f  displaced %+.2f nm" % (angles[-1], h, C, N, S))
