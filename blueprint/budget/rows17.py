#!/usr/bin/env python3
"""Chapter 2, chain 9 run 4 (ledger E54, G29; sources U19-U22): THE TABLES, THE ROWS THE BUDGET LACKED, THE MASK'S HEIGHT
MAPPED, AND THE PAIR OF LAYERS IN BOTH DIRECTIONS - all at the ceiling of run 3 (1.924 W at the wafer, 0.370 m/s).

No model is edited: tables17.py, budget15.py, sourced17.py, light17.py and stage/flex.py are called as they stand.
 1. THE TABLES' ROW, NAMED FOR WHAT IT IS: assumed sensor noise (60 pm a sample) and force noise through a simulated loop.
    Nothing read anchors the 60 pm (U19), so the row is also given with the noise doubled.
 2. FORCE THAT VARIES WITH POSITION. stage/flex.py applies the commanded force exactly. Here its own source is run with ONE
    line changed, so that the force delivered is the commanded force times 1 + ripple x sin(2 pi x / pitch + phase) (pitch
    ASSUMED 25 mm; the phase differs from run to run and is taken as UNRELATED in the two layers - the harsh reading: under
    the same-layout rule a field meets the same phase twice and what repeats would cancel; no credit is taken), at four sizes: the two measured ripples of a planar motor that
    were read (U22: 1.1% with plain magnet arrays, 0.12% with split ones) - what a table driven DIRECTLY by such a motor
    would see - and 100 and 30 parts per million, an ALLOWANCE for the fine stage of the design's coarse-and-fine table.
    Checks: with zero ripple the changed function returns flex.run's error sample for sample; the response is proportional
    to the ripple; and its size agrees in order of magnitude with a hand estimate (force error over the loop's stiffness at
    the ripple's frequency, decaying with the integrator's time constant). The tables' calibration and statistic are
    tables17.py's, through light17.tables_at.
 3. ROWS THE BUDGET LACKED: table yaw (the field's half-width times the angle two sensors 0.3 m apart resolve), table tilt
    (an Abbe arm times the tilt the height loop leaves: an ALLOWANCE that sets the arm), the frame's scale across the wafer
    between alignments (its own expansion and temperature bound). The mask table across the scan has been in the across-scan
    table figure since tables17.py ('mask standing still').
 4. THE MASK'S HEIGHT, MAPPED. Each mask's flatness is a fixed shape; the blank maker measures it and the mask writer
    pre-distorts the pattern for it (U21). What that leaves on a 2016 example mask - 0.31 nm (front) and 0.29 nm (back side
    printing through) at the wafer at 6 degrees and fourfold reduction - is converted to this design's 3.86 degrees.
 5. THE BUDGET AS READ at the ceiling with all of this in, and the pair of layers a chip uses along the scan (placed17.py's
    cases) AND across it (imaging/across17.py: the line end at 33 places).
Writes rows17.results.json; table() is the block BLUEPRINT.md carries between ROWS17 BEGIN / END. Run: python3 rows17.py."""
import sys, os, math, json, hashlib, inspect, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
for p in ("", "/../light", "/../stage", "/../heat", "/../throughput", "/../imaging"): sys.path.insert(0, HERE + p)
import light17 as LT, sourced17 as SO, budget15 as B15, tables17 as T17, flex
def _r(p): return json.load(open(HERE + "/../" + p))
ONE, TWO, NEXT, RULE = 1.4, 2.0, 1.9, 0.20
RIPPLES_READ = (0.0012, 0.011); RIPPLE_DESIGN = 1e-4; RIPPLES = (3e-5, RIPPLE_DESIGN) + RIPPLES_READ; PITCH = 0.025; NSEED = 30
# U22: 0.12% and 1.1% are measured ripples of a planar motor (split and plain magnet arrays): what a table driven DIRECTLY by such a motor would see.
# RIPPLE_DESIGN: the ALLOWANCE for the force actually applied to the fine stage (100 ppm, the size tables17.py already allows the gain to drift in a lot). Magnet pitch ASSUMED, m
BASELINE, HALF_FIELD, ABBE_ARM, VERTICAL = 0.30, 0.013, 0.5e-3, 15.0     # m between a table's sensors (ASSUMED); m; m (an ALLOWANCE: the requirement it sets); nm, the focus budget's vertical following
FRAME_PPB, FRAME_MK, WAFER_R = 20.0, 0.8, 0.15                           # the frame's expansion per kelvin (design), its temperature bound since G27, wafer radius in m
ANGLE_SRC, FRONT_NC, BACK_NC, FRONT_ALL, FRONT_NM = 6.0, 0.31, 0.29, 0.66, 26.3    # U21: the example mask of the Corning paper, nm at the wafer and at the mask
ROADMAP_NC = 8.6                                                         # nm, non-correctable flatness asked for the 7 nm node in the same paper's table
def spare(v, t): return 100.0 * (t - v) / t

