#!/usr/bin/env python3
"""Chapter 2, chain 9 run 5 (ledger E55, G30; sources U23-U31): THE THINGS THE CLAIM RESTS ON, PACKAGE BY PACKAGE.

For each thing with a requirement and no design, what was read (expedition/research_notes/packages_read_2026-12-11.md)
is set against the requirement, and one of four outcomes is recorded: a FIRST DESIGN BY HAND (numbers and a test), a
SOURCED figure, REPORTED PRACTICE with no figure (the package stays open), or a WALL. No model is edited. Small
calculations only; each new shortcut is first tested against figures on file.

 A. Isolation with the airmount corner the maker's engineers call typical (0.5 Hz, U23), by layer17.py's own sum.
 B. Illuminator: the pupil fill of this design against the smallest fill the maker reports as free of loss (U24).
 C. Fine stage: how a short-stroke Lorentz actuator's force varies with RELATIVE position, and what the 100 ppm of
    rows17.py then asks of centring and of the coarse stage (U25: a trade figure; the stroke is assumed).
 D. The reading through the optics at every wafer, at the one repeatability figure found (U26), by a quadrature
    shortcut tested on three steps of rows17.py.
 E. Mask writing: the pair of layers with a writer of the generation of the 7 nm node and with a current one (U27).
 F. Light at the published end-of-life definition (1% a mirror, U28), and with a pellicle (U29).
 G. Dose: the source's closed-loop dose error the budget can take, against what its maker reports (U30).
 H. Cooling under the first mirror: channels, flow, Reynolds number, temperature rise.
Writes packages17.results.json; table() is the block BLUEPRINT.md carries between PACKAGES17 BEGIN / END."""
import sys, os, math, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
for p in ("", "/../light", "/../stage", "/../heat", "/../throughput", "/../imaging"): sys.path.insert(0, HERE + p)
import layer17 as L17, budget15 as B15, budgets17 as BU
def _r(p): return json.load(open(HERE + "/../" + p))
ONE, TWO, NEXT, RULE = 1.4, 2.0, 1.9, 0.20
def spare(v, t): return 100.0 * (t - v) / t
CORNER_READ, CORNER_WAS = 0.5, 1.5                       # Hz: U23 ('typically 0.5 Hz'); the corner the design carried
FILL_FREE_NEW, FILL_FREE_OLD = 0.20, 0.40                # U24: smallest pupil fill without loss, newer and older illuminator
DROP_AT_END, STROKE_MM, CENTRE_MM, FOLLOW_UM = 0.05, 1.0, 0.1, 8.0     # U25 (a trade figure); half-stroke ASSUMED; centring and following: DESIGN VALUES
RIPPLE_ALLOWED = 1e-4                                    # rows17.py's allowance
TC_NDFEB, TC_SMCO = 0.12e-2, 0.035e-2                    # per kelvin, reversible loss of field: TEXTBOOK values, not read for this dossier
READ_DESIGN = (math.hypot(0.04, 0.02), 0.05)             # budget15.py's per-wafer reading row, along / across, nm in one reading
READ_REPORTED, LAMBDA_NA = 0.43, (193.0 / 1.35, 13.5 / 0.25)            # U26: reticle alignment on a deep-ultraviolet machine; wavelength over aperture, there and here
WRITER_NOW, WRITER_THEN = 0.99, 1.5                      # U27: nm (3 sigma) at the mask, global placement: a 2025 writer; the second-generation multi-beam writer
REFLECTIONS, LOSS_PER_MIRROR = 11, 0.01                  # light/budget.py's chain (4 illuminator mirrors, mask, 6 projection mirrors); U28
PELLICLE = (0.83, 0.90)                                  # U29: film transmission, current and target; the light crosses it twice
DOSE_REPORTED = (0.2, 0.5)                               # U30: percent, 3 sigma: target validated at 40 W in 2013; 'capable of' in 2017
PULSE_SIGMA_OTHERS = 3.0                                 # U30: percent, pulse to pulse, the best of the other laser-plasma sources read
NU, RHO_C = 1.0e-6, 4.186e6                              # water: m2/s, J/m3/K
CH_D, CH_N, FLOW_ON_FILE, RISE_ON_FILE = 5e-3, (8, 16), 3.7, 0.126     # m; channels; l/min and K at 1 l/min at the old reserve (H15)

