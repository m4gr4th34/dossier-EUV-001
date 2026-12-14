#!/usr/bin/env python3
"""Chapter 3, after its first referee pass: THE IMAGE MODEL AND ITS BAR, CHECKED AGAINST WHAT 0.33-NA MACHINES ARE REPORTED TO PRINT.

Why: research on the typical production use (expedition/research_notes/typical_use_13nm_2026-12-13.md) found that production prints
lines down to about 28 nm pitch (14 nm lines) in one exposure on 0.33-NA machines, with resists whose reported blur is a Gaussian
sigma of about 3 to 5 nm, and that two depth-of-focus figures are published: 212 nm at 10% exposure latitude for 32 nm pitch lines
(imec data; Mack et al., Proc. SPIE 12053, 2022) and 150 nm for 13 nm lines on the NXE:3350B prototype, latitude not stated (ASML,
EUVL Symposium 2016). The chapter's bar - steepness (the image's normalised log-slope, NILS) of at least 2.0 in the image AFTER resist
blur, flare and jitter, over 100 nm of focus - says that 14 nm lines CANNOT be printed at a 3 nm blur. A model and bar that forbid
what production does are not checked against the world (the chapter's rule v). This script asks which part fails.

THE CRITERION THE PUBLISHED WINDOWS USE: depth of focus at 10% exposure latitude, line width within +-10%. For an edge at the print
threshold, a dose change of a fraction e moves each edge by e divided by the image's log-slope; the width moves 2e/ILS; keeping it
within +-10% of the width w gives e <= 0.05 x NILS, so the full latitude is 0.1 x NILS: 10% latitude <=> NILS >= 1.0 in the image the
resist records (the drafter's derivation of a textbook relation; it ignores how the threshold sits in the profile).
WHAT IS COMPUTED (gate13's model, nothing edited; perfect optics at aperture 0.33, mask at 6 degrees, leaf source capped at a fifth,
the modelled 60 nm absorber, jitter 0.2 nm, 100 random lens-error draws of the stated size, 5th percentile of the focus range):
  1 the two published anchors, at bars 2.0 / 1.5 / 1.0, with blur 3.35 nm (the one calibrated metal-oxide figure) and flare 2-5%;
  2 lines of 13, 14 and 16 nm under the old bar and under 'NILS >= 1.0 over the focus range' (10% latitude);
  3 the aerial image (no blur, no flare) in focus, the quantity imec's simulation work holds above 2.
CHECKS: 1 the routine here reproduces gate13.lines()'s range at bar 2.0 for two cases on file; 2 solved exactly on a two-beam image
(the form the model's image takes), 10% latitude at +-10% width needs a NILS within 2% of 1.0; 3 constants restored.
Run: python3 anchor13.py (a few minutes). Writes anchor13.results.json."""
import sys, os, math, json, hashlib, io, contextlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
buf = io.StringIO()
with contextlib.redirect_stdout(buf): import gate13 as G
M, SY = G.M, G.SY; SNAP = (M.NA, M.ANG, M.P); NA, ANG = 0.33, 6.0; FLAT = [np.zeros(M.NZ)]; BARS = (2.0, 1.5, 1.0)
def window(hp, blur, flare, rms, trials=100, seed=9, bars=BARS):
    with G.machine(hp, NA, ANG, 1.0):
        sx, sy, fill, D, whole = G.leaf(hp, NA); S = M.basis(SY.setup(hp, NA, ANG, (sx, sy), h=60.0))
        rng = np.random.default_rng(seed); wins = {b: [] for b in bars}; best = []
        for t in range(trials if rms > 0 else 1):
            r = np.zeros(M.NZ)
            if rms > 0: v = rng.normal(size=33); r[M.RAND] = v / np.sqrt((v ** 2).sum()) * rms
            worst = np.min([M.nils(S, c + r, M.DZ, flare=flare, blur=blur, jitter=0.2)[:, 0] for c in FLAT], 0); best.append(worst.max())
            for b in bars:
                g = M.DZ[worst >= b]; wins[b].append(float(g.max() - g.min()) if len(g) else 0.0)
        z = np.zeros(M.NZ); aerial = float(M.nils(S, z, [0.0], flare=0.0, blur=0.0)[0][0])
    return dict(in_focus=round(float(np.mean(best)), 3), aerial_in_focus=round(aerial, 3), fill_percent=round(100 * fill, 1), range_p5={"%.1f" % b: round(float(np.percentile(w, 5))) for b, w in wins.items()},
                range_mean={"%.1f" % b: round(float(np.mean(w))) for b, w in wins.items()})
