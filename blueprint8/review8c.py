#!/usr/bin/env python3
"""Chapter 4: THE DRAFTER'S RERUNS OF THE THIRD REFEREE PASS's figures (blueprint8/referee/third_figures.json), from the chapter's own
code: version 0.3's calibration (repair8.fit) and its point (final8's results); the fit with the step between fields (close8.fit_step),
also with the 220 wph read at 20 mJ/cm2; the stand-in mirrors' wavefront budget at 1.83, 2.01 and 4.08 times their design level
(leaf20.figures); the mask-height factor across the scan. Edits nothing else. Run: python3 review8c.py (a few minutes).
Writes review8c.results.json."""
import os, sys, json, math, hashlib, io, contextlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
with contextlib.redirect_stdout(io.StringIO()):
    import close8 as K
R8, LF = K.R8, K.LF
def build():
    REF = json.load(open(os.path.join(HERE, 'referee', 'third_figures.json'))); V3 = json.load(open(os.path.join(HERE, 'final8.results.json')))
    c = V3["cases"][V3["design_case"]]["by_reading"]; Pm, C = R8.fit()
    wf = {}
    for x in (1.83, 2.01, 4.08):
        with contextlib.redirect_stdout(io.StringIO()): wf[x] = LF.figures(True, LF.RQ, level=LF.LEVEL * x)["wavefront"]
    mine = dict(wafer_W=Pm, overhead_s=C, ceiling_eol_inside_W=c["readings inside the maker's overhead"]["ceiling_W"]["end_of_life"],
                ceiling_eol_016_W=c["0.16 s a reading"]["ceiling_W"]["end_of_life"], ceiling_eol_084_W=c["0.84 s a reading (the slowest stand-in)"]["ceiling_W"]["end_of_life"],
                source_share_084_W=c["0.84 s a reading (the slowest stand-in)"]["source_W"]["maker_share_if_600W"], readings_084=c["0.84 s a reading (the slowest stand-in)"]["readings_before_lot"],
                unlike_along_nm=c["0.84 s a reading (the slowest stand-in)"]["unlike"][0],
                wafer_W_with_step=K.fit_step(((175.0, 500.0), (220.0, 300.0)))["wafer_W"], fit_220_at_20mJ_with_step_W=K.fit_step(((175.0, 500.0), (220.0, 200.0)))["wafer_W"],
                wavefront_lower_inside_nm=wf[1.83], wavefront_lower_016_nm=wf[2.01], wavefront_084_nm=wf[4.08],
                mask_height_across_factor=(math.tan(math.radians(6.0)) / 4) / (math.tan(math.radians(3.86)) / 4))
    agree = {}
    for k, v in mine.items():
        ref = REF[k]["referee"]; agree[k] = (v == ref) if k == "readings_084" else abs(v - ref) <= 0.012 * abs(ref)
        print("%-32s drafter %9.4f referee %9.4f -> %s" % (k, v, ref, "AGREE" if agree[k] else "DIFFER"))
    ok = all(agree.values()); print("ALL AGREE" if ok else "SOME DIFFER")
    return dict(validation_ok=ok, mine={k: round(v, 4) for k, v in mine.items()}, agree=agree, of=len(agree), compared=sum(agree.values()))
if __name__ == "__main__":
    R = build(); R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest()
    json.dump(R, open(os.path.join(HERE, 'review8c.results.json'), 'w'), indent=1, sort_keys=True); print("wrote review8c.results.json")
