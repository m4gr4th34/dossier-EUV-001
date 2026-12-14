#!/usr/bin/env python3
"""Chapter 3, chain 11 run 2: THE IMAGE, TOP-DOWN, at the TARGET (aperture 0.33, mask lit at 6 degrees; not a design).

Which combinations of resist blur, flare, random lens error and absorber height give 13 nm lines (and 14 nm lines) the image bar of
ledger Y4 - steepness >= 2.0 at the 5th percentile of 100 trials over 100 nm of focus? Perfect optics plus random lens error of the
given size; the rigorous mask of rcwa.py in both polarisations through margin17's routine, called through gate13.lines() (no model
edited). The bar and the requirement are NOT changed (Y3, Y4).
CHECKS (printed first; nothing may quote this script unless all PASS):
 1 gate13.results.json reproduced: 13 nm lines at blur 3.0 / 2.0 / 1.0 nm (in focus, focus range);
 2 an INDEPENDENT bound: in focus with no lens error, steepness <= pi x (mask contrast) x (1 - flare) x exp(-2 pi^2 blur^2 / p^2) and
   within 6% of it (the routine adds jitter and samples the source; the formula does not);
 3 more blur never helps, more flare never helps (monotone over the grid).
Run: python3 image13.py (about ten minutes). Writes image13.results.json."""
import sys, os, math, json, hashlib, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, gate13 as G
NA, ANG = 0.33, 6.0; FLAT = [np.zeros(G.M.NZ)]
BLURS = (1.0, 1.5, 2.0, 2.5, 3.0); FLARES = (0.02, 0.035, 0.05); RMS = (0.10, 0.15, 0.21)
def run(hp, blur, flare, rms, h=60.0, trials=100): return G.lines(hp, NA, ANG, 1.0, FLAT, h=h, blur=blur, flare=flare, rms=rms, trials=trials)
def build():
    ok = True; gate = json.load(open(HERE + '/gate13.results.json')); P = gate["perfect_033_at_6deg"]["13.0"]; PB = gate["perfect_033_blur"]
    c1 = run(13.0, 3.0, 0.05, 0.21); c2 = run(13.0, 2.0, 0.05, 0.21); c3 = run(13.0, 1.0, 0.05, 0.21)
    t1 = (c1["in_focus"], c1["range_p5"]) == (P["in_focus"], P["range_p5"]) and (c2["range_p5"], c3["range_p5"]) == (PB["2.0"]["range_p5"], PB["1.0"]["range_p5"])
    print("1. gate13 reproduced: 13 nm lines blur 3 / 2 / 1 nm: %.2f, %d / %d / %d nm (on file %.2f, %d / %d / %d) -> %s" % (c1["in_focus"], c1["range_p5"], c2["range_p5"], c3["range_p5"], P["in_focus"], P["range_p5"], PB["2.0"]["range_p5"], PB["1.0"]["range_p5"], "PASS" if t1 else "FAIL")); ok &= t1
    grid = {}
    for hp in (13.0, 14.0):
        for b, f, r in itertools.product(BLURS, FLARES, RMS): grid["%.1f/%.1f/%.3f/%.2f" % (hp, b, f, r)] = run(hp, b, f, r)
    worst = 0.0
    for hp in (13.0, 14.0):
        for b, f in itertools.product(BLURS, FLARES):
            v = run(hp, b, f, 0.0, trials=1); c = v["contrast_perfect_in_focus"]; bound = math.pi * c * (1 - f) * math.exp(-2 * math.pi ** 2 * b * b / (2 * hp) ** 2)
            worst = max(worst, (v["in_focus"] - bound) / bound if v["in_focus"] > bound else (bound - v["in_focus"]) / bound * (0 if v["in_focus"] <= bound * 1.0 else 1)); dev = abs(v["in_focus"] - bound) / bound
            if not (v["in_focus"] <= bound * 1.005 and dev <= 0.06): ok = False; print("   bound fails at %s nm, blur %s, flare %s: %.3f vs %.3f" % (hp, b, f, v["in_focus"], bound))
    print("2. the routine against pi x contrast x (1 - flare) x blur factor, no lens error: never above it, within 6%% at %d settings -> %s" % (2 * len(BLURS) * len(FLARES), "PASS" if ok else "FAIL"))
    t3 = True
    for hp in (13.0, 14.0):
        for f, r in itertools.product(FLARES, RMS):
            s = [grid["%.1f/%.1f/%.3f/%.2f" % (hp, b, f, r)]["in_focus"] for b in BLURS]; t3 &= all(a >= b - 0.005 for a, b in zip(s, s[1:]))
        for b, r in itertools.product(BLURS, RMS):
            s = [grid["%.1f/%.1f/%.3f/%.2f" % (hp, b, f, r)]["in_focus"] for f in FLARES]; t3 &= all(a >= b - 0.005 for a, b in zip(s, s[1:]))
    print("3. more blur or more flare never raises the steepness -> %s" % ("PASS" if t3 else "FAIL")); ok &= t3
    print("ALL PASS" if ok else "CHECKS FAILED - do not use")
    if not ok: sys.exit(1)
    absorb = {"%d" % h: run(13.0, 2.0, 0.035, 0.15, h=float(h), trials=60) for h in (35, 40, 45, 50, 55, 60, 70)}
    passing = {hp: sorted([k for k, v in grid.items() if k.startswith("%.1f/" % hp) and v["passes"]]) for hp in (13.0, 14.0)}
    def need(hp):
        """For each flare and lens error, the largest resist blur at which the lines pass (None if none tried does)."""
        out = {}
        for f, r in itertools.product(FLARES, RMS):
            ok_b = [b for b in BLURS if grid["%.1f/%.1f/%.3f/%.2f" % (hp, b, f, r)]["passes"]]; out["%.3f/%.2f" % (f, r)] = max(ok_b) if ok_b else None
        return out
    return dict(validation_ok=True, aperture=NA, mask_angle_deg=ANG, bar=G.BAR, focus_range_needed_nm=G.NEED, blurs=BLURS, flares=FLARES, rms=RMS,
                grid={k: dict(in_focus=v["in_focus"], range_p5=v["range_p5"], passes=v["passes"], contrast=v["contrast_perfect_in_focus"], fill=v["fill_percent"]) for k, v in grid.items()},
                largest_blur={"13.0": need(13.0), "14.0": need(14.0)}, absorber={k: dict(in_focus=v["in_focus"], range_p5=v["range_p5"], contrast=v["contrast_perfect_in_focus"]) for k, v in absorb.items()},
                passing_count={str(k): len(v) for k, v in passing.items()}, settings_tried=len(BLURS) * len(FLARES) * len(RMS))
if __name__ == "__main__":
    R = build()
    for hp in ("13.0", "14.0"):
        print("\n%s nm LINES at aperture 0.33, mask at 6 degrees, perfect optics + random lens error: the largest resist blur (of %s nm) that passes the bar, by flare and lens error:" % (hp, " / ".join("%.1f" % b for b in BLURS)))
        for k, v in R["largest_blur"][hp].items(): print("   flare %4.1f%%, lens error %.2f nm: %s" % (100 * float(k.split('/')[0]), float(k.split('/')[1]), ("%.1f nm" % v) if v else "none"))
        print("   passing settings: %d of %d" % (R["passing_count"][hp], R["settings_tried"]))
    print("\nABSORBER HEIGHT, 13 nm lines, blur 2.0 nm, flare 3.5%%, lens error 0.15 nm: %s" % "; ".join("%s nm: contrast %.3f, %.2f in focus, %d nm" % (k, v["contrast"], v["in_focus"], v["range_p5"]) for k, v in R["absorber"].items()))
    R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest()
    json.dump(R, open(HERE + '/image13.results.json', 'w'), indent=1, sort_keys=True); print("wrote image13.results.json")
