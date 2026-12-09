#!/usr/bin/env python3
"""Stage 2, second pass: an illuminator in outline, and the light from doorway to wafer.

Architecture (from published illuminator patents): collector -> intermediate
focus ('the doorway', where source power is quoted) -> field-facet mirror ->
pupil-facet mirror -> zero to two transfer mirrors -> mask -> six projection
mirrors -> wafer. With individually tiltable field facets each channel can be
sent to any pupil facet, so a dipole can be formed by re-pointing, not by
blocking - provided the source's etendue fits inside the poles.

1. Etendue: does the plasma fit in a dipole?
2. Reflection count against the throughput-fitted 0.50-0.58% (ledger H4).
Every reflectivity is a published typical value, not a measurement of any
machine; the number of transfer mirrors is not sourced, so it is a range."""
import math
import numpy as np
# 1. etendue
g = np.linspace(-1, 1, 801); X, Y = np.meshgrid(g, g); R = np.hypot(X, Y)
pole = ((np.abs(X) >= 0.60) & (R <= 0.98) & (np.abs(Y) <= 0.30)).sum() / (R <= 1).sum()
NA = 0.25; field = 26.0 * 2.0
E_full = field * math.pi * NA ** 2; E_dip = E_full * pole
d_plasma = 0.2                                              # mm (assumed)
E_src = math.pi * (d_plasma / 2) ** 2 * 5.0                 # 5 sr collector
print("1. the two poles are %.0f%% of the pupil; the optics accept %.1f mm2 sr in all, %.2f mm2 sr in the poles" % (100 * pole, E_full, E_dip))
print("   a %.1f mm plasma collected over 5 sr has %.2f mm2 sr: it fits in the poles %.0f times over" % (d_plasma, E_src, E_dip / E_src))
# 2. reflection count
R_ni = (0.67, 0.70); R_gi = 0.85; R_mask = 0.65
def chain(n_ni, n_gi, r): return r ** 2 * r ** n_ni * R_gi ** n_gi * R_mask * r ** 6
cases = {"two facet mirrors only": (0, 0), "plus one grazing mirror": (0, 1), "plus one normal and one grazing": (1, 1), "plus two normal mirrors": (2, 0)}
fit = (0.0050, 0.0058)
print("2. doorway-to-wafer transmission by reflection count, against the fitted %.2f-%.2f%%:" % (100 * fit[0], 100 * fit[1]))
lo_all, hi_all = 1e9, 0
for name, (nn, ng) in cases.items():
    t = [chain(nn, ng, r) for r in R_ni]; f = (t[0] / fit[1], t[1] / fit[0]); lo_all = min(lo_all, f[0]); hi_all = max(hi_all, f[1])
    print("   %-34s %.2f-%.2f%%   -> %.1f to %.1f times too generous" % (name, 100 * t[0], 100 * t[1], f[0], f[1]))
known_lo = 1.2 * 1.03 * 1.05; known_hi = 1.3 * 1.03 * 1.24
print("   losses this dossier can estimate (colour 1.2-1.3, hydrogen 1.03, roughness 1.05-1.24): %.2f-%.2f" % (known_lo, known_hi))
print("   left unexplained: a factor of %.1f to %.1f" % (lo_all / known_hi, hi_all / known_lo))
print("   named by a maker's throughput model but not sourced here: facet gaps and fill, slit trimming, dose margin, membranes")