def build():
    R = {}; ok = True
    RW = _r("budget/rows17.results.json"); LT = _r("budget/light17.results.json"); P17 = _r("budget/placed17.results.json"); AX = _r("imaging/across17.results.json"); LY = _r("budget/layer17.results.json")
    F = RW["final"]; S = RW["steps"]
    # ------------------------------------------------------------------ A. isolation
    g = LY["vibration"]["gains"]["all six tilted independently over 0.3 m"]["gain"]; was = B15.isolation()["six carriers"]
    at = {c: {("Q %d" % Q): round(L17.resonance_for(c, gain=g, fmin=0.25, Q=float(Q))) for Q in (3, 5, 10)} for c in (CORNER_WAS, CORNER_READ)}
    t = at[CORNER_WAS] == was["passive"]; ok &= t; need_was = max(at[CORNER_WAS].values()); need_now = max(at[CORNER_READ].values())
    print("check 1: at a 1.5 Hz corner the carriers needed are budget15.py's (%s) -> %s" % (at[CORNER_WAS], "PASS" if t else "FAIL"))
    R["isolation"] = dict(gain=g, corner_was=CORNER_WAS, corner_read=CORNER_READ, carriers_was=at[CORNER_WAS], carriers_now=at[CORNER_READ], need_was=need_was, need_now=need_now)
    # ------------------------------------------------------------------ B. illuminator
    two, four = LY["poles"]["two_fill"], LY["poles"]["four_fill"]
    R["illuminator"] = dict(fill_two=two, fill_four=four, free_new=FILL_FREE_NEW, free_old=FILL_FREE_OLD, inferred_new=[round(two / FILL_FREE_NEW, 3), round(four / FILL_FREE_NEW, 3)], inferred_old=[round(two / FILL_FREE_OLD, 3), round(four / FILL_FREE_OLD, 3)],
                            allocation=0.66, floor=round(LT["new"]["cases"][list(LT["new"]["cases"])[1]]["illuminator_floor_percent"] / 100, 3))
    # ------------------------------------------------------------------ C. fine stage
    grad = 2 * DROP_AT_END * CENTRE_MM / STROKE_MM ** 2                                   # per mm, at the centring error
    lin = grad * FOLLOW_UM * 1e-3; quad = DROP_AT_END * (FOLLOW_UM * 1e-3 / STROKE_MM) ** 2
    R["fine_stage"] = dict(drop_at_end=DROP_AT_END, stroke_mm=STROKE_MM, centre_mm=CENTRE_MM, follow_um=FOLLOW_UM, gradient_percent_per_mm=round(100 * grad, 2), linear_ppm=round(1e6 * lin, 1), quadratic_ppm=round(1e6 * quad, 1), total_ppm=round(1e6 * (lin + quad), 1),
                           allowed_ppm=1e6 * RIPPLE_ALLOWED, follow_um_allowed=round(RIPPLE_ALLOWED / grad * 1e3, 1), magnet_K_ndfeb=round(RIPPLE_ALLOWED / TC_NDFEB, 3), magnet_K_smco=round(RIPPLE_ALLOWED / TC_SMCO, 3))
    # ------------------------------------------------------------------ D. the per-wafer reading
    def swap(total, was_, now_): return math.sqrt(max(total ** 2 - was_ ** 2 + now_ ** 2, 0.0))          # one independent row replaced, in quadrature
    tr = RW["tables_row"]; t = True
    for a, b, w_, n_ in ((S[1], S[2], tr["at_ceiling"], tr["with_ripple"]["0.0001"]), (S[3], S[4], tr["with_ripple"]["0.0001"], 2 * tr["with_ripple"]["0.0001"])):
        for key in ("like", "unlike"): t &= abs(swap(a[key][0], w_, n_) - (b[key][0] if b is not S[3] else b[key][0])) < (0.006 if a is S[1] else 0.004)
    ok &= t; print("check 2: replacing one row in quadrature reproduces rows17.py's Monte Carlo steps (tables' row 0.275 -> 0.397 and 0.397 -> 0.794, alike and unlike) to 0.006 nm -> %s" % ("PASS" if t else "FAIL"))
    masks, sem = P17["masks"], P17["sem_as_offset"]; fx_al = {c["key"]: c["fixed"] for c in P17["cases"]}; fx_ac = AX["fixed3"]
    def pair(u, f, m=masks): return [round(math.sqrt(u ** 2 + f_ ** 2 + m ** 2) + o, 3) for f_, o in zip(f, sem)]
    t = pair(F["unlike"][0], fx_al["D"]) == F["pair_along"]["D"]["pair"] and pair(F["unlike"][1], fx_ac["order8"]) == F["pair_across"]["D"]["pair"]; ok &= t
    print("check 3: the pair formula reproduces rows17.py's case D (%.3f-%.3f nm along, %.3f-%.3f across) -> %s" % (*pair(F["unlike"][0], fx_al["D"]), *pair(F["unlike"][1], fx_ac["order8"]), "PASS" if t else "FAIL"))
    scale = LAMBDA_NA[1] / LAMBDA_NA[0]; R["reading"] = dict(design=[round(x, 4) for x in READ_DESIGN], reported=READ_REPORTED, scaled=round(READ_REPORTED * scale, 3), scale=round(scale, 3), times_the_need=round(READ_REPORTED / READ_DESIGN[0], 1), cases={})
    for name, r in (("as the design asks", None), ("the reported figure scaled by wavelength over aperture", READ_REPORTED * scale), ("the reported figure as it stands", READ_REPORTED), ("the reported figure if it is what averaging ten wafers leaves (x 3.16 for one)", READ_REPORTED * math.sqrt(10))):
        now = [x if r is None else r for x in READ_DESIGN]; like = [swap(F["like"][i], math.sqrt(2) * READ_DESIGN[i], math.sqrt(2) * now[i]) for i in (0, 1)]; un = [swap(F["unlike"][i], math.sqrt(2) * READ_DESIGN[i], math.sqrt(2) * now[i]) for i in (0, 1)]
        pD, pE, xD = pair(un[0], fx_al["D"]), pair(un[0], fx_al["E"]), pair(un[1], fx_ac["order8"])
        R["reading"]["cases"][name] = dict(reading=[round(x, 3) for x in now], like=[round(x, 3) for x in like], spare_like=[round(spare(x, ONE), 1) for x in like], unlike=[round(x, 3) for x in un], along_D=pD, along_E=pE, across_D=xD,
                                           outside_alike=bool(max(like) > ONE), outside_pair=bool(pD[1] > TWO), spare_along_D=[round(spare(pD[1], TWO), 1), round(spare(pD[0], TWO), 1)], spare_along_E=[round(spare(pE[1], TWO), 1), round(spare(pE[0], TWO), 1)], keeps_like=bool(max(like) <= 0.8 * ONE), keeps_along_D=bool(pD[1] <= 0.8 * TWO), keeps_along_E=bool(pE[1] <= 0.8 * TWO))
    lo, hi = 0.0, 1.0
    for _ in range(50):
        mid = (lo + hi) / 2; u = swap(F["unlike"][0], math.sqrt(2) * READ_DESIGN[0], math.sqrt(2) * mid); lo, hi = (mid, hi) if pair(u, fx_al["D"])[1] <= 0.8 * TWO else (lo, mid)
    R["reading"]["largest_for_the_pair_nm"] = round(lo, 3)
    lo, hi = 0.0, 1.0
    for _ in range(50):
        mid = (lo + hi) / 2; lo, hi = (mid, hi) if swap(F["like"][0], math.sqrt(2) * READ_DESIGN[0], math.sqrt(2) * mid) <= 0.8 * ONE else (lo, mid)
    R["reading"]["largest_for_alike_nm"] = round(lo, 3)
    # ------------------------------------------------------------------ E. mask writing
    R["writer"] = dict(now_nm=WRITER_NOW, then_nm=WRITER_THEN, cases={})
    for name, w in (("a writer of 2025", WRITER_NOW), ("the second-generation multi-beam writer", WRITER_THEN)):
        one = w / 4.0; m = one * math.sqrt(2); pD, pE, xD = pair(F["unlike"][0], fx_al["D"], m), pair(F["unlike"][0], fx_al["E"], m), pair(F["unlike"][1], fx_ac["order8"], m)
        R["writer"]["cases"][name] = dict(at_wafer=round(one, 3), both_masks=round(m, 3), along_D=pD, along_E=pE, across_D=xD, spare_along_D=[round(spare(pD[1], TWO), 1), round(spare(pD[0], TWO), 1)], spare_along_E=[round(spare(pE[1], TWO), 1), round(spare(pE[0], TWO), 1)], keeps_along_D=bool(pD[1] <= 0.8 * TWO), keeps_along_E=bool(pE[1] <= 0.8 * TWO))
    lo, hi = 0.0, 4.0
    for _ in range(50):
        mid = (lo + hi) / 2; lo, hi = (mid, hi) if pair(F["unlike"][0], fx_al["D"], mid / 4 * math.sqrt(2))[1] <= 0.8 * TWO else (lo, mid)
    R["writer"]["largest_for_the_pair_nm_at_mask"] = round(lo, 2); R["writer"]["on_file_both_masks"] = masks
    # ------------------------------------------------------------------ F. light at end of life, and a pellicle
    N = LT["new"]; KS = list(N["cases"]); well, worst = N["cases"][KS[0]]["watts"], N["cases"][KS[1]]["watts"]; ceil = N["ceiling_W"]; src = N["source_W"]
    def margin(c, need): return [round(spare(need[1], c), 1), round(spare(need[0], c), 1)]
    t = margin(ceil, worst) == N["cases"][KS[1]]["spare_percent"]; ok &= t; print("check 4: the margin at the fresh ceiling is light17.py's (%+.1f%% to %+.1f%% in the worst listed case) -> %s" % (*margin(ceil, worst), "PASS" if t else "FAIL"))
    eol = (1 - LOSS_PER_MIRROR) ** REFLECTIONS; src_eol = src / eol; src_new = int(math.ceil(src_eol / 5.0) * 5); kW = BU_laser(src_new)
    R["light"] = dict(reflections=REFLECTIONS, loss_per_mirror=LOSS_PER_MIRROR, factor=round(eol, 4), ceiling_fresh=ceil, ceiling_at_end=round(ceil * eol, 3), source_was=src, worst_at_end=margin(ceil * eol, worst), well_at_end=margin(ceil * eol, well), source_exact=round(src_eol, 1), source_new=src_new, laser_kW=kW,
                      fresh_with_new_source=round(src_new * ceil / src, 3), pellicle={("%d%%" % round(100 * p)): dict(double_pass=round(p * p, 3), ceiling=round(ceil * p * p, 3), worst=margin(ceil * p * p, worst), well=margin(ceil * p * p, well)) for p in PELLICLE})
    # ------------------------------------------------------------------ G. dose
    d = BU.DOSE; n = LT["dose"]["new"]["pulses"]; lim = math.sqrt((0.8 * d["allowed"]) ** 2 - d["sensor"] ** 2); at = d["at_point"] * math.sqrt(d["pulses"] / n); tot = math.hypot(at, d["sensor"])
    t = abs(spare(tot, d["allowed"]) - LT["dose"]["new"]["spare_percent"]) < 0.3; ok &= t; print("check 5: the dose budget at %d pulses is light17.py's (%+.1f%%) -> %s" % (n, spare(tot, d["allowed"]), "PASS" if t else "FAIL"))
    R["dose"] = dict(pulses=n, allowed=d["allowed"], sensor=d["sensor"], source_may_be=round(lim, 3), reported=list(DOSE_REPORTED), totals=[round(math.hypot(x, d["sensor"]), 3) for x in DOSE_REPORTED], spares=[round(spare(math.hypot(x, d["sensor"]), d["allowed"]), 1) for x in DOSE_REPORTED],
                     open_loop_sigma=PULSE_SIGMA_OTHERS, open_loop_3sigma=round(3 * PULSE_SIGMA_OTHERS / math.sqrt(n), 3), assumed_sigma=d["pulse_noise"], slit_ms=round(1e3 * 1e-3 / N["speed"], 2))
    # ------------------------------------------------------------------ H. cooling under the first mirror
    level = N["level"] / 1.2; watts = RISE_ON_FILE * RHO_C * (1e-3 / 60.0) * level; trim = LT["mirrors"]["new"]["trim_mK"] * 1e-3; flow = watts / (RHO_C * 0.5 * trim) * 60e3
    def reyn(q, nch): return (q * 1e-3 / 60.0) / (nch * math.pi * CH_D ** 2 / 4) * CH_D / NU
    R["cooling"] = dict(first_mirror_W=round(watts, 1), trim_mK=round(1e3 * trim), flow_on_file=FLOW_ON_FILE, rise_at_flow_on_file_mK=round(1e3 * watts / (RHO_C * FLOW_ON_FILE * 1e-3 / 60.0)), flow_l_min=round(flow, 1), rise_mK=round(1e3 * 0.5 * trim),
                        reynolds={("%d channels" % nch): round(reyn(flow, nch)) for nch in CH_N}, reynolds_on_file=round(reyn(FLOW_ON_FILE, 8)), channel_mm=1e3 * CH_D, channels=CH_N[1], depth_mm=15)
    R["heaters"] = dict(carried_W=LT["mirrors"]["new"]["carried_W"], zones=42, mean_zone_W=round(LT["mirrors"]["new"]["carried_W"] / 42, 2), zone_mW=LT["mirrors"]["new"]["zone_mW"], zone_percent=LT["mirrors"]["new"]["zone_percent"], known_percent=LT["mirrors"]["new"]["know_linear_percent"])
    R["counts"] = dict(packages=12, first_design=2, sourced=6, practice=2, wall=1, open_requirement=1)
    R["validation_ok"] = bool(ok); R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest()
    return R
