#!/usr/bin/env python3
"""Chapter 4, version 0.2: THE IMAGE, RESTATED AFTER THE FIRST REFEREE PASS (findings 5, 9, 12, 13). Edits no model and leaves gate8.py
and its results as version 0.1's record; it calls gate8's own functions (setup, curves, window, factor) on the same machine, the same
trials and the same seed.
- A fifth to spare on 29 nm of focus is 29 / 0.8 = 36.25 nm, so the focus range must reach 37 nm on the 1 nm grid (version 0.1 used 36,
  which keeps 19.4%).
- The 29 nm itself scales the 80 nm asked of a 13 nm machine at aperture 0.33 by (0.33 / 0.55)^2 (Rayleigh's law for the image). The
  machine's own focus errors need not shrink that way, so the image is ALSO scored against the unscaled 80 nm, and the 29 nm is a
  requirement on the machine's whole focus-error budget (a work package; the maker's NXE machines report focus control under 60-70 nm).
- For each bar: the largest resist blur at which 8 nm lines hold 37 nm, 80 nm, and ANY focus at all (1 nm). imec printed 8 nm lines in a
  metal-oxide resist; in this model that is possible only below the 'any focus' blur at the bar that applies - the drafter's reading.
- Limits that reach the end of the blur grid (4.0 nm) or the focus grid (160 nm) are flagged as grid edges, not limits.
CHECK: version 0.1's figures (focus held at 3.35 nm; the 29 nm limits) are reproduced first from the same calls.
Run: python3 image8.py (about a minute). Writes image8.results.json."""
import os, sys, json, hashlib, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gate8 as G8
NEED, FIFTH, UNSCALED, ANY = 29.0, 37.0, 80.0, 1.0
EDGE_BLUR, EDGE_FOCUS = G8.BLURS[-1], float(G8.DZ8[-1] - G8.DZ8[0])
def lim(C, P, bar, need):
    x = G8.blur_limit(C, P, bar, need)
    return dict(nm=None if x is None else round(x, 2), grid_edge=bool(x is not None and abs(x - EDGE_BLUR) < 1e-9))
def build():
    V1 = json.load(open(os.path.join(HERE, 'gate8.results.json'))); ok = True
    S, I = G8.setup(G8.HP8); P = I["P"]; C = G8.curves(S, P)
    for bar in G8.BAR_PRINT:
        r = G8.window(C, G8.factor(P, G8.BLUR_BEST), bar); l29 = G8.blur_limit(C, P, bar, NEED)
        v = V1["eight"][str(bar)]; same = round(r) == v["range_at_best_blur_nm"] and ((l29 is None and v["blur_limit_for_need_nm"] is None) or round(l29, 2) == v["blur_limit_for_need_nm"])
        print("check, bar %s: %d nm at 3.35 nm, limit for 29 nm %s (version 0.1: %s, %s) -> %s" % (bar, r, l29, v["range_at_best_blur_nm"], v["blur_limit_for_need_nm"], "PASS" if same else "FAIL")); ok &= same
    if not ok: print("CHECK FAILED - do not use"); sys.exit(1)
    R = dict(validation_ok=True, need_nm=NEED, fifth_nm=FIFTH, unscaled_nm=UNSCALED, blur_judged_nm=G8.BLUR_BEST, grid=dict(blur_edge_nm=EDGE_BLUR, focus_edge_nm=EDGE_FOCUS), eight={})
    for bar in G8.BAR_PRINT:
        R["eight"][str(bar)] = dict(range_at_best_blur_nm=round(G8.window(C, G8.factor(P, G8.BLUR_BEST), bar)), for_fifth=lim(C, P, bar, FIFTH), for_need=lim(C, P, bar, NEED),
                                    for_unscaled=lim(C, P, bar, UNSCALED), for_any_focus=lim(C, P, bar, ANY))
    R["by_width"] = {}
    for hp in (8.0, 9.0, 10.0, 11.0, 12.0, 13.0):
        Sh, Ih = G8.setup(hp); Ch = G8.curves(Sh, Ih["P"]); row = {}
        for bar in G8.BAR_PRINT:
            rr = G8.window(Ch, G8.factor(Ih["P"], G8.BLUR_BEST), bar)
            row[str(bar)] = dict(range_nm=round(rr), range_grid_edge=bool(rr >= EDGE_FOCUS - 1e-9), for_fifth=lim(Ch, Ih["P"], bar, FIFTH))
        R["by_width"][str(hp)] = row
    R["finest_for_fifth_at_best_blur"] = {str(bar): next((float(h) for h in R["by_width"] if R["by_width"][h][str(bar)]["range_nm"] >= FIFTH), None) for bar in G8.BAR_PRINT}
    R["finest_for_unscaled_at_best_blur"] = {str(bar): next((float(h) for h in R["by_width"] if R["by_width"][h][str(bar)]["range_nm"] >= UNSCALED), None) for bar in G8.BAR_PRINT}
    return R
if __name__ == "__main__":
    R = build()
    for b, v in R["eight"].items(): print("bar %s: limits for 37 / 29 / 80 nm / any focus: %s / %s / %s / %s" % (b, v["for_fifth"], v["for_need"], v["for_unscaled"], v["for_any_focus"]))
    print("finest for 37 nm:", R["finest_for_fifth_at_best_blur"], "for 80 nm:", R["finest_for_unscaled_at_best_blur"])
    R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest()
    json.dump(R, open(os.path.join(HERE, 'image8.results.json'), 'w'), indent=1, sort_keys=True); print("wrote image8.results.json")