def build():
    ok = True; SNAP0 = None; I = json.load(open(os.path.join(HERE, 'image13.results.json')))["grid"]
    c = [("13.0/1.5/0.050/0.21", 13.0, 1.5, 0.05, 0.21), ("14.0/2.0/0.035/0.21", 14.0, 2.0, 0.035, 0.21)]
    mine = [window(hp, b, f, r)["range_p5"]["2.0"] for _, hp, b, f, r in c]; t1 = mine == [I[k]["range_p5"] for k, *_ in c]
    print("1. bar 2.0 reproduced: %s against image13's %s -> %s" % (mine, [I[k]["range_p5"] for k, *_ in c], "PASS" if t1 else "FAIL")); ok &= t1
    w = 26.0; x = np.linspace(0, w, 200001)
    def latitude(C):
        I0 = 1 + C * np.cos(math.pi * x / w); cd = lambda e: 2 * x[I0 * (1 + e) >= 1.0].max()
        def solve(target):
            lo, hi = -0.9, 5.0
            for _ in range(80):
                m = 0.5 * (lo + hi); (hi, lo) = (m, lo) if cd(m) - target > 0 else (hi, m)
            return 0.5 * (lo + hi)
        return solve(1.1 * w) - solve(0.9 * w)
    lo, hi = 0.05, 0.9
    for _ in range(60):
        m = 0.5 * (lo + hi); (hi, lo) = (m, lo) if latitude(m) > 0.10 else (hi, m)
    nstar = math.pi * lo; R0 = dict(nils_for_10pct=round(nstar, 4))
    t2 = abs(nstar - 1.0) < 0.02; print("2. on a two-beam image (the model's), 10%% latitude at +-10%% width needs NILS %.4f (relation 0.1 x NILS gives 1.0) -> %s" % (nstar, "PASS" if t2 else "FAIL")); ok &= t2
    t3 = (M.NA, M.ANG, M.P) == SNAP; print("3. constants restored -> %s" % ("PASS" if t3 else "FAIL")); ok &= t3
    print("ALL PASS" if ok else "CHECKS FAILED - do not use")
    if not ok: sys.exit(1)
    R = dict(R0, validation_ok=True, criterion="10% exposure latitude at +-10% width <=> NILS >= 1.0 in the recorded image (the drafter's derivation)")
    R["anchors"] = {"32 nm pitch lines, 212 nm at 10% latitude (imec data, Mack et al. 2022)": {"%.3f" % f: window(16.0, 3.35, f, 0.21) for f in (0.02, 0.05)},
                    "13 nm lines, 150 nm, latitude not stated (ASML 2016, NXE:3350B)": {"%.3f" % f: window(13.0, 3.35, f, 0.21) for f in (0.02, 0.05)}}
    R["lines"] = {"%.1f/%.1f" % (hp, b): window(hp, b, 0.05, 0.21) for hp in (13.0, 14.0, 16.0) for b in (3.0, 4.0, 5.0)}
    return R
if __name__ == "__main__":
    R = build()
    for k, v in R["anchors"].items():
        for f, x in v.items(): print("ANCHOR %s, flare %s, blur 3.35 nm: in focus %.2f (aerial %.2f); range at NILS 2.0 / 1.5 / 1.0: %s nm" % (k, f, x["in_focus"], x["aerial_in_focus"], "/".join(str(x["range_p5"][b]) for b in ("2.0", "1.5", "1.0"))))
    for k, x in R["lines"].items(): print("LINES %s nm / blur %s nm, flare 5%%: in focus %.2f (aerial %.2f); range at 2.0 / 1.5 / 1.0: %s nm" % (*k.split("/"), x["in_focus"], x["aerial_in_focus"], "/".join(str(x["range_p5"][b]) for b in ("2.0", "1.5", "1.0"))))
    R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest()
    json.dump(R, open(os.path.join(HERE, 'anchor13.results.json'), 'w'), indent=1, sort_keys=True); print("wrote anchor13.results.json")