# ---------------------------------------------------------------------------------------------- 2. force that varies with position
def make_ripple_run():
    src = inspect.getsource(flex.run); old = "Fa = F_prev + fdist * rng.standard_normal(); F_prev = F"; assert src.count(old) == 1
    new = "Fa = F_prev * (1.0 + _RIP['r'] * math.sin(2 * math.pi * (Cp @ xp).item() / _RIP['pitch'] + 2 * math.pi * ((seed * 0.6180339887) % 1.0))) + fdist * rng.standard_normal(); F_prev = F"
    ns = dict(vars(flex)); ns["_RIP"] = dict(r=0.0, pitch=PITCH); exec(compile(src.replace(old, new).replace("def run(", "def run_ripple(", 1), "<flex.run with position-dependent force>", "exec"), ns); return ns["run_ripple"], ns["_RIP"]
def tables_with(ripple, v, nseed=NSEED):
    run_r, cfg = make_ripple_run(); cfg["r"] = ripple; keep = flex.run; flex.run = run_r
    try: return LT.tables_at(v, nseed)
    finally: flex.run = keep

def build():
    t0 = time.time(); R = {}; ok = True; L17 = _r("budget/light17.results.json"); S17 = _r("budget/sourced17.results.json"); P17 = _r("budget/placed17.results.json"); AX = _r("imaging/across17.results.json"); T17R = _r("budget/tables17.results.json")
    N = L17["new"]; v, level = N["speed"], N["level"]; CEIL = N["ceiling_W"]; R["ceiling"] = dict(W=CEIL, speed=v, level=level)
    # ------------------------------------------------------------------ 2
    run_r, cfg = make_ripple_run(); a = flex.run(seed=3, v=v, amax=20.0, ff_err=1e-4); b = run_r(seed=3, v=v, amax=20.0, ff_err=1e-4); t = bool(np.array_equal(a["err"], b["err"])); ok &= t
    print("check 1: with zero ripple the changed function returns flex.run's error sample for sample -> %s" % ("PASS" if t else "FAIL"))
    base = tables_with(0.0, v); ref = L17["tables"]["new"]; t = abs(base["wafer"]["one"] / ref["wafer"]["one"] - 1) < 0.15 and abs(base["along_drift"] / ref["along_drift"] - 1) < 0.15; ok &= t
    print("check 2: the tables at %.3f m/s with %d seeds against light17.py's 60 (one exposure %.3f nm against %.3f; two layers with drift %.3f against %.3f) -> %s   (%.0f s)" % (v, NSEED, base["wafer"]["one"], ref["wafer"]["one"], base["along_drift"], ref["along_drift"], "PASS" if t else "FAIL", time.time() - t0), flush=True)
    rnd = lambda d: {k: (rnd(x) if isinstance(x, dict) else round(x, 3)) for k, x in d.items()}
    R["ripple"] = {"0": rnd(base)}
    for r in RIPPLES:
        tb = tables_with(r, v); R["ripple"]["%g" % r] = rnd(tb); R["ripple"]["%g" % r]["ratio_drift"] = round(tb["along_drift"] / base["along_drift"], 3); R["ripple"]["%g" % r]["ratio_pair"] = round(tb["along"] / base["along"], 3)
        print("   force ripple %.2f%%: one exposure %.3f / %.3f nm (wafer / mask; %.3f / %.3f without), two layers %.3f (%.3f), with drift %.3f (%.3f), blur %.3f nm   (%.0f s)" % (100 * r, tb["wafer"]["one"], tb["mask"]["one"], base["wafer"]["one"], base["mask"]["one"], tb["along"], base["along"], tb["along_drift"], base["along_drift"], tb["wafer"]["blur"], time.time() - t0), flush=True)
    a_, b_ = R["ripple"]["%g" % RIPPLES_READ[0]], R["ripple"]["%g" % RIPPLES_READ[1]]; per = [a_["wafer"]["one"] / RIPPLES_READ[0], b_["wafer"]["one"] / RIPPLES_READ[1]]; t = abs(per[0] / per[1] - 1) < 0.08; ok &= t
    print("check 2b: the response is proportional to the ripple (%.0f and %.0f nm per unit of ripple at 0.12%% and 1.1%%) -> %s" % (*per, "PASS" if t else "FAIL"))
    m_, a_acc, fb, wi = 20.0, 20.0, 300.0, 2 * math.pi * 30.0; w = 2 * math.pi * v / PITCH; Kp = m_ * (2 * math.pi * fb) ** 2 / math.sqrt(10.0); during = 1e9 * m_ * a_acc / (Kp * math.sqrt(1 + (wi / w) ** 2)); after = during * math.exp(-0.016 * wi)
    t = 0.2 < per[0] / after < 5.0; ok &= t; R["ripple_hand"] = dict(during_nm_per_unit=round(during), after_16ms_nm_per_unit=round(after), model_nm_per_unit=round(per[0]))
    print("check 2c: a hand estimate - force error over the loop's stiffness at %.1f Hz, %.0f nm per unit of ripple during the acceleration, decayed over 16 ms to %.0f - against the model's %.0f: the same order -> %s" % (v / PITCH, during, after, per[0], "PASS" if t else "FAIL"))
    row0 = L17["tables"]["row_new"]; R["tables_row"] = dict(name="assumed sensor noise (60 pm a sample) and force noise through a simulated loop", at_ceiling=row0, across=T17R["group"]["across"],
                                                            with_ripple={"%g" % r: round(row0 * R["ripple"]["%g" % r]["ratio_drift"], 3) for r in RIPPLES}, noise_doubled=round(2 * row0, 3), pitch_m=PITCH, design_ppm=1e6 * RIPPLE_DESIGN)
    # ------------------------------------------------------------------ 3
    e1 = ref["wafer"]["one"]; yaw = HALF_FIELD * math.sqrt(2) * e1 / BASELINE; tilt = ABBE_ARM * math.sqrt(2) * VERTICAL / BASELINE; fscale = FRAME_PPB * 1e-9 * FRAME_MK * 1e-3 * WAFER_R * 1e9
    R["missing"] = dict(yaw=round(yaw, 4), yaw_nrad=round(1e9 * math.sqrt(2) * e1 * 1e-9 / BASELINE, 3), tilt=round(tilt, 4), tilt_nrad=round(math.sqrt(2) * VERTICAL / BASELINE, 1), abbe_arm_mm=1e3 * ABBE_ARM, baseline_m=BASELINE, frame_scale=round(fscale, 4),
                        mask_table_across=T17R["tables"]["mask_standing"]["one"]["mean3"])
    # ------------------------------------------------------------------ 4
    per = S17["mask_height"]["per_nm"]; k6 = math.tan(math.radians(ANGLE_SRC)) / 4.0; h_front, h_back = FRONT_NC / k6, BACK_NC / k6; nc_pv = math.hypot(h_front, h_back); nc_bound = 0.5 * nc_pv
    t = abs(FRONT_NM * k6 / FRONT_ALL - 1) < 0.06; ok &= t
    print("check 3: the source's own example obeys the conversion used (26.3 nm at 6 degrees and fourfold reduction is %.3f nm at the wafer; the paper prints %.2f) -> %s" % (FRONT_NM * k6, FRONT_ALL, "PASS" if t else "FAIL"))
    R["mask"] = dict(unmapped_nm=S17["mask_height"]["used_nm"], unmapped_row=round(S17["mask_height"]["used_nm"] * per, 4), front_nc_nm=round(h_front, 2), back_nc_nm=round(h_back, 2), nc_pv_nm=round(nc_pv, 2), mapped_nm=round(nc_bound, 2), mapped_row=round(nc_bound * per, 4),
                     share_left=round(FRONT_NC / FRONT_ALL, 2), roadmap_pv_nm=ROADMAP_NC, roadmap_row=round(0.5 * ROADMAP_NC * per, 4), per_nm=per, metrology_6sigma_nm=1.0, metrology_row=round(1.0 * per, 4))
    # ------------------------------------------------------------------ 5: the rows at the ceiling
    mis = B15.MISMATCH; Wh = LT.wafer_at(v, mis); S7, M = LT.mirrors_at(level); tab = dict(along_drift=row0)
    def rows(unlike): return SO.reading(LT.rows_at(Wh, M, S7, level, tab, mis, unlike), "read")
    like, un = rows(False), rows(True); tot = lambda L, i: SO.total(L, i)
    base_t = dict(like=[round(tot(like, i), 3) for i in (0, 1)], unlike=[round(tot(un, i), 3) for i in (0, 1)]); refo = L17["overlay"]["new"]
    t = all(abs(base_t["like"][i] / refo["like"][i] - 1) < 0.01 and abs(base_t["unlike"][i] / refo["unlike"][i] - 1) < 0.01 for i in (0, 1)); ok &= t
    print("check 4: the rows rebuilt at the ceiling give light17.py's figures (alike %.3f / %.3f nm against %.3f / %.3f; unlike %.3f / %.3f against %.3f / %.3f) -> %s   (%.0f s)" % (*base_t["like"], *refo["like"], *base_t["unlike"], *refo["unlike"], "PASS" if t else "FAIL", time.time() - t0), flush=True)
    rip = RIPPLE_DESIGN; f_mask = nc_bound / S17["mask_height"]["used_nm"]
    def change(L, mask=True, ripple=True, missing=True, noise2=False):
        out = []
        for r in L:
            q = dict(r)
            if mask and r["row"].startswith("mask height"): q["one"] = [f_mask * x for x in r["one"]]; q["status"] = "SOURCED"; q["ledger"] = "U21"
            if r["kind"] == "two":
                f = (R["ripple"]["%g" % rip]["ratio_drift"] if ripple else 1.0) * (2.0 if noise2 else 1.0); q["one"] = [f * r["one"][0], (2.0 if noise2 else 1.0) * r["one"][1]]
            out.append(q)
        if missing:
            out += [dict(cause="table attitude", row="table yaw: the field's half-width times the angle two sensors %.1f m apart resolve" % BASELINE, kind="noise", one=[yaw, 0.0], source="COMPUTED", status="COMPUTED", ledger="E54"),
                    dict(cause="table attitude", row="table tilt through an Abbe arm of %.1f mm" % (1e3 * ABBE_ARM), kind="noise", one=[tilt, tilt], source="ALLOWANCE", status="ALLOWANCE", ledger="E54"),
                    dict(cause="frame temperature", row="the frame's scale across the wafer between alignments", kind="bound", one=[fscale, fscale], source="COMPUTED", status="COMPUTED", ledger="E54")]
        return out
    def score(L, U):
        a = [tot(L, i) for i in (0, 1)]; ol = tot(SO.once_a_lot(L), 0); u = [tot(U, i) for i in (0, 1)]
        return dict(like=[round(x, 3) for x in a], spare_like=[round(spare(x, ONE), 1) for x in a], once_a_lot=round(ol, 3), spare_once_a_lot=round(spare(ol, ONE), 1), unlike=[round(x, 3) for x in u], keeps=bool(max(a) <= (1 - RULE) * ONE))
    masks, sem = P17["masks"], P17["sem_as_offset"]; fx = AX["fixed3"]
    def pair(u):
        out = {}
        for c in P17["cases"]:
            pr = [math.sqrt(u[0] ** 2 + f ** 2 + masks ** 2) + o for f, o in zip(c["fixed"], c["offset"])]; out[c["key"]] = dict(pair=[round(x, 3) for x in pr], spare=[round(spare(pr[1], TWO), 1), round(spare(pr[0], TWO), 1)], spare_next=[round(spare(pr[1], NEXT), 1), round(spare(pr[0], NEXT), 1)], keeps=bool(pr[1] <= (1 - RULE) * TWO), keeps_next=bool(pr[1] <= (1 - RULE) * NEXT), outside=bool(pr[1] > TWO))
        ac = {}
        for key, name, f in (("B", "calibrated on device patterns and nothing else", fx["calibrated"]), ("D", "the profile written into one mask, to a curve of order 8", fx["order8"]), ("E", "the profile taken as measured at 17 places", fx["at17"])):
            pr = [math.sqrt(u[1] ** 2 + f_ ** 2 + masks ** 2) + o for f_, o in zip(f, sem)]; ac[key] = dict(name=name, fixed=f, pair=[round(x, 3) for x in pr], spare=[round(spare(pr[1], TWO), 1), round(spare(pr[0], TWO), 1)], spare_next=[round(spare(pr[1], NEXT), 1), round(spare(pr[0], NEXT), 1)], keeps=bool(pr[1] <= (1 - RULE) * TWO), keeps_next=bool(pr[1] <= (1 - RULE) * NEXT), outside=bool(pr[1] > TWO))
        return out, ac
    cases = (("as read at the ceiling (run 3)", dict(mask=False, ripple=False, missing=False)), ("+ the mask's height mapped and written out", dict(mask=True, ripple=False, missing=False)), ("+ force on the fine stage varying with position by %.0f ppm" % (1e6 * rip), dict(mask=True, ripple=True, missing=False)),
             ("+ the rows the budget lacked: ALL OF THIS RUN", dict(mask=True, ripple=True, missing=True)), ("the same, the tables' row doubled (its noise has no anchor)", dict(mask=True, ripple=True, missing=True, noise2=True)))
    R["steps"] = []
    for name, kw in cases:
        s = score(change(like, **kw), change(un, **kw)); s["name"] = name; al, ac = pair(s["unlike"]); s["pair_along"] = al; s["pair_across"] = ac; R["steps"].append(s)
        print("   %-48s alike %.3f / %.3f nm (%+.1f%% / %+.1f%%), once a lot %.3f; unlike %.3f / %.3f; pair along D %.3f-%.3f E %.3f-%.3f; across D %.3f-%.3f E %.3f-%.3f" % (name, *s["like"], *s["spare_like"], s["once_a_lot"], *s["unlike"], *al["D"]["pair"], *al["E"]["pair"], *ac["D"]["pair"], *ac["E"]["pair"]), flush=True)
    t = abs(R["steps"][0]["pair_along"]["E"]["pair"][1] - refo["pair"]["E"]["pair"][1]) < 0.004; ok &= t
    print("check 5: before this run's changes the pair's best case along the scan is light17.py's (%.3f nm against %.3f) -> %s" % (R["steps"][0]["pair_along"]["E"]["pair"][1], refo["pair"]["E"]["pair"][1], "PASS" if t else "FAIL"))
    t = bool(AX["validation_ok"]); ok &= t; print("check 6: across17.py reproduced profile17.py at the nine original places -> %s" % ("PASS" if t else "FAIL"))
    fin = R["steps"][3]; R["final"] = fin
    # what the changing errors may be, for a fifth
    need = {}
    for key, f, off in [(c["key"], c["fixed"][1], c["offset"][1]) for c in P17["cases"]]:
        q = ((1 - RULE) * TWO - off) ** 2 - f ** 2 - masks ** 2; need["along " + key] = round(math.sqrt(q), 3) if q > 0 else None
    for key, f in (("B", fx["calibrated"][1]), ("D", fx["order8"][1]), ("E", fx["at17"][1])):
        q = ((1 - RULE) * TWO - sem[1]) ** 2 - f ** 2 - masks ** 2; need["across " + key] = round(math.sqrt(q), 3) if q > 0 else None
    R["changing_allowed_for_a_fifth"] = need
    # the unmapped mask with everything else in: what the one row is worth
    s_un = score(change(like, mask=False), change(un, mask=False)); al_un, ac_un = pair(s_un["unlike"]); R["without_mask_map"] = dict(like=s_un["like"], unlike=s_un["unlike"], along_E=al_un["E"]["pair"], across_E=ac_un["E"]["pair"], keeps_along_E=al_un["E"]["keeps"])
    s_rm = score(change(like), [dict(q, one=[0.5 * ROADMAP_NC / nc_bound * x for x in q["one"]]) if q["row"].startswith("mask height") else q for q in change(un)]); al_rm, ac_rm = pair(s_rm["unlike"])
    R["roadmap_mask"] = dict(unlike=s_rm["unlike"], along_D=al_rm["D"]["pair"], along_D_keeps=al_rm["D"]["keeps"], along_E=al_rm["E"]["pair"])
    def with_ratio(L, ratio): return [dict(q, one=[q["one"][0] * ratio / R["ripple"]["%g" % rip]["ratio_drift"], q["one"][1]]) if q["kind"] == "two" else q for q in change(L)]
    R["ripple_cases"] = {}
    for r in RIPPLES:
        ratio = R["ripple"]["%g" % r]["ratio_drift"]; sb = score(with_ratio(like, ratio), with_ratio(un, ratio)); alb, acb = pair(sb["unlike"])
        R["ripple_cases"]["%g" % r] = dict(row=R["tables_row"]["with_ripple"]["%g" % r], like=sb["like"], spare_like=sb["spare_like"], unlike=sb["unlike"], along_D=alb["D"]["pair"], along_E=alb["E"]["pair"], keeps_along_D=alb["D"]["keeps"], keeps_along_E=alb["E"]["keeps"], keeps_like=sb["keeps"])
    per_r = (R["ripple"]["%g" % RIPPLE_DESIGN]["along_drift"] ** 2 - base["along_drift"] ** 2) / RIPPLE_DESIGN ** 2      # the ripple adds in quadrature to the noise: variance per unit of ripple squared
    R["ripple_quadrature_nm_per_100ppm"] = round(math.sqrt(max(per_r, 0.0)) * 1e-4, 3)
    R["counts"] = dict(rows=len(change(like)), allowances=sum(1 for q in change(like) if q.get("status") == "ALLOWANCE"), sourced=sum(1 for q in change(like) if q.get("status") == "SOURCED"))
    R["kept_along"] = [k for k, c in fin["pair_along"].items() if c["keeps"]]; R["kept_across"] = [k for k, c in fin["pair_across"].items() if c["keeps"]]; R["kept_both"] = [k for k in R["kept_along"] if k in R["kept_across"]]
    R["validation_ok"] = bool(ok); print("(%d s)" % (time.time() - t0)); return R

