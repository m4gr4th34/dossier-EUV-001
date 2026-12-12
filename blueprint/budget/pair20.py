#!/usr/bin/env python3
"""Chapter 2, chain 10 run 4 (ledger E64, G35): ONE BUDGET FOR THE PAIR OF LAYERS A CHIP USES, ON THE NEW POLES.

The pair: 17 nm lines (leaf-shaped dipole) over contacts at 54 nm pitch (four round poles of radius 0.2236), on one machine and
one wafer table. Until now the pair's figure was sqrt(changing^2 + fixed^2 + masks^2) + offset, with 'fixed' three standard
deviations over a population of machines and places, computed for the poles of version 1.6, and with each condition examined
one at a time. The eleventh referee: that statistic is not what one machine has; the conditions were never at their limits
together; and the fifth was 0.021 nm deep. Here, in one place:
 - CHANGING ERRORS for unlike layers: the 34 rows as chain 10 run 2 left them (the image re-zeroed from a running average of
   ten wafers' readings, three stale inputs corrected) with run 3's tables' row; reproduced before use;
 - THE FIXED DIFFERENCE between the two pole settings from imaging/fixed20.py, for the NEW poles, machine by machine. A
   machine's residual profile along the arc is a fixed function of place, so it is not drawn: its own values, place by place,
   are added to the drawn changing errors and to the two masks' placement, and the pair's figure for that machine is what
   99.73% of those sums stay inside - the budget's own convention. Given for the median machine and for the 90th percentile of
   machines (nine machines in ten do no worse); the budget uses the 90th percentile. Beside it: the old formula, and the fixed
   term as a pure bias (the machine's largest value added to everything else);
 - the device measurement as an OFFSET (0.3 to 0.4 nm);
 - THE JOINT CASE: the 90th-percentile machine, the slow states cycling between their limits, the mask writer at its limit
   (1.19 nm at the mask), the device measurement at 0.4 nm - together.
Scored the two ways of decision D4 until the author rules on U13: the machine's part (changing and fixed, no masks, no offset)
against 1.4 nm, and the whole pair against 2.0 nm with 1.9 nm beside it; along and across the scan.
CHECKS, printed first: the rows reproduce seeds17.py's figures; the place-by-place sum against an exact answer, against plain
drawing and with no profile; the old formula with the old poles reproduces noread17.py's pair.
Edits no model. Run: python3 pair20.py (a few minutes once fixed20.py's profiles exist). Writes pair20.results.json."""
import sys, os, math, json, hashlib
import numpy as np
from scipy.special import ndtr
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__))
for p in ("", "/../imaging", "/../optics"): sys.path.insert(0, HERE + p)
import eleventh17 as E11, fixed20 as FX
def _r(p): return json.load(open(HERE + "/../" + p))
ONE, TWO, NEXT, RULE, PCT = 1.4, 2.0, 1.9, 0.20, 99.73
PUBLISHED, WAFERS, MARK, MARKS, LOT, IN_WAFER, MK_BOUND, SENSOR_WAS = 0.43, 10, 1.0, 16, 25, 0.20, 15.0, 0.035     # noread17.py's constants
WRITER_LIMIT = 1.19; SEM = (0.3, 0.4)
def spare(v, t): return 100.0 * (t - v) / t
def joint(s, prof, lo=0.0, hi=20.0):
    """What 99.73% of |x + p| stay inside, x running over the sorted sample s and p over the values of the profile prof (each place equally likely)."""
    n = float(len(s)); f = lambda q: np.mean((np.searchsorted(s, q - prof, side="right") - np.searchsorted(s, -q - prof, side="left")) / n) - PCT / 100.0
    return float(brentq(f, lo, hi, xtol=1e-5))