def BU_laser(src): return round(21.5 * src / 250.0, 1)        # kW of drive laser at the 2019 efficiency (21.5 kW for 250 W)

def table(R):
    i, il, fs, rd, w, lg, ds, c, h = R["isolation"], R["illuminator"], R["fine_stage"], R["reading"], R["writer"], R["light"], R["dose"], R["cooling"], R["heaters"]
    rc = rd["cases"]; r1, r2, r3 = rc["the reported figure scaled by wavelength over aperture"], rc["the reported figure as it stands"], rc["the reported figure if it is what averaging ten wafers leaves (x 3.16 for one)"]; w1, w2 = w["cases"]["a writer of 2025"], w["cases"]["the second-generation multi-beam writer"]
    L = ["| Package | What the claim asks | What was read | Outcome | What it leaves |", "|---|---|---|---|---|",
         "| Mirror heaters | seven zones a mirror, %.1f W carried over 42 zones (%.2f W a zone on average), each zone steady to %.1f mW (%.2f%% at the tightest), the pattern placed to 23 micrometres | infrared pre-heaters that are turned down as the exposure light comes up, by sector, are described in patents and a review; no power, no steadiness | REPORTED PRACTICE, no figure | OPEN: no optical layout, no power reference, no stray-light count |" % (h["carried_W"], h["mean_zone_W"], h["zone_mW"], h["zone_percent"]),
         "| Knowing each mask's light, zone by zone | to %.2f%% | makers describe predicting mirror heating from a model fed by the mask's diffraction pattern, and measuring mirror temperature; no accuracy | REPORTED PRACTICE, no figure | OPEN: no sensor; holding each zone's temperature by feedback is the alternative to study |" % h["known_percent"],
         "| Cooling under the mirror surfaces | heat removed 15 mm down, laminar flow, the supply's rise inside the %d mK trim | patents describe internal liquid cooling in laminar flow, to avoid shaking the mirror; no figures | FIRST DESIGN BY HAND | first mirror: %d channels of %.0f mm, %.1f l/min for %.1f W, rise %d mK, Reynolds number %d (the flow on file, %.1f l/min in 8 channels, was %d and a rise of %d mK); not a channel layout, flow shaking not computed |" % (c["trim_mK"], c["channels"], c["channel_mm"], c["flow_l_min"], c["first_mirror_W"], c["rise_mK"], c["reynolds"]["16 channels"], c["flow_on_file"], c["reynolds_on_file"], c["rise_at_flow_on_file_mK"]),
         "| Vibration isolation | image motion from the floor 0.08 nm or less | the maker's control engineers give 0.5 Hz as the typical corner of the air mounts under the measurement frame | SOURCED (the corner) | with a %.1f Hz corner the model asks mirror carriers resonant at %d Hz or above, where a %.1f Hz corner asked %d Hz; no frame or carrier layout |" % (i["corner_read"], i["need_now"], i["corner_was"], i["need_was"]),
         "| Illuminator | %.0f%% of the light entering it lands in the strip and the poles; floor %.1f%% | the maker reports pupil fills down to 20%% without loss on its newer illuminator and about 40%% on the older; smaller fills by switching channels off | SOURCED BY INFERENCE | this design fills %.1f%% and %.1f%%: switching off in proportion gives %.0f%% and %.0f%% (the older kind %.0f%%: below the floor); an inference, not a ray-traced design |" % (100 * il["allocation"], 100 * il["floor"], 100 * il["fill_two"], 100 * il["fill_four"], 100 * il["inferred_new"][0], 100 * il["inferred_new"][1], 100 * il["inferred_old"][0]),
         "| The fine stage's force, and the tables' gain inside a lot | no more than %.0f ppm of force varying with position; gain drifting no more than 100 ppm in a lot | a trade article gives a voice coil's force as falling by less than 5%% at the ends of its stroke; the maker's engineers say the coarse stage follows at the micrometre level | FIRST DESIGN BY HAND | Lorentz actuators with a 1 mm half-stroke (assumed), centred to %.1f mm, the coarse stage following to %.0f micrometres: %.0f ppm; magnets steady to %.2f K (neodymium) or %.2f K (samarium-cobalt) for the drift; thin sourcing |" % (fs["allowed_ppm"], fs["centre_mm"], fs["follow_um"], fs["total_ppm"], fs["magnet_K_ndfeb"], fs["magnet_K_smco"]),
         "| An instrument for device patterns | unlike printed patterns read to 0.3-0.4 nm at 17 places, both directions | electron-microscope overlay on the device after etch, under 0.4 nm in one abstract (on file since chain 8) | SOURCED (a fab's instrument, not the machine's) | unchanged: its accuracy on these patterns is not shown |",
         "| Mask writing, and a corrector after it | both masks of a pair placed to %.3f nm at the wafer | a 2025 writer: %.2f nm (3 sigma) global placement at the mask; the second-generation multi-beam writer: %.1f nm; a laser tool that corrects a written EUV mask is on sale (0.2-0.5 nm of on-product overlay claimed) | SOURCED | with the 2025 writer the pair is %.3f-%.3f nm along the scan (%+.1f%% to %+.1f%%); with the earlier one %.3f-%.3f nm (%+.1f%% to %+.1f%%): no fifth; at most %.2f nm at the mask |" % (w["on_file_both_masks"], w["now_nm"], w["then_nm"], *w1["along_D"], *w1["spare_along_D"], *w2["along_D"], *w2["spare_along_D"], w["largest_for_the_pair_nm_at_mask"]),
         "| The image read through the optics at every wafer | %.3f nm in one reading | the one repeatability figure found for such a sensor: %.2f nm, for mask alignment on a deep-ultraviolet machine, averaged over ten wafers | WALL, now with a measured gap | %.0f times the need; at that figure layers alike come to %.3f nm (%+.1f%%) and the pair to %.3f-%.3f nm (%+.1f%% to %+.1f%%); scaled by wavelength over aperture (%.2f nm): %.3f nm and %.3f-%.3f nm; if the figure is what averaging ten wafers leaves, one reading is %.2f nm and layers alike are %.3f nm, OUTSIDE 1.4 nm; the pair keeps its fifth only below %.3f nm |" % (rd["design"][0], rd["reported"], rd["times_the_need"], r2["like"][0], r2["spare_like"][0], *r2["along_D"], *r2["spare_along_D"], rd["scaled"], r1["like"][0], *r1["along_D"], r3["reading"][0], r3["like"][0], rd["largest_for_the_pair_nm"]),
         "| Contamination | none stated until now | lifetime is defined by 1%% of reflectivity lost a mirror (about 10%% of the light) over 30,000 hours; about 1 particle added to the mask per 10,000 wafers on the maker's 2018 machine; pellicle films pass 83%% (90%% targeted) | SOURCED, and it costs light | %d reflections: %.3f W at end of life where %.3f W is the ceiling, %+.1f%% to %+.1f%% in the worst listed case; a fifth to the end of life asks the source for %d W (%.1f kW of laser); a pellicle at 83%% leaves %.3f W: the claim is for a machine without one; how the vacuum keeps to these figures has no design |" % (lg["reflections"], lg["ceiling_at_end"], lg["ceiling_fresh"], *lg["worst_at_end"], lg["source_new"], lg["laser_kW"], lg["pellicle"]["83%"]["ceiling"]),
         "| Changing the pole setting; lots | two settings, changed between lots | the maker's illuminator changes setting by tilting its field facets, each addressing two or more pupil channels, without loss | SOURCED (the mechanism) | no time for a change was found; changes are between lots only |",
         "| Dose | %.1f%% (3 sigma) at a point | the source's maker: dose within 0.2%% validated at 40 W (2013), 'capable of' under 0.5%% (2017), through a closed loop with a tenth of the power held back; other laser-plasma sources: 3%% from pulse to pulse | A SOURCED RANGE; OPEN | the budget can take %.2f%% from the source; at 0.2%% it keeps %+.1f%%, at 0.5%% it is over (%.2f%%); averaging %d raw pulses at 3%% gives %.2f%%: open-loop averaging is rejected, the source must close the loop over %.1f ms |" % (ds["allowed"], ds["source_may_be"], ds["spares"][0], ds["totals"][1], ds["pulses"], ds["open_loop_3sigma"], ds["slit_ms"])]
    return "\n".join(L)

if __name__ == "__main__":
    R = build(); json.dump(R, open(HERE + "/packages17.results.json", "w"), indent=1, sort_keys=True)
    print(); print(table(R)); print()
    for k in ("isolation", "illuminator", "fine_stage", "light", "dose", "cooling", "heaters"): print(k, R[k])
    print("reading", json.dumps(R["reading"])); print("writer", json.dumps(R["writer"]))
    print("\nvalidation: %s" % ("ALL PASS" if R["validation_ok"] else "FAILED")); sys.exit(0 if R["validation_ok"] else 1)
