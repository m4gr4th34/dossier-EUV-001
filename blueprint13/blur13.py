#!/usr/bin/env python3
"""Chapter 3: the blur of a chemically amplified EUV resist, as published, run through the threshold of ruling13.py.

ruling13.py showed that 13 nm lines at the author's requirement (3.35 nm blur, 80 nm of focus) pass once the measured window's own
chemically amplified resist blurred by about 4.4 nm or more. That resist's blur is not published. This script runs the published
figures for chemically amplified EUV resists that were found on 2026-12-14 (ledger Y26) through the same calculation:

  4.9 nm  acid diffusion length fitted with PROLITH's stochastic resist model to one company's EUV resist (J. Photopolym. Sci.
          Technol. 26(5) 605, 2013; search excerpt only - the journal's site refused the reader); 'typical' EUV acid diffusion
          lengths of 5-10 nm in a resist maker's review (search excerpt only).
  9.5 nm  'three-dimensional' acid diffusion length in the EIDEC standard resist (Kozawa, Santillan & Itani, Jpn. J. Appl. Phys.
          52, 076501, 2013; abstract read): if that is the root of the sum of three equal squares, 5.5 nm along one axis.
  2.0 nm  the blur ASSUMED (1 sigma) for a future 20 nm chemically amplified resist in the maker's 2022 high-NA slides - an
          assumption, run as the low side.

THE GAP THIS DOES NOT CLOSE: a 'diffusion length' is not the same quantity as the model's Gaussian blur (it may or may not be one
sigma, and the model's blur also lumps in electron spread and development); every figure is from a different, older or future
resist than the one measured in 2022. So the result is a reading, not a measurement.

Edits no model and no results file but its own. Run: python3 blur13.py (about a minute). Writes blur13.results.json."""
import sys, os, io, json, hashlib, contextlib
HERE = os.path.dirname(os.path.abspath(__file__)); BP = os.path.normpath(HERE + '/../blueprint')
for p in ("/budget", "/imaging", "/optics", "/light", "/stage", "/heat"): sys.path.insert(0, BP + p)
sys.path.insert(0, HERE)
FIGS = (("assumed for a future resist (maker's 2022 slides)", 2.0), ("fitted, one company's EUV resist (2013)", 4.9),
        ("the 2013 standard resist, one axis if 9.5 nm is three-dimensional", 5.5), ("upper end of 'typical' 5-10 nm, one axis if three-dimensional", 10.0 / 3 ** 0.5))
def build():
    with contextlib.redirect_stdout(io.StringIO()):
        import second13 as S2, anchor13 as A, ruling13 as RU
    import numpy as np
    S2.BARS = [round(x, 3) for x in np.arange(1.00, 2.401, 0.025)]  # wider than second13's 1.30-2.10, same step: the published blurs reach past both ends
    R0 = json.load(open(os.path.join(HERE, 'ruling13.results.json'))); ok = True; out = {}
    for f in RU.FLARES:
        W13 = S2.windows(A, RU.LINES, RU.BLUR_BEST, f); rows = []
        ref = {r["anchor_blur_nm"]: r for r in R0["image"]["sweep"]["%.2f" % f]["rows"]}
        for ab in (4.5, 5.0):
            b = S2.bar_for(S2.windows(A, 16.0, ab, f), RU.ANCHOR_NM); t = abs(b - ref[ab]["bar"]) <= 0.002 and abs(S2.at(W13, b) - ref[ab]["lines13_nm"]) <= 1
            print("check: anchor blur %.1f nm, flare %d%% reproduces ruling13 (bar %.3f, %d nm) -> %s" % (ab, 100 * f, ref[ab]["bar"], ref[ab]["lines13_nm"], "PASS" if t else "FAIL")); ok &= t
        for name, ab in FIGS:
            b = S2.bar_for(S2.windows(A, 16.0, ab, f), RU.ANCHOR_NM)
            if b is None: rows.append(dict(source=name, anchor_blur_nm=round(ab, 2), bar=None, lines13_nm=None, passes=None, note="the model cannot reproduce 212 nm on the bar grid")); continue
            r13 = S2.at(W13, b); rows.append(dict(source=name, anchor_blur_nm=round(ab, 2), bar=round(b, 3), lines13_nm=round(r13), passes=bool(r13 >= RU.FOCUS),
                                                    keeps_a_fifth=bool(r13 >= RU.FOCUS / (1 - RU.RULE)), spare_percent=round(100 * (r13 - RU.FOCUS) / r13, 1) if r13 > 0 else None))
            print("   flare %d%%, %s: anchor blur %.2f nm -> bar %.3f, 13 nm lines %d nm" % (100 * f, name, ab, b, r13))
        out["%.2f" % f] = rows
    return dict(rows=out, threshold_nm=R0["image"]["sweep"]["0.05"]["anchor_blur_where_13nm_passes"], validation_ok=bool(ok),
                caveat="a published 'diffusion length' is not shown to be the model's Gaussian blur; the resists are not the one measured in 2022")
if __name__ == "__main__":
    R = build(); R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest()
    if not R["validation_ok"]: sys.exit("CHECKS FAILED - nothing written")
    json.dump(R, open(os.path.join(HERE, 'blur13.results.json'), 'w'), indent=1, sort_keys=True); print("wrote blur13.results.json")