def rows_of_the_position():
    """The 34 rows for layers alike and unlike under chain 10 run 2's position with run 3's tables' row (noread17.py's and seeds17.py's steps, reproduced)."""
    like, un, SO, RW, LT = E11.rows_both(); SD = _r("budget/seeds17.results.json")["budget"]; row = lambda L, s: [q for q in L if q["row"].startswith(s)][0]
    def swap(L, s, one, **kw): return [dict(q, one=one, **kw) if q["row"].startswith(s) else q for q in L]
    SINGLE = round(PUBLISHED * math.sqrt(WAFERS), 2); core = math.sqrt(row(like, "scale across the scan")["one"][1] ** 2 - SENSOR_WAS ** 2); fs15 = RW.FRAME_PPB * 1e-9 * MK_BOUND * 1e-3 * RW.WAFER_R * 1e9; edge = MARK * math.sqrt(5.0 / 60.0)
    def frame(L, f): return [dict(q, one=[x * f / IN_WAFER for x in q["one"]]) if "inside one wafer: a fifth of the bound" in q["row"] else q for q in L]
    def stale(L): return swap(swap(swap(L, "the frame's scale across the wafer", [fs15, fs15]), "alignment sensor and mark quality", [edge, edge]), "heat removal by the plates", row(L, "heat removal by the plates")["one"], status="ALLOWANCE")
    def reading(L, r_): return swap(swap(L, "the per-wafer reading", [r_, r_]), "scale across the scan", [0.0, math.hypot(core, r_)])
    def plate(L, p_): return swap(L, "the alignment sensor reading the plate", [p_, p_])
    def position(L): N = WAFERS; return plate(reading(frame(stale(L), min(1.0, IN_WAFER + (N - 1) / float(LOT))), SINGLE / math.sqrt(N)), MARK / math.sqrt(MARKS * N))
    def tables(L): return [dict(q, one=list(SD["row_new"])) if q["kind"] == "two" else q for q in L]
    return position(tables(like)), position(tables(un)), SD
