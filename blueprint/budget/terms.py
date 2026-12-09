#!/usr/bin/env python3
"""Stage 9, second pass: put a SIZE on three overlay terms that were bare allowances.

Analytic estimates, not simulations. Every input marked (assumed) is this
dossier's choice, not a sourced value.

1. Mirror steadiness. The floor shakes (assumed: the 'VC-D' fab-floor
   criterion, 6.25 um/s RMS in every third-octave band, 1-100 Hz). Air mounts
   (assumed 0.5 Hz, Q = 5) pass a little of it to the frame that carries the
   position sensors. Each mirror is servoed to that frame; below its bandwidth
   f_b a servo without acceleration feedforward lags by  a / (2 pi f_b)^2.
2. Alignment. A phase-grating mark of pitch p read with N detected photons
   locates itself to  p / (4 pi) * sqrt(2 / N)  at best (shot noise).
3. Mask heating. EUV absorbed in the mask, its heat capacity, the cooling it
   needs, and the image shift per degree.
"""
import math
SHARE = 0.9 / math.sqrt(10)

# 1. mirror steadiness
v_band, f0, Q = 6.25e-6, 0.5, 5.0
bands = [0.5 * 2 ** (k / 3) for k in range(0, 24)]             # third-octave centres 0.5 .. 100 Hz
def T(f): r = f / f0; return math.sqrt((1 + (r / Q) ** 2) / ((1 - r * r) ** 2 + (r / Q) ** 2))
a_rms = math.sqrt(sum((2 * math.pi * f * v_band * T(f)) ** 2 for f in bands))
print("1. frame acceleration through 0.5 Hz mounts on a VC-D floor: %.2e m/s2 RMS" % a_rms)
for fb in (100, 200, 300):
    e = a_rms / (2 * math.pi * fb) ** 2
    print("   mirror servo at %3d Hz lags the frame by %.3f nm; image moves %.3f nm if all six lag alike (x1.25), %.3f nm if independent (x2.03)" % (fb, e * 1e9, 1.25 * e * 1e9, 2.03 * e * 1e9))
need = 0.14e-9 / math.sqrt(3)
print("   to keep each mirror within %.3f nm the servo needs %.0f Hz, or acceleration feedforward" % (need * 1e9, math.sqrt(a_rms / need) / (2 * math.pi)))
print("   sensor noise allowed over a 300 Hz band for the same %.3f nm: %.1f pm per root-hertz" % (need * 1e9, need / math.sqrt(300) * 1e12))

# 2. alignment photons
p, target = 1.6e-6, SHARE * 1e-9 / 3
N = 2 / (target * 4 * math.pi / p) ** 2
rate = 1e-6 / (6.626e-34 * 3e8 / 633e-9)                       # photons/s in one microwatt of red light
print("2. to locate a 1.6 um mark to %.3f nm takes %.1e photons: %.1f microseconds of one microwatt" % (target * 1e9, N, N / rate * 1e6))
print("   photons do not limit alignment; mark damage by processing does, and that is not modelled")

# 3. mask heating
P_wafer = 1.33                                                   # W, from throughput/fit.py
P_mask_reflected = P_wafer / 0.70 ** 6                           # six projection mirrors at 70% (assumed)
P_inc = P_mask_reflected / 0.65; P_abs = P_inc - P_mask_reflected
C = 2210 * 0.152 * 0.152 * 0.00635 * 767                         # ULE-like blank, J/K
print("3. mask: %.1f W arrive in band, %.1f W are absorbed; a blank of %.0f J/K warms %.3f K/s uncooled (%.0f K an hour)" % (P_inc, P_abs, C, P_abs / C, 3600 * P_abs / C))
G = P_abs / (0.152 * 0.152) / 1.0
print("   to hold it within 1 K of its clamp needs %.0f W/m2K across the back: hydrogen at about %.0f Pa (free-molecular, 4.49 W/m2K per Pa)" % (G, G / 4.49))
shift = 5e-9 * 0.052 / 4 * 1e9
print("   image shift at the field edge: %.3f nm per K at 5 ppb/K (assumed); a uniform change is magnification, which the scanner corrects" % shift)
print("   sized term: %.2f nm for a 1 K non-uniformity left uncorrected" % shift)

# 4-7. second batch (chain 2, run 1): frame drift, mask alignment, wafer clamp, mask height
drift = 0.5 * 20e-9 * 5e-3 * 1e9
print("4. frame drift: 0.5 m of glass-ceramic at 20 ppb/K (as in B3) held to 5 mK (assumed) moves %.2f nm; the same length of aluminium moves %.1f nm per mK, so the sensor frame cannot be ordinary metal" % (drift, 0.5 * 23e-6 * 1e-3 * 1e9))
print("5. mask alignment: an error at the mask counts one quarter; a mark found to one share (%.2f nm) at the mask costs %.2f nm at the wafer" % (SHARE, SHARE / 4))
slope = SHARE * 1e-9 / (775e-6 / 2)
print("6. wafer clamp: a wafer bent to a slope s stretches its top surface by (thickness/2) x s; one share allows %.2f microradians, i.e. burl heights matched to %.1f nm over 5 mm (unless the error repeats from layer to layer)" % (slope * 1e6, slope * 5e-3 * 1e9))
print("7. mask height: at 4 degrees a height error h moves the image h x tan(4 deg) / 4; one share allows %.0f nm" % (SHARE * 4 / math.tan(math.radians(4.0))))
# Third referee pass (2026-12-09): the servo figure of part 1 and the gas figure of part 3 are WITHDRAWN
# (the floor estimate is dominated by the mounts' own resonance band and ignores integral action, frame
# modes and reaction forces; the mask estimate ignores the 1.3 K drop through the glass itself and
# disagrees with H1's absorbed power). Only three terms come from simulation; the rest are allowances.
tot = math.sqrt(2 * 0.19 ** 2 + 0.30 ** 2 + 8 * SHARE ** 2)
print("roll-up: stages 0.19 nm each (at the moment exposure starts), wafer heat 0.30 nm, eight allowances of %.2f nm: %.2f nm in quadrature - the 0.9 nm target itself, no margin" % (SHARE, tot))
print("through-thickness drop in the mask at 6 W: %.1f K (6.35 mm of glass at 1.31 W/mK, assumed)" % (6.09 / (0.152 * 0.152) * 0.00635 / 1.31))
