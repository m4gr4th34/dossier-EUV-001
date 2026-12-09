#!/usr/bin/env python3
"""Stage 1b: does the design print its lines? A scalar aerial-image estimate.

Equal lines and spaces of half-pitch hp, imaged by a pupil of numerical
aperture NA at 13.5 nm. Abbe's method: each point of the illumination gives a
coherent image; images from different points add in intensity. The mask is
thin and binary (orders 0 and +-1 with amplitudes 1/2 and 1/pi). For these
pitches only two orders fit in the pupil at once, so each source point gives
  I(x) = a0^2 + a1^2 + 2 a0 a1 cos(2 pi x / p + phase difference),
and the whole image follows from one complex sum.

Then three things real optics add: flare (a uniform haze), wavefront error
(random smooth phase maps of a given RMS over the pupil, piston and tilt
removed), and stage blur. Output: contrast, NILS (the slope measure resist
people use; above about 2 is comfortable, below about 1.5 poor), and how far
the wavefront error moves the printed lines.

Scope: scalar, thin mask (no shadowing at the mask's 6-9 degree angle), no
resist, no polarisation, random low-order aberrations rather than a real
mirror set's, one pattern only."""
import math
import numpy as np
LAM = 13.5
def source(kind):
    g = np.linspace(-1, 1, 81); X, Y = np.meshgrid(g, g); R = np.hypot(X, Y)
    if kind == "dipole": m = (np.abs(X) >= 0.60) & (R <= 0.98) & (np.abs(Y) <= 0.30)
    elif kind == "dipole20": m = (np.abs(X) >= 0.55) & (R <= 0.98) & (np.abs(Y) <= 0.42)   # wider poles, about 20% of the pupil: the fill a maker reports as free of light loss
    elif kind == "disc": m = R <= 0.8
    elif kind == "annulus": m = (R >= 0.5) & (R <= 0.9)
    return X[m], Y[m]
def aberration(rng, rms_nm, order=3):
    ks = [(i, j) for i in range(-order, order + 1) for j in range(0, order + 1) if (i, j) != (0, 0)]
    A = rng.standard_normal(len(ks)) / np.array([1 + math.hypot(i, j) for i, j in ks]); ph = rng.uniform(0, 2 * math.pi, len(ks))
    f = lambda x, y: sum(a * np.cos(math.pi * (i * x + j * y) + p) for a, (i, j), p in zip(A, ks, ph))
    g = np.linspace(-1, 1, 61); X, Y = np.meshgrid(g, g); m = np.hypot(X, Y) <= 1
    B = np.stack([np.ones(m.sum()), X[m], Y[m]], 1); c = np.linalg.lstsq(B, f(X[m], Y[m]), rcond=None)[0]
    res = f(X[m], Y[m]) - B @ c; s = rms_nm / res.std()
    return lambda x, y: s * (f(x, y) - (c[0] + c[1] * x + c[2] * y))
def image(hp, NA, kind, W=None, flare=0.0, blur_nm=0.0):
    p = 2 * hp; d = LAM / (p * NA); sx, sy = source(kind); a0, a1 = 0.5, 1 / math.pi
    Z = 0j; Bk = 0.0
    for x, y in zip(sx, sy):
        Bk += a0 * a0
        for n in (-1, 1):
            xn = x + n * d
            if math.hypot(xn, y) <= 1.0:
                Bk += a1 * a1
                dphi = 2 * math.pi * ((W(xn, y) - W(x, y)) / LAM) if W else 0.0
                Z += 2 * a0 * a1 * np.exp(1j * n * dphi)          # order -1 carries the opposite sign of phase: cos(2 pi x/p - dphi)
    C = abs(Z) / Bk * (1 - flare) * math.exp(-2 * math.pi ** 2 * (blur_nm / p) ** 2)
    shift = -math.atan2(Z.imag, Z.real) / (2 * math.pi) * p
    return C, math.pi * C, shift                                   # contrast, NILS for equal lines and spaces, shift in nm
def photons(hp, dose_mJ):                                          # incident photons on a square one half-pitch on a side
    return dose_mJ * 10.0 / (1.602e-19 * 1239.8 / LAM) * (hp * 1e-9) ** 2
if __name__ == "__main__":
    rng = np.random.default_rng(7)
    for name, hp, NA in (("first rung: 17 nm lines, NA 0.25", 17.0, 0.25), ("second rung: 14.4 nm lines, NA 0.30", 14.4, 0.30), ("second rung: 13 nm lines, NA 0.30", 13.0, 0.30)):
        print(name, "(k1 = %.2f)" % (hp * NA / LAM))
        for kind in ("disc", "annulus", "dipole"):
            C, N, _ = image(hp, NA, kind); Cf, Nf, _ = image(hp, NA, kind, flare=0.085, blur_nm=0.1)
            print("   %-8s illumination: contrast %.2f, NILS %.2f; with 8.5%% flare and 0.1 nm blur: contrast %.2f, NILS %.2f" % (kind, C, N, Cf, Nf))
        for rms in (0.20, 0.49):
            out = [image(hp, NA, "dipole", aberration(rng, rms), 0.085, 0.1) for _ in range(200)]
            C = np.array([o[0] for o in out]); S = np.array([o[2] for o in out])
            print("   dipole, wavefront error %.2f nm RMS (200 random maps): contrast %.2f-%.2f, lines move %.2f nm RMS (worst %.2f)" % (rms, C.min(), C.max(), S.std(), np.abs(S).max()))
        print("   photons on one line-width square: %.0f at 20 mJ/cm2, %.0f at 30" % (photons(hp, 20), photons(hp, 30)))