def build():
    R = {}; ok = True; Lk, Un, SD = rows_of_the_position(); NRD = _r("budget/noread17.results.json"); FR = _r("imaging/fixed20.results.json")
    tot = lambda L, i, **kw: E11.total(L, i, **kw)
    a = [round(tot(Lk, i), 3) for i in (0, 1)]; u = [round(tot(Un, i), 3) for i in (0, 1)]; t = a == SD["position_new"] and u == SD["position_unlike_new"] and FR["validation_ok"]; ok &= t
    print("check 1: the rows rebuilt give seeds17.py's figures for chain 10 run 2's position with run 3's row (alike %.3f / %.3f nm, unlike %.3f / %.3f nm) -> %s" % (*a, *u, "PASS" if t else "FAIL"), flush=True)
    R["changing"] = dict(alike=a, unlike=u)
    # the place-by-place sum against an exact answer, against plain drawing, and with no profile
    rng = np.random.default_rng(3); g = np.sort(rng.standard_normal(1000000) * 0.4); b = 0.5; exact = brentq(lambda q: ndtr((q - b) / 0.4) - ndtr((-q - b) / 0.4) - PCT / 100.0, 0, 10); mine = joint(g, np.array([b])); t1 = abs(mine / exact - 1) < 0.01
    prof = np.array([0.3, -0.2, 0.05, 0.6, -0.45]); brute = float(np.percentile(np.abs(g[rng.permutation(len(g))] + prof[rng.integers(0, 5, len(g))]), PCT)); mine2 = joint(g, prof); t2 = abs(mine2 / brute - 1) < 0.01
    mine3 = joint(g, np.zeros(3)); t3 = abs(mine3 / float(np.percentile(np.abs(g), PCT)) - 1) < 0.002; t = t1 and t2 and t3; ok &= t
    print("check 2: the place-by-place sum: a constant offset on Gaussian errors %.4f against the exact %.4f; a five-place profile %.4f against plain drawing %.4f; no profile %.4f against the sample's own percentile -> %s" % (mine, exact, mine2, brute, mine3, "PASS" if t else "FAIL"), flush=True)
    # samples of the changing errors (the budget's own drawing), unlike layers; masks added as noise
    def sample(i, shape="uniform", masks=0.0, seed=41):
        d = E11.draw(Un, i, shape=shape)
        if masks: d = d + np.random.default_rng(seed + i).standard_normal(len(d)) * masks / 3.0
        return np.sort(d)
    masks0 = _r("budget/placed17.results.json")["masks"]; masks_lim = round(math.sqrt(2) * WRITER_LIMIT / 4.0, 3); R["masks"] = dict(carried=masks0, at_writer_limit=masks_lim, writer_limit_nm=WRITER_LIMIT); R["sem"] = list(SEM)
    S = {}
    for i, g_ in ((0, "along"), (1, "across")):
        S[g_] = dict(part=sample(i), whole=sample(i, masks=masks0), part_cyc=sample(i, "cycling"), whole_lim=sample(i, "cycling", masks=masks_lim))
        S[g_]["c"] = dict(part=joint(S[g_]["part"], np.zeros(1)), whole=joint(S[g_]["whole"], np.zeros(1)), part_cyc=joint(S[g_]["part_cyc"], np.zeros(1)), whole_lim=joint(S[g_]["whole_lim"], np.zeros(1)))
    R["no_fixed_term"] = {g_: dict(machine_part=round(S[g_]["c"]["part"], 3), whole=[round(S[g_]["c"]["whole"] + o, 3) for o in SEM], whole_spare=[round(spare(S[g_]["c"]["whole"] + o, TWO), 1) for o in SEM[::-1]], cycling=round(S[g_]["c"]["part_cyc"], 3)) for g_ in S}
    t = abs(S["along"]["c"]["part"] - u[0]) < 0.004 and abs(S["across"]["c"]["part"] - u[1]) < 0.004 and all(abs(S[g_]["c"]["whole"] / math.hypot(u[i], masks0) - 1) < 0.01 for i, g_ in ((0, "along"), (1, "across"))); ok &= t
    print("check 3: with no fixed term the sum returns the changing errors (%.3f / %.3f nm) and, with the two masks drawn in, their sum in quadrature within 1%% (%.3f against %.3f along) -> %s" % (S["along"]["c"]["part"], S["across"]["c"]["part"], S["along"]["c"]["whole"], math.hypot(u[0], masks0), "PASS" if t else "FAIL"), flush=True)
    Zo, Ro = FX.load("old"); Zn, Rn = FX.load("new")
    # the old formula with the old poles: noread17.py's pair along the scan (its changing errors along are these)
    o8 = FR["old"]["range"]["along"]["order8"]["population3"]; nr = NRD["chosen"]["pair"]["along"]["D"]; mp = [round(math.hypot(u[0], f), 3) for f in o8]; wh = [round(math.sqrt(u[0] ** 2 + f ** 2 + masks0 ** 2) + o, 3) for f, o in zip(o8, SEM)]
    t = all(abs(x - y) < 0.003 for x, y in zip(mp + wh, nr["machine_part"] + nr["whole"])); ok &= t
    print("check 4: the old formula with the old poles gives noread17.py's pair along the scan (machine's part %.3f-%.3f, whole %.3f-%.3f nm) -> %s" % (*mp, *wh, "PASS" if t else "FAIL"), flush=True)
    def machines(prof, g_):
        """Per machine: the machine's part and the whole pair by the place-by-place sum; and the bias reading (largest value added)."""
        s = S[g_]; c = s["c"]; out = dict(part=[], whole=[], part_lim=[], whole_lim=[], bias_part=[], bias_whole=[])
        for r in prof:
            out["part"].append(joint(s["part"], r)); out["whole"].append(joint(s["whole"], r)); out["part_lim"].append(joint(s["part_cyc"], r)); out["whole_lim"].append(joint(s["whole_lim"], r))
            m = float(np.abs(r).max()); out["bias_part"].append(c["part"] + m); out["bias_whole"].append(c["whole"] + m)
        return {k: np.array(v) for k, v in out.items()}
    def case(which, RR, g_, k):
        v = {}; i = 0 if g_ == "along" else 1
        for key in ("f2", "f3"):
            M = machines(RR[key][g_][k], g_); pop = 3 * FX.sd(RR[key][g_][k]); med = lambda x: float(np.median(x)); p90 = lambda x: float(np.percentile(x, 90))
            v[key] = dict(old_formula_part=math.hypot(u[i], pop), old_formula_whole=math.sqrt(u[i] ** 2 + pop ** 2 + masks0 ** 2), part_median=med(M["part"]), part_p90=p90(M["part"]), whole_median=med(M["whole"]), whole_p90=p90(M["whole"]),
                          joint_part=p90(M["part_lim"]), joint_whole=p90(M["whole_lim"]), bias_part=p90(M["bias_part"]), bias_whole=p90(M["bias_whole"]))
        rg = lambda q: sorted(v[key][q] for key in ("f2", "f3")); w = lambda q, lo_hi=SEM: [rg(q)[0] + lo_hi[0], rg(q)[1] + lo_hi[1]]; r3 = lambda x: [round(y, 3) for y in x]; sp = lambda x, tg: [round(spare(x[1], tg), 1), round(spare(x[0], tg), 1)]
        out = dict(old_formula=dict(machine_part=r3(rg("old_formula_part")), whole=r3(w("old_formula_whole"))),
                   median=dict(machine_part=r3(rg("part_median")), whole=r3(w("whole_median"))), p90=dict(machine_part=r3(rg("part_p90")), whole=r3(w("whole_p90"))),
                   joint=dict(machine_part=r3(rg("joint_part")), whole=r3([rg("joint_whole")[0] + SEM[1], rg("joint_whole")[1] + SEM[1]])), bias=dict(machine_part=r3(rg("bias_part")), whole=r3(w("bias_whole"))))
        for q in out.values(): q["part_spare"] = sp(q["machine_part"], ONE); q["whole_spare"] = sp(q["whole"], TWO); q["whole_spare_next"] = sp(q["whole"], NEXT); q["part_inside"] = bool(q["machine_part"][1] <= ONE); q["whole_inside"] = bool(q["whole"][1] <= TWO); q["fifth"] = bool(q["machine_part"][1] <= (1 - RULE) * ONE and q["whole"][1] <= (1 - RULE) * TWO)
        return out
    R["cases"] = {}; R["cases_old_poles"] = {}
    for g_ in ("along", "across"):
        R["cases"][g_] = {k: case("new", Rn, g_, k) for k, _ in FX.NAMES[g_]}; R["cases_old_poles"][g_] = {k: case("old", Ro, g_, k) for k in ("order8", "at17")}
        print("   %s: done" % g_, flush=True)
    R["any_fifth"] = bool(any(c[q]["fifth"] for g_ in R["cases"] for c in R["cases"][g_].values() for q in ("p90", "joint")))
    best = R["cases"]["along"]["at17"]; bx = R["cases"]["across"]["at17"]
    R["best"] = dict(along=best["p90"], across=bx["p90"], joint_along=best["joint"], joint_across=bx["joint"])
    # what the changing errors would have to be for a fifth in the best case, the 90th-percentile machine: scale every changing row by a factor
    def need(g_, k, target, with_masks):
        i = 0 if g_ == "along" else 1; base = np.sort(E11.draw(Un, i)); mk = np.random.default_rng(41 + i).standard_normal(len(base)) * masks0 / 3.0; prof = Rn["f2"][g_][k]
        def fig(f):
            s = np.sort(f * E11.draw(Un, i) + (mk if with_masks else 0.0)); return float(np.percentile([joint(s, r) for r in prof[::4]], 90)) + (SEM[1] if with_masks else 0.0)
        return brentq(lambda f: fig(f) - (1 - RULE) * target, 0.2, 1.2, xtol=2e-3)
    fa = need("along", "at17", TWO, True); fb = need("along", "at17", ONE, False)
    R["for_a_fifth"] = dict(whole_factor=round(fa, 2), whole_changing_nm=round(fa * u[0], 3), part_factor=round(fb, 2), part_changing_nm=round(fb * u[0], 3), changing_now=u[0])
    R["validation_ok"] = bool(ok); return R