def table(R):
    m, t, g = R["mask"], R["tables_row"], R["missing"]
    L = ["| Row | Before this run | Now | What it is |", "|---|---|---|---|",
         "| Mask height | %.0f nm at the mask: %.3f nm at the wafer | %.1f nm: %.3f nm | SOURCED: what mapping the blank and pre-distorting the pattern left on a 2016 example mask (front %.1f nm, back %.1f nm, peak to valley); the roadmap figure for this node, %.1f nm, would be %.3f nm |" % (m["unmapped_nm"], m["unmapped_row"], m["mapped_nm"], m["mapped_row"], m["front_nc_nm"], m["back_nc_nm"], m["roadmap_pv_nm"], m["roadmap_row"]),
         "| The two tables between two layers, along the scan | %.3f nm | %.3f nm | STILL assumed sensor noise (60 pm a sample) and force noise through a simulated loop, now with the row below in it; the whole row doubled, since nothing anchors the noise, %.3f nm |" % (t["at_ceiling"], t["with_ripple"]["%g" % RIPPLE_DESIGN], 2 * t["with_ripple"]["%g" % RIPPLE_DESIGN]),
         "| - force on the fine stage varying with position | not modelled | %.0f ppm: the row x %.2f; %.0f ppm: x %.2f | ALLOWANCE in a MODEL: the size already allowed for gain drift in a lot; pitch %.0f mm assumed |" % (1e6 * RIPPLE_DESIGN, R["ripple"]["%g" % RIPPLE_DESIGN]["ratio_drift"], 1e6 * RIPPLES[0], R["ripple"]["%g" % RIPPLES[0]]["ratio_drift"], 1e3 * t["pitch_m"]),
         "| - a table driven directly by a planar motor | not considered | %.2f%% of ripple: %.1f nm; %.1f%%: %.0f nm | REJECTED: the two measured ripples read are %d and %d times the allowance; the fine stage must not see them |" % (100 * RIPPLES_READ[0], t["with_ripple"]["%g" % RIPPLES_READ[0]], 100 * RIPPLES_READ[1], t["with_ripple"]["%g" % RIPPLES_READ[1]], round(RIPPLES_READ[0] / RIPPLE_DESIGN), round(RIPPLES_READ[1] / RIPPLE_DESIGN)),
         "| Table yaw | no row | %.4f nm | COMPUTED: %.0f mm x %.2f nrad; the %.1f m between sensors is assumed |" % (g["yaw"], 1e3 * HALF_FIELD, g["yaw_nrad"], g["baseline_m"]),
         "| Table tilt | no row | %.3f nm | ALLOWANCE: %.1f nrad through an Abbe arm of %.1f mm, which it makes a requirement |" % (g["tilt"], g["tilt_nrad"], g["abbe_arm_mm"]),
         "| Frame scale across the wafer | no row | %.4f nm | COMPUTED from the frame's own expansion and temperature bound |" % g["frame_scale"],
         "| Mask table across the scan | in the across-scan table figure | %.3f nm in one exposure | unchanged: it has been there since the tables were re-run |" % g["mask_table_across"]]
    M = ["| The budget as read, at the ceiling | Alike, along / across, nm (1.4 nm) | To spare | Image re-zeroed once a lot, nm | Changing errors between unlike layers, nm |", "|---|---|---|---|---|"]
    for s in R["steps"]: M.append("| %s | %.3f / %.3f | %+.1f%% / %+.1f%% | %.3f (%+.1f%%) | %.3f / %.3f |" % (s["name"], *s["like"], *s["spare_like"], s["once_a_lot"], s["spare_once_a_lot"], *s["unlike"]))
    f = R["final"]; P = ["| The pair of layers a chip uses, with all of this run in (2.0 nm) | Fixed term, nm | The pair, nm | To spare under 2.0 nm | Under 1.9 nm | A fifth under 2.0? |", "|---|---|---|---|---|---|"]
    P17 = _r("budget/placed17.results.json"); nm = {c["key"]: (c["name"], c["fixed"]) for c in P17["cases"]}
    yes = lambda c: "expected, under the conditions below" if c["keeps"] else ("NO: outside 2.0 nm at the upper end" if c["outside"] else "NO")
    for k in "ABCDE":
        c = f["pair_along"][k]; P.append("| ALONG the scan, %s. %s | %.2f-%.2f | %.3f-%.3f | %+.1f%% to %+.1f%% | %+.1f%% to %+.1f%% | %s |" % (k, nm[k][0], *nm[k][1], *c["pair"], *c["spare"], *c["spare_next"], yes(c)))
    for k in "BDE":
        c = f["pair_across"][k]; P.append("| ACROSS the scan, %s. %s | %.2f-%.2f | %.3f-%.3f | %+.1f%% to %+.1f%% | %+.1f%% to %+.1f%% | %s |" % (k, c["name"], *c["fixed"], *c["pair"], *c["spare"], *c["spare_next"], yes(c)))
    return "\n".join(L) + "\n\n" + "\n".join(M) + "\n\n" + "\n".join(P)

def main():
    R = build(); print("\n" + table(R))
    print("\nallowed changing errors for a fifth:", R["changing_allowed_for_a_fifth"]); print("without the mask map:", R["without_mask_map"]); print("roadmap mask:", R["roadmap_mask"]); print("ripple cases:", json.dumps(R["ripple_cases"])); print("hand:", R["ripple_hand"], R["ripple_quadrature_nm_per_100ppm"]); print("counts:", R["counts"], "kept along", R["kept_along"], "across", R["kept_across"], "both", R["kept_both"]); print("missing:", R["missing"]); print("mask:", R["mask"])
    R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest(); json.dump(R, open(HERE + "/rows17.results.json", "w"), indent=1, sort_keys=True)
    print("\nvalidation: %s" % ("ALL PASS" if R["validation_ok"] else "FAIL")); return 0 if R["validation_ok"] else 1
if __name__ == "__main__": sys.exit(main())
