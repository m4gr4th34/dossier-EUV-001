#!/usr/bin/env python3
"""Stage 2: is the 'missing' light of ledger K3/O3 the mirrors' own colour filter?

Each Mo/Si mirror reflects a band about half a nanometre wide. Source power is
quoted 'in band' over 2% of 13.5 nm (0.27 nm). Eleven reflections in series pass
a narrower band than one. Counting mirrors with their PEAK reflectivity therefore
over-counts. Model: Gaussian reflectivity curve of full width w1 per mirror
(assumed 0.50-0.55 nm), flat source spectrum across the 2% band."""
import math
B = 0.02 * 13.5
for n in (10, 11):
    for w1 in (0.50, 0.55):
        wsys = w1 / math.sqrt(n)
        frac = (w1 / (B * math.sqrt(n))) * math.sqrt(math.pi / (4 * math.log(2))) * math.erf(math.sqrt(math.log(2) * n) * B / w1)
        print("%2d reflections, single-mirror width %.2f nm: system passband %.3f nm (%.2f%% of 13.5 nm); in-band light passed relative to the peak-reflectivity count: %.3f -> over-count factor %.2f"
              % (n, w1, wsys, 100 * wsys / 13.5, frac, 1 / frac))