def table(R):
    f = lambda v: "%.3f-%.3f" % tuple(v); s = lambda v: "%+.1f%% to %+.1f%%" % tuple(v)
    out = ["| The pair of layers, new poles (nm) | Machine's part, median machine | Machine's part, 90th percentile of machines | Against 1.4 nm | Whole pair, median machine | Whole pair, 90th percentile of machines | Against 2.0 nm (1.9 nm) | Whole pair by the old formula | Whole pair, fixed term as a bias |", "|---|---|---|---|---|---|---|---|---|"]
    for g_, head in (("along", "Along the scan"), ("across", "Across the scan")):
        for k, name in FX.NAMES[g_]:
            c = R["cases"][g_][k]; out.append("| %s: %s | %s | %s | %s | %s | %s | %s (%s) | %s | %s |" % (head, name, f(c["median"]["machine_part"]), f(c["p90"]["machine_part"]), s(c["p90"]["part_spare"]), f(c["median"]["whole"]), f(c["p90"]["whole"]), s(c["p90"]["whole_spare"]), s(c["p90"]["whole_spare_next"]), f(c["old_formula"]["whole"]), f(c["bias"]["whole"])))
    out += ["", "| The joint case: 90th-percentile machine, slow states cycling, writer at 1.19 nm, device measurement at 0.4 nm (nm) | Machine's part | Against 1.4 nm | Whole pair | Against 2.0 nm | Against 1.9 nm |", "|---|---|---|---|---|---|"]
    for g_, head in (("along", "Along the scan"), ("across", "Across the scan")):
        for k, name in FX.NAMES[g_]:
            if k in ("marks_ends", "bow"): continue
            j = R["cases"][g_][k]["joint"]; out.append("| %s: %s | %s | %s | %s | %s | %s |" % (head, name, f(j["machine_part"]), s(j["part_spare"]), f(j["whole"]), s(j["whole_spare"]), s(j["whole_spare_next"])))
    n = R["no_fixed_term"]; out += ["", "| With no fixed difference at all (nm) | Machine's part | Whole pair | Against 2.0 nm |", "|---|---|---|---|"]
    for g_, head in (("along", "Along the scan"), ("across", "Across the scan")): out.append("| %s | %.3f | %s | %s |" % (head, n[g_]["machine_part"], f(n[g_]["whole"]), s(n[g_]["whole_spare"])))
    return "\n".join(out)
if __name__ == "__main__":
    R = build(); R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest(); json.dump(R, open(HERE + "/pair20.results.json", "w"), indent=1, sort_keys=True)
    print("\n" + table(R)); print("\nvalidation: %s" % ("ALL PASS" if R["validation_ok"] else "FAIL")); sys.exit(0 if R["validation_ok"] else 1)
