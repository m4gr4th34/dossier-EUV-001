#!/usr/bin/env python3
"""Chapter 2: the wavefront, focus, light, dose and line-width budgets of the 17 nm candidate, held as data.

These tables had no owning script before the fifth referee pass. They are the budgets AS THEY STOOD at
v1.0-candidate; that pass showed the focus budget does not close once every allowance is switched on, and
they are being reworked. blueprint/consistency.py reads BLUEPRINT.md row by row against this file."""
import math
WAVEFRONT = [("Design residual, worst field point", 0.10), ("Six mirrors' figure, 0.04 nm surface each, counted twice", 2 * 0.04 * math.sqrt(6)), ("Residual after alignment in the machine", 0.05), ("Drift between calibrations", 0.035), ("Heat", 0.035)]
WAVEFRONT_TARGET = 0.30
FOCUS = [("Wafer height measurement", 20), ("Wafer flatness on its table within the 26 x 1 mm strip", 30), ("Table vertical following", 15), ("Mask height (16 nm at the mask)", 1), ("Mirror drift", 10), ("Heat", 15), ("Setting best focus", 15)]
# image margin, from blueprint/imaging/margin17.py (chain 4, run 2): every allowance on at once
IMAGE = dict(flare=0.05, blur=3.0, jitter=0.2, random_wavefront=0.21, bar=2.0, range_p5=140, range_mean=150, in_focus=2.16)
POLE_BALANCE = dict(spec=0.02, slide_mrad_34=1.18, shift_nm=0.054)
LIGHT = [("Four illuminator mirrors, 67% each", 0.67 ** 4), ("Illuminator geometry (facet gaps, fill, strip overfill)", None), ("Mask, clear area", 0.65), ("Six projection mirrors, 67% each", 0.67 ** 6), ("Colour mismatch", 0.80), ("Hydrogen", 0.97), ("Scatter out of the image", 0.95), ("Held back for dose control", 0.90)]
WAFER_W, SOURCE_USED_W = 1.30, 250.0
DOSE = dict(pulse_noise=1.5, pulses=200, at_point=0.33, sensor=0.2, allowed=0.5)
LINEWIDTH = [("dose", 0.081), ("evenness along the strip", 0.081), ("flare variation", 0.081), ("focus", 0.044), ("jitter", 0.014)]
LINEWIDTH_ALLOWED = 0.34
rss = lambda rows: math.sqrt(sum(v * v for _, v in rows))
def geometry(): return WAFER_W / SOURCE_USED_W / math.prod(v for _, v in LIGHT if v is not None)
if __name__ == "__main__":
    print("wavefront %.3f of %.2f nm; focus %.1f nm; illuminator geometry %.3f; dose %.2f%%; line width %.3f of %.2f nm" % (rss(WAVEFRONT), WAVEFRONT_TARGET, rss(FOCUS), geometry(), math.hypot(DOSE["at_point"], DOSE["sensor"]), rss(LINEWIDTH), LINEWIDTH_ALLOWED))
