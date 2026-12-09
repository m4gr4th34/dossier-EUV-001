#!/usr/bin/env python3
"""Stage 2: how much of the 'missing' light of ledger K3/O3 is the mirrors' colour filter?

Source power is quoted 'in band' over 2% of 13.5 nm (0.27 nm). A source maker's
patent (US 7,394,083, Cymer) gives a single Mo/Si reflection a band of 0.6-0.7 nm
and ten reflections a band of about 0.27 nm - i.e. the 2% band IS the passband of
about ten mirrors. Counting every mirror at its PEAK reflectivity still
over-counts, because light at the edge of the band is passed at half strength.
Model: Gaussian system passband of full width w_sys, flat source spectrum across
the 0.27 nm band.

History: the first version of this script assumed a single-mirror band of
0.50-0.55 nm narrowing as 1/sqrt(n) to 0.15-0.17 nm and found an over-count of
1.6-1.7. That assumption was wrong (too narrow, and real multilayer bands are
flat-topped and narrow more slowly). Corrected 2026-12-08."""
import math
B = 0.02 * 13.5
def frac(wsys):
    return (wsys / B) * math.sqrt(math.pi / (4 * math.log(2))) * math.erf(math.sqrt(math.log(2)) * B / wsys)
for n, wsys in ((10, 0.27), (11, 0.27 * math.sqrt(10 / 11)), (11, 0.27)):
    f = frac(wsys)
    print("%2d reflections, system passband %.3f nm: in-band light passed relative to a peak-reflectivity count %.3f -> over-count factor %.2f" % (n, wsys, f, 1 / f))
print("withdrawn first version (single-mirror 0.50-0.55 nm, 1/sqrt(11) narrowing): %.2f-%.2f" % (1 / frac(0.55 / math.sqrt(11)), 1 / frac(0.50 / math.sqrt(11))))
