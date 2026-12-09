#!/usr/bin/env python3
"""Stage 1e: the image through focus (criterion A9), on the validated mask calculation of rcwa.py.

Moving the wafer by dz along the axis multiplies the beam that crosses the
projection pupil at radius rho (in units of the aperture) by
   exp(i 2 pi / lambda * dz * sqrt(1 - NA^2 rho^2)).
Everything else is the Abbe sum of rcwa.image. Two analytic cases are checked
first: (1) a single source point whose two beams sit symmetrically in the
pupil must give an image that does not change with focus at all; (2) a single
off-centre source point must slide the image sideways by dz * tan(mean beam
angle). Only then is the first rung computed.
Scope: as rcwa.py (TE, ideal coating, one pattern, no resist); the projection
optics are taken as perfect, so the traced design's own aberrations are absent."""
import math
import numpy as np
import rcwa
LAM = rcwa.LAM
def image(order_fn, hp, NA, chief_deg, src, dz, flare=0.085):
    p = 2 * hp; d = LAM / (p * NA); sx, sy = src; Z = 0j; B = 0.0; cache = {}
    ph = lambda x, y: 2 * math.pi / LAM * dz * math.sqrt(max(0.0, 1 - NA * NA * (x * x + y * y)))
    for x, y in zip(sx, sy):
        key = round(float(x), 6)
        if key not in cache: cache[key] = order_fn(math.sin(math.radians(chief_deg)) + x * NA / 4, 4 * p)
        A = cache[key]; B += abs(A[0]) ** 2
        for nn in (-1, 1):
            if math.hypot(x + nn * d, y) <= 1.0:
                B += abs(A[nn]) ** 2; dphi = ph(x + nn * d, y) - ph(x, y)
                Z += (A[0].conjugate() * A[1] * np.exp(1j * dphi)) if nn == 1 else (A[0] * A[-1].conjugate() * np.exp(-1j * dphi))
    C = 2 * abs(Z) / B * (1 - flare)
    return C, math.pi * C, -math.atan2(Z.imag, Z.real) / (2 * math.pi) * p
thin = lambda s_, p_: {-1: 1 / math.pi + 0j, 0: 0.5 + 0j, 1: 1 / math.pi + 0j}
def validate():
    hp, NA = 17.0, 0.25; d = LAM / (2 * hp * NA); ok = True
    # 1. symmetric two-beam point: no change with focus
    src = (np.array([-d / 2]), np.array([0.0])); ref = image(thin, hp, NA, 4.0, src, 0.0)
    worst = max(max(abs(image(thin, hp, NA, 4.0, src, dz)[0] - ref[0]), abs(image(thin, hp, NA, 4.0, src, dz)[2] - ref[2])) for dz in (-200.0, -50.0, 50.0, 200.0))
    t1 = worst < 1e-9; print("1. symmetric two-beam point: largest change of contrast or position over +-200 nm of focus: %.1e -> %s" % (worst, "PASS" if t1 else "FAIL")); ok &= t1
    # 2. off-centre point: sideways slide = dz * tan(mean angle of the two beams)
    x0 = -0.95; src = (np.array([x0]), np.array([0.0])); dz = 37.0
    th0, th1 = math.asin(NA * x0), math.asin(NA * (x0 + d)); expect = dz * math.tan((th0 + th1) / 2)
    got = image(thin, hp, NA, 4.0, src, dz)[2] - image(thin, hp, NA, 4.0, src, 0.0)[2]
    t2 = abs(got - expect) < 1e-6 or abs(got + expect) < 1e-6; sign = '+' if abs(got - expect) < 1e-6 else '-'; print("2. off-centre point, 37 nm out of focus: image slides %.6f nm; dz x tan(mean beam angle) = %.6f nm (sign %s: positive focus error here means the wafer is moved %s the last mirror) -> %s" % (got, expect, sign, "away from" if sign == "+" else "towards", "PASS" if t2 else "FAIL")); ok &= t2
    return ok
if __name__ == "__main__":
    print("VALIDATION of rcwa.py"); ok = rcwa.validate()
    print("VALIDATION of the focus term"); ok &= validate()
    print("ALL PASS" if ok else "VALIDATION FAILED - do not use")
    if ok:
        hp, NA, ang = 17.0, 0.25, 4.0
        for kind in ("matched poles", "20% poles"):
            src = rcwa.poles(kind, hp, NA); rows = []
            for dz in range(-300, 301, 10):
                C, N, S = image(rcwa.rigorous, hp, NA, ang, src, float(dz)); rows.append((dz, C, N, S))
            best = max(rows, key=lambda r: r[2]); s0 = [r for r in rows if r[0] == 0][0]
            good = [r[0] for r in rows if r[2] >= 2.0]
            slope = (([r for r in rows if r[0] == 50][0][3]) - ([r for r in rows if r[0] == -50][0][3])) / 100.0
            print("first rung, 17 nm lines, mask at 4 deg, %s:" % kind)
            print("   steepness %.2f in focus (best %.2f at %+d nm); above 2.0 from %s; position slides %.4f nm per nm of focus (%.1f mrad)" % (s0[2], best[2], best[0], ("%+d to %+d nm (a window of %d nm)" % (min(good), max(good), max(good) - min(good))) if good else "nowhere", slope, slope * 1e3))
            print("   through focus (nm: steepness, position nm): " + "  ".join("%+d: %.2f, %+.2f" % (r[0], r[2], r[3]) for r in rows if r[0] in (-150, -100, -60, -30, 0, 30, 60, 100, 150)))
        # ---- added after the fourth referee pass ----
        print("THRESHOLD. The 20%% poles reach only %.2f in focus, so the width of the window depends on where the bar is set:" % [image(rcwa.rigorous, hp, NA, ang, rcwa.poles("20% poles", hp, NA), 0.0)[1]][0])
        for kind in ("matched poles", "20% poles"):
            src = rcwa.poles(kind, hp, NA); rows = [(dz, image(rcwa.rigorous, hp, NA, ang, src, float(dz))[1]) for dz in range(-300, 301, 10)]
            out = []
            for bar in (1.8, 1.9, 2.0, 2.1, 2.2):
                good = [r[0] for r in rows if r[1] >= bar]; out.append("%.1f: %s" % (bar, ("%d nm" % (max(good) - min(good))) if good else "none"))
            print("   %s, window above a steepness of " % kind + "; ".join(out))
        print("THROUGH PITCH. Poles matched to 17 nm lines, other line widths printed with the same poles: sideways slide per nm of focus error")
        src = rcwa.poles("matched poles", 17.0, NA)
        for kind_src, nm in ((src, "poles matched to 17 nm lines"), (rcwa.poles("20% poles", 17.0, NA), "20% poles")):
            out = []
            for h2 in (17.0, 20.0, 22.0, 28.0, 34.0):
                sl = (image(rcwa.rigorous, h2, NA, ang, kind_src, 50.0)[2] - image(rcwa.rigorous, h2, NA, ang, kind_src, -50.0)[2]) / 100.0
                out.append("%.0f nm lines %+.1f mrad (%.2f nm at 60 nm of defocus)" % (h2, sl * 1e3, abs(sl) * 60))
            print("   %s: " % nm + "; ".join(out))

