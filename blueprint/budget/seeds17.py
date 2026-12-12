#!/usr/bin/env python3
"""Chapter 2, chain 10 run 3 (ledger E62, G34): THE TABLES ON A THOUSAND SEEDS, AND PASS MARKS SET BY RESAMPLING AND CHECKED.

The eleventh referee's fifth finding: the wafer table's one-exposure figure (0.111 nm) and the mark built on it (0.118 nm, 'failed
one time in twenty by a machine that behaves as the model') came from 30 noise seeds; on 60 and 120 seeds the same figure is
0.127 and 0.135 nm, above the mark. This script
 1. runs the stage model through stage/fast17.py (flex.py's own set-up and read-out with its sample loop in C; checked against
    flex.run at every sample) at the ceiling (0.370 m/s; gain re-identified before each lot, G22; 100 ppm of force varying
    with position on the fine stage, as rows17.py has it), with the RECORD's own function (light17.tables_at) on 30, 60, 120,
    240, 480 and 1000 seeds, and with its own loop on 1000 seeds, which keeps every exposure (the two must agree);
 2. gives each figure at the mean plus three standard deviations with an interval from resampling the seeds;
 3. sets the pass mark of a forty-exposure test by RESAMPLING forty exposures from those thousand, at the value a machine
    behaving as the model exceeds one time in twenty - and then CHECKS that rate on fresh simulated tests (new seeds, new
    calibrations) run three ways: every exposure after its own identification of the gain (what resampling assumes), forty
    exposures over four lots of ten, forty exposures in one lot. Where the check fails, the mark is set from the first half of
    the fresh tests of the way the test will be run, and checked on the second half;
 4. does the same for the two-layer marks (two tables together, along and across the scan);
 5. puts the new two-layer figures into the overlay budget's tables' row and recomputes the like-on-like figures of version
    1.6 and of chain 10 run 2's position (the running average of ten wafers), after reproducing both as they are on file.
The tables' row is and remains the model's ASSUMED sensor noise (60 pm a sample) and force noise through a simulated loop
(U19): more seeds make the arithmetic of that assumption exact; they do not make it a measured property.
Edits no model. Run: python3 seeds17.py (about ten minutes on two cores). Writes seeds17.results.json."""
import sys, os, math, json, hashlib, multiprocessing
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
for p in ("", "/../light", "/../stage", "/../heat", "/../throughput", "/../imaging", "/.."): sys.path.insert(0, HERE + p)
import fast17 as FK, flex, tables17 as T17, light17 as LT, rows17 as RW, eleventh17 as E11
def _r(p): return json.load(open(HERE + "/../" + p))
ONE, RULE, NTEST, POOL, NFRESH, NEPS, RATE, WORSE = 1.4, 0.20, 40, 1000, 1000, 4000, 0.05, 1.25
SERIES = (30, 60, 120, 240, 480, 1000); KINDS = ("wafer", "mask", "step"); WAYS = (("each", 40), ("four", 4), ("one", 1))
PUBLISHED, WAFERS, MARK, MARKS, LOT, IN_WAFER, MK_BOUND, SENSOR_WAS = 0.43, 10, 1.0, 16, 25, 0.20, 15.0, 0.035       # noread17.py's constants (asserted against its results below)
CARRIED = dict(wafer=0.118, step=0.100, mask=0.079, mask_standing=0.050, pair_along=0.423, pair_across=0.214)      # the marks of version 1.6's build tests, as the eleventh referee read them
CARRIED_AS_PRINTED = ("no more than 0.118 nm along the scan", "and 0.100 nm after the sideways step", "no more than 0.079 nm at wafer scale along the scan", "and 0.050 nm standing across it", "by no more than 0.423 nm along the scan and 0.214 nm across it")
def spare(v, t): return 100.0 * (t - v) / t
def m3(a): a = np.asarray(a, float); return float(a.mean() + 3 * a.std())

# ---------------------------------------------------------------------------------------------- the state the runs are made in
class at:
    """Scan speed v and position-dependent force r, through the fast path; everything is put back on leaving."""
    def __init__(self, v, r): self.v, self.r = v, r
    def __enter__(self):
        self.keep = (T17.V1, T17.FIELD_S, T17.NF, flex.run, dict(FK.RIP)); T17.V1 = self.v; T17.FIELD_S = (0.034 + 0.03 - math.sqrt(0.03 ** 2 - 0.013 ** 2)) / self.v; T17.NF = int(round(T17.FIELD_S * T17.FS))
        flex.run = FK.run; FK.RIP["r"] = self.r; FK.RIP["pitch"] = RW.PITCH; return self
    def __exit__(self, *a): T17.V1, T17.FIELD_S, T17.NF, flex.run = self.keep[:4]; FK.RIP.update(self.keep[4])
def model(kind):
    """tables17.py's calibration model for one table: the fixed part beta and the function that estimates the gain error from one move."""
    sens = T17.SENS / T17.base(kind).get("demag", 1.0); r0, r1 = T17.run(kind, 0.0, 1, sens=0.0, fdist=0.0), T17.run(kind, 1e-3, 1, sens=0.0, fdist=0.0); w = T17.window(r0)
    b = r0["err"][:w]; g = (r1["err"][:w] - b) / 1e-3; gg = float(g @ g); beta = float(b @ g) / gg
    def est(ff, s): r = T17.run(kind, ff, s); y = r["err"][:w] + sens * np.random.default_rng(50000 + s).standard_normal(w); return float(y @ g) / gg
    return beta, est
def expose(kind, ff, seed):
    """One exposure: the slit-averaged error over the field (nm), and over the last 100 ms of the run (the table standing)."""
    r = T17.run(kind, ff, seed); j = r["i0"] + int(round(T17.SETTLE * T17.FS)); return r["ma"][j:j + T17.NF] * 1e9, r["ma"][len(r["ma"]) - int(0.1 * T17.FS):] * 1e9
def pool(n):
    """light17.tables_at's procedure, every exposure kept: for each table n exposures (each after its own identification of the gain) and n more with the gain drifted 100 ppm."""
    P = {}; seeds = range(1, n + 1)
    for kind in KINDS:
        beta, est = model(kind); eps = np.array([est(T17.E0, 1000 + s) for s in seeds]) - T17.E0 - beta
        rng = np.random.default_rng(7 + len(kind)); ebar = np.array([rng.choice(eps, T17.NCAL, replace=False).mean() for _ in seeds])
        A = [expose(kind, -(beta + ebar[i]), s) for i, s in enumerate(seeds)]; TR = np.array([a[0] for a in A]); TL = np.array([a[1] for a in A])
        DR = np.array([expose(kind, -(beta + ebar[i]) + 1e-4, 4000 + s)[0] for i, s in enumerate(seeds)]) if kind != "step" else None
        P[kind] = dict(TR=TR, TL=TL, DR=DR, scatter_ppm=1e6 * float(eps.std()))
    return P
def diffs(P, Q):
    """The largest difference over the field between exposure i of P and exposure j of Q, for every i and j (the diagonal is not used)."""
    D = np.zeros((len(P), len(Q)))
    for i in range(len(P)): D[i] = np.abs(P[i][None, :] - Q).max(1)
    return D
def off(D): return D[~np.eye(len(D), dtype=bool)]
def boot_one(x, B=2000, seed=5):
    rng = np.random.default_rng(seed); n = len(x); s = np.array([m3(x[rng.integers(0, n, n)]) for _ in range(B)]); return [float(np.percentile(s, 2.5)), float(np.percentile(s, 97.5))]
def boot_pair(D, B=300, seed=6):
    """Resample the SEEDS (not the pairs): a seed drawn twice gives no pair with itself."""
    rng = np.random.default_rng(seed); n = len(D); out = []
    for _ in range(B):
        ix = rng.integers(0, n, n); S = D[np.ix_(ix, ix)]; out.append(m3(S[ix[:, None] != ix[None, :]]))
    return [float(np.percentile(out, 2.5)), float(np.percentile(out, 97.5))]

# ---------------------------------------------------------------------------------------------- fresh simulated tests (new seeds, new calibrations)
_CTX = {}
def _fresh_test(job):
    """One forty-exposure test of every statistic, on seeds no other part of this script uses. way: lots the forty exposures are spread over (40: each its own)."""
    wi, lots, t = job; out = {}; d = {}; x = {}
    for ki, kind in enumerate(KINDS):
        beta, eps = _CTX[kind]; rng = np.random.default_rng([11, ki, wi, t]); per = NTEST // lots
        cal = lambda: float(rng.choice(eps, T17.NCAL, replace=False).mean())
        ea = np.repeat([cal() for _ in range(lots)], per); eb = np.repeat([cal() for _ in range(lots)], per); sd = [int(x) for x in rng.integers(1 << 20, 1 << 31, 2 * NTEST)]     # seeds drawn at random: the force's phase follows the seed, and consecutive seeds would space the phases evenly
        A = [expose(kind, -(beta + ea[k]), sd[k]) for k in range(NTEST)]; B = [expose(kind, -(beta + eb[k]) + (1e-4 if kind != "step" else 0.0), sd[NTEST + k]) for k in range(NTEST)]
        x[kind] = np.array([np.abs(a[0]).max() for a in A]); out[kind] = m3(x[kind]); d[kind] = np.array([np.abs(a[0] - b[0]).max() for a, b in zip(A, B)])
        if kind == "mask": x["standing"] = np.array([np.abs(a[1]).max() for a in A]); out["standing"] = m3(x["standing"]); d["standing"] = np.array([np.abs(a[1] - b[1]).max() for a, b in zip(A, B)])
    out["pair_along"] = m3(d["wafer"] + d["mask"]); out["pair_across"] = m3(d["step"] + d["standing"])
    out["d"] = {k: [float(v.mean()), float((v ** 2).mean()), len(v)] for k, v in d.items()}; out["x"] = {k: [float(v.mean()), float((v ** 2).mean()), len(v)] for k, v in x.items()}
    return out
def fresh(v, r):
    with at(v, r):
        for ki, kind in enumerate(KINDS):
            beta, est = model(kind); _CTX[kind] = (beta, np.array([est(T17.E0, 9000000 + 100000 * ki + s) for s in range(NEPS)]) - T17.E0 - beta)
        jobs = [(wi, lots, t) for wi, (_, lots) in enumerate(WAYS) for t in range(NFRESH)]
        with multiprocessing.get_context("fork").Pool(2) as pl: res = pl.map(_fresh_test, jobs, chunksize=25)
    F = {}
    for wi, (name, _) in enumerate(WAYS):
        rs = res[wi * NFRESH:(wi + 1) * NFRESH]; F[name] = {k: np.array([x[k] for x in rs]) for k in ("wafer", "mask", "step", "standing", "pair_along", "pair_across")}
        for g in ("d", "x"):
            F[name][g] = {}
            for k in ("wafer", "mask", "step", "standing"):
                n_ = sum(x[g][k][2] for x in rs); mu = sum(x[g][k][0] * x[g][k][2] for x in rs) / n_; ms = sum(x[g][k][1] * x[g][k][2] for x in rs) / n_; F[name][g][k] = mu + 3 * math.sqrt(max(ms - mu * mu, 0.0))
    return F

# ---------------------------------------------------------------------------------------------- the budget rows (noread17.py's transformations, reproduced)
def budget(new_along, new_across):
    like, un, SO, RW_, LT_ = E11.rows_both(); NR = _r("budget/noread17.results.json"); RW17 = _r("budget/rows17.results.json"); I = NR["inputs"]
    assert (PUBLISHED, WAFERS, MARKS) == (I["published_nm"], I["wafers_averaged"], I["plate_marks"]) and NR["chosen"]["N"] == WAFERS
    tot = lambda L, i: E11.total(L, i); both = lambda L: [round(tot(L, i), 3) for i in (0, 1)]; row = lambda L, s: [q for q in L if q["row"].startswith(s)][0]
    def swap(L, s, one, **kw): return [dict(q, one=one, **kw) if q["row"].startswith(s) else q for q in L]
    SINGLE = round(PUBLISHED * math.sqrt(WAFERS), 2); core = math.sqrt(row(like, "scale across the scan")["one"][1] ** 2 - SENSOR_WAS ** 2); fs15 = RW.FRAME_PPB * 1e-9 * MK_BOUND * 1e-3 * RW.WAFER_R * 1e9; edge = MARK * math.sqrt(5.0 / 60.0)
    def frame(L, f): return [dict(q, one=[x * f / IN_WAFER for x in q["one"]]) if "inside one wafer: a fifth of the bound" in q["row"] else q for q in L]
    def stale(L): return swap(swap(swap(L, "the frame's scale across the wafer", [fs15, fs15]), "alignment sensor and mark quality", [edge, edge]), "heat removal by the plates", row(L, "heat removal by the plates")["one"], status="ALLOWANCE")
    def reading(L, r_): return swap(swap(L, "the per-wafer reading", [r_, r_]), "scale across the scan", [0.0, math.hypot(core, r_)])
    def plate(L, p_): return swap(L, "the alignment sensor reading the plate", [p_, p_])
    def position(L): N = WAFERS; return plate(reading(frame(stale(L), min(1.0, IN_WAFER + (N - 1) / float(LOT))), SINGLE / math.sqrt(N)), MARK / math.sqrt(MARKS * N))
    def tables(L, al, ax): return [dict(q, one=[al, ax]) if q["kind"] == "two" else q for q in L]
    two = [q for q in like if q["kind"] == "two"]; assert len(two) == 1; was = [round(x, 3) for x in two[0]["one"]]
    a0, p0 = both(like), both(position(like)); ok = a0 == RW17["final"]["like"] and p0 == NR["cases"]["R3"]["like"]
    a1, p1 = both(tables(like, new_along, new_across)), both(position(tables(like, new_along, new_across))); u1 = both(position(tables(un, new_along, new_across)))
    quad = lambda t, w, n: math.sqrt(max(t ** 2 + n ** 2 - w ** 2, 0.0))          # the independent answer: one row of a sum replaced in quadrature
    q1 = [round(quad(p0[i], was[i], (new_along, new_across)[i]), 3) for i in (0, 1)]
    return dict(row_was=was, row_new=[round(new_along, 3), round(new_across, 3)], v16_was=a0, v16_new=a1, position_was=p0, position_new=p1, position_new_quadrature=q1, position_unlike_new=u1,
                spare_was=[round(spare(x, ONE), 1) for x in p0], spare_new=[round(spare(x, ONE), 1) for x in p1], v16_spare_new=[round(spare(x, ONE), 1) for x in a1], inside=bool(max(p1) <= ONE), fifth=bool(max(p1) <= (1 - RULE) * ONE)), ok

def build():
    R = {}; ok = True; RW17, T17R, E58, L17 = (_r(p) for p in ("budget/rows17.results.json", "budget/tables17.results.json", "budget/eleventh17.results.json", "budget/light17.results.json"))
    REF = json.load(open(HERE + "/../referee/eleventh_figures.json")); rec = open(HERE + "/../referee/BUILD_TESTS.as_refereed_eleventh.md", encoding="utf-8").read()
    assert all(q in rec for q in CARRIED_AS_PRINTED), "the marks carried are not those of the list the eleventh referee read"
    v = RW17["ceiling"]["speed"]; rip = RW.RIPPLE_DESIGN; R["at"] = dict(speed=v, ripple_ppm=1e6 * rip, pool=POOL, fresh_tests=NFRESH, exposures=NTEST, rate=RATE)
    # ------------------------------------------------------------------ checks of the fast path and of this script's loop
    w, wr = FK.selftest(verbose=False); t = max(w, wr) < 1e-4; ok &= t; R["fast_path"] = dict(against_flex_nm=float("%.1e" % w), against_rows17_nm=float("%.1e" % wr))
    print("check 1: the fast path against flex.run and against rows17.py's function with position-dependent force, at every sample: largest difference %.1e / %.1e nm -> %s" % (w, wr, "PASS" if t else "FAIL"), flush=True)
    with at(v, rip): S = {n: LT.tables_at(v, n) for n in SERIES}
    f30 = RW17["ripple"]["%g" % rip]; t = all(abs(S[30][k]["one"] - f30[k]["one"]) < 6e-4 for k in ("wafer", "mask")) and abs(S[30]["along"] - f30["along"]) < 6e-4 and abs(S[30]["along_drift"] - f30["along_drift"]) < 6e-4; ok &= t
    print("check 2: the record's own function through the fast path on 30 seeds gives rows17.py's figures on file (one exposure %.3f / %.3f nm, two layers %.3f, with drift %.3f) -> %s" % (S[30]["wafer"]["one"], S[30]["mask"]["one"], S[30]["along"], S[30]["along_drift"], "PASS" if t else "FAIL"), flush=True)
    e = E58["tables"]["by_seeds"]; t = all(abs(S[n]["wafer"]["one"] - e[str(n)]["wafer_one"]) < 6e-4 and abs(S[n]["along_drift"] - e[str(n)]["along_drift"]) < 6e-4 for n in (60, 120)); ok &= t
    rf = REF["wafer table one exposure, mean+3sd, nm: 30 / 60 / 120 / 240 seeds"]["mine"]; rp = REF["two tables between two layers with drift, nm: 30 / 60 / 120 / 240 seeds"]["mine"]; t2 = abs(S[240]["wafer"]["one"] - rf[3]) < 0.002 and abs(S[240]["along_drift"] - rp[3]) < 0.002; ok &= t2
    print("check 3: on 60 and 120 seeds it gives eleventh17.py's figures (%.3f, %.3f nm) -> %s; on 240 seeds the referee's own run (%.3f nm one exposure, %.3f with drift; here %.3f, %.3f) -> %s" % (S[60]["wafer"]["one"], S[120]["wafer"]["one"], "PASS" if t else "FAIL", rf[3], rp[3], S[240]["wafer"]["one"], S[240]["along_drift"], "PASS" if t2 else "FAIL"), flush=True)
    with at(0.30, 0.0): P0 = pool(120)
    c = T17R["tables"]; mine = dict(step_one=m3(np.abs(P0["step"]["TR"]).max(1)), step_pair=m3(off(diffs(P0["step"]["TR"], P0["step"]["TR"]))), stand_one=m3(np.abs(P0["mask"]["TL"]).max(1)), stand_pair=m3(off(diffs(P0["mask"]["TL"], P0["mask"]["TL"]))), wafer_one=m3(np.abs(P0["wafer"]["TR"]).max(1)), wafer_drift=m3(off(diffs(P0["wafer"]["TR"], P0["wafer"]["DR"]))))
    theirs = dict(step_one=c["step"]["one"]["mean3"], step_pair=c["step"]["pair"]["mean3"], stand_one=c["mask_standing"]["one"]["mean3"], stand_pair=c["mask_standing"]["pair"]["mean3"], wafer_one=c["wafer"]["one"]["mean3"], wafer_drift=c["wafer"]["drift"]["mean3"])
    t = all(abs(mine[k] - theirs[k]) < 6e-4 for k in mine); ok &= t
    print("check 4: this script's own loop at 0.30 m/s without position-dependent force, 120 seeds, gives tables17.py's figures on file (after the step %.3f, its pair %.3f, mask standing %.3f / %.3f, wafer %.3f, with drift %.3f nm) -> %s" % (mine["step_one"], mine["step_pair"], mine["stand_one"], mine["stand_pair"], mine["wafer_one"], mine["wafer_drift"], "PASS" if t else "FAIL"), flush=True)
    with at(v, rip): P = pool(POOL)
    X = dict(wafer=np.abs(P["wafer"]["TR"]).max(1), mask=np.abs(P["mask"]["TR"]).max(1), step=np.abs(P["step"]["TR"]).max(1), standing=np.abs(P["mask"]["TL"]).max(1))
    D = dict(wafer=diffs(P["wafer"]["TR"], P["wafer"]["DR"]), mask=diffs(P["mask"]["TR"], P["mask"]["DR"]), step=diffs(P["step"]["TR"], P["step"]["TR"]), standing=diffs(P["mask"]["TL"], P["mask"]["TL"]), wafer_nodrift=diffs(P["wafer"]["TR"], P["wafer"]["TR"]), mask_nodrift=diffs(P["mask"]["TR"], P["mask"]["TR"]))
    big = S[POOL]; t = abs(m3(X["wafer"]) - big["wafer"]["one"]) < 1e-6 and abs(m3(X["mask"]) - big["mask"]["one"]) < 1e-6 and abs(m3(off(D["wafer"])) + m3(off(D["mask"])) - big["along_drift"]) < 1e-6 and abs(m3(off(D["wafer_nodrift"])) + m3(off(D["mask_nodrift"])) - big["along"]) < 1e-6; ok &= t
    print("check 5: this script's own loop on %d seeds at the ceiling gives what the record's function gives on %d seeds (one exposure %.3f / %.3f nm; two layers with drift %.3f) -> %s" % (POOL, POOL, m3(X["wafer"]), m3(X["mask"]), m3(off(D["wafer"])) + m3(off(D["mask"])), "PASS" if t else "FAIL"), flush=True)
    # ------------------------------------------------------------------ 1-2. the figures and their intervals
    R["series"] = {str(n): dict(wafer_one=round(S[n]["wafer"]["one"], 3), mask_one=round(S[n]["mask"]["one"], 3), along=round(S[n]["along"], 3), along_drift=round(S[n]["along_drift"], 3), scatter_ppm=[round(S[n]["wafer"]["scatter_ppm"], 1), round(S[n]["mask"]["scatter_ppm"], 1)]) for n in SERIES}
    fig = {k: dict(mean3=round(m3(x), 3), median=round(float(np.median(x)), 3), largest=round(float(x.max()), 3), interval=[round(q, 3) for q in boot_one(x)]) for k, x in X.items()}
    bp = {k: boot_pair(D[k]) for k in ("wafer", "mask", "step", "standing")}; pm = {k: m3(off(D[k])) for k in ("wafer", "mask", "step", "standing")}
    along = pm["wafer"] + pm["mask"]; across = pm["step"] + pm["standing"]
    fig["pair_along"] = dict(mean3=round(along, 3), interval=[round(bp["wafer"][0] + bp["mask"][0], 3), round(bp["wafer"][1] + bp["mask"][1], 3)], wafer=round(pm["wafer"], 3), mask=round(pm["mask"], 3))
    fig["pair_across"] = dict(mean3=round(across, 3), interval=[round(bp["step"][0] + bp["standing"][0], 3), round(bp["step"][1] + bp["standing"][1], 3)], step=round(pm["step"], 3), standing=round(pm["standing"], 3))
    R["figures"] = fig; R["scatter_ppm"] = {k: round(P[k]["scatter_ppm"], 1) for k in KINDS}
    print("\nTHE FIGURES ON %d SEEDS (mean plus three standard deviations; 95%% interval from resampling the seeds), nm" % POOL)
    for k, n_ in (("wafer", "wafer table, one exposure, along the scan"), ("step", "wafer table, one exposure, after the sideways step"), ("mask", "mask table, one exposure, along the scan"), ("standing", "mask table standing, across the scan"), ("pair_along", "two tables between two layers, along (100 ppm of drift)"), ("pair_across", "two tables between two layers, across")):
        print("   %-58s %.3f  [%.3f, %.3f]" % (n_, fig[k]["mean3"], *fig[k]["interval"]))
    print("   series of the record's function: " + "; ".join("%d seeds %.3f / %.3f" % (n, S[n]["wafer"]["one"], S[n]["along_drift"]) for n in SERIES) + "  (one exposure / two layers with drift)", flush=True)
    # ------------------------------------------------------------------ 3-4. marks by resampling, checked on fresh tests
    rng = np.random.default_rng(23); NRES = 20000; res = {k: np.array([m3(rng.choice(x, NTEST, replace=False)) for _ in range(NRES)]) for k, x in X.items()}
    def pairs40(Da, Db):
        out = np.zeros(NRES); n = len(Da)
        for q in range(NRES):
            i = rng.integers(0, n, NTEST); j = (i + rng.integers(1, n, NTEST)) % n; i2 = rng.integers(0, n, NTEST); j2 = (i2 + rng.integers(1, n, NTEST)) % n; out[q] = m3(Da[i, j] + Db[i2, j2])
        return out
    res["pair_along"] = pairs40(D["wafer"], D["mask"]); res["pair_across"] = pairs40(D["step"], D["standing"])
    F = fresh(v, rip); carried = CARRIED; ckey = dict(wafer="wafer", step="step", mask="mask", standing="mask_standing", pair_along="pair_along", pair_across="pair_across")
    half = NFRESH // 2; se = lambda p, n: math.sqrt(max(p * (1 - p), 1e-9) / n); M = {}
    for k in ("wafer", "step", "mask", "standing", "pair_along", "pair_across"):
        mk = float(np.percentile(res[k], 100 * (1 - RATE))); m = dict(model=fig[k]["mean3"], model_fresh=round(F["each"]["x"][k] if k in F["each"]["x"] else (F["each"]["d"]["wafer"] + F["each"]["d"]["mask"] if k == "pair_along" else F["each"]["d"]["step"] + F["each"]["d"]["standing"]), 3), carried=carried[ckey[k]], resampled=round(mk, 3))
        m["carried_fails"] = {w_: round(float((F[w_][k] > carried[ckey[k]]).mean()), 3) for w_, _ in WAYS}; m["resampled_fails"] = {w_: round(float((F[w_][k] > round(mk, 3)).mean()), 3) for w_, _ in WAYS}
        m["median_test"] = {w_: round(float(np.median(F[w_][k])), 3) for w_, _ in WAYS}
        a = round(float(np.percentile(F["four"][k][:half], 100 * (1 - RATE))), 3); f2 = float((F["four"][k][half:] > a).mean()); m["set_on_four_lots"] = a; m["its_rate_on_the_other_half"] = round(f2, 3); m["its_rate_se"] = round(se(RATE, half), 3)
        m["power_quarter_worse"] = round(float((WORSE * F["four"][k][half:] > a).mean()), 3); m["rate_holds"] = bool(abs(f2 - RATE) <= 3 * se(RATE, half)); m["resampled_holds_each"] = bool(abs(m["resampled_fails"]["each"] - RATE) <= 3 * se(RATE, NFRESH)); m["resampled_holds_four"] = bool(abs(m["resampled_fails"]["four"] - RATE) <= 3 * se(RATE, NFRESH))
        m["one_lot_rate_at_adopted"] = round(float((F["one"][k] > a).mean()), 3); M[k] = m
    R["marks"] = M
    print("\nMARKS FOR A TEST OF %d EXPOSURES (mean plus three standard deviations of the forty), nm; rates are shares of %d fresh simulated tests" % (NTEST, NFRESH))
    for k, m in M.items():
        print("   %-12s model %.3f (%.3f on the fresh exposures); mark carried %.3f fails %.0f%% / %.0f%% / %.0f%% (each / four lots / one lot); by resampling %.3f fails %.1f%% / %.1f%% / %.1f%%; set on four lots of ten %.3f, fails %.1f%% on the other half (se %.1f%%), a machine a quarter worse %.0f%%; in one lot %.1f%%"
              % (k, m["model"], m["model_fresh"], m["carried"], 100 * m["carried_fails"]["each"], 100 * m["carried_fails"]["four"], 100 * m["carried_fails"]["one"], m["resampled"], 100 * m["resampled_fails"]["each"], 100 * m["resampled_fails"]["four"], 100 * m["resampled_fails"]["one"], m["set_on_four_lots"], 100 * m["its_rate_on_the_other_half"], 100 * m["its_rate_se"], 100 * m["power_quarter_worse"], 100 * m["one_lot_rate_at_adopted"]), flush=True)
    t = all(m["resampled_holds_each"] for m in M.values()); R["resampling_holds_for_its_own_assumption"] = bool(t); R["resampling_fails_for"] = [k for k, m in M.items() if not m["resampled_holds_each"]]; R["resampling_fails_on_four_lots_for"] = [k for k, m in M.items() if not m["resampled_holds_four"]]; t2 = all(m["rate_holds"] for m in M.values()); ok &= t2; R["adopted_rates_hold"] = bool(t2)
    print("check 6: the marks set on the first half of the fresh four-lot tests are failed by %.0f%% +- %.1f%% of the second half for every statistic -> %s   (resampling's own marks, where every exposure has its own calibration: %s; over four lots of ten: %s)" % (100 * RATE, 300 * se(RATE, half), "PASS" if t2 else "FAIL", "all hold" if t else "do NOT hold for " + ", ".join(R["resampling_fails_for"]), "all hold" if not R["resampling_fails_on_four_lots_for"] else "do NOT hold for " + ", ".join(R["resampling_fails_on_four_lots_for"])), flush=True)
    # the independent sample for the rows: fresh pairs against the pool's
    fr = dict(along=F["each"]["d"]["wafer"] + F["each"]["d"]["mask"], across=F["each"]["d"]["step"] + F["each"]["d"]["standing"]); t = fig["pair_along"]["interval"][0] - 0.01 <= fr["along"] <= fig["pair_along"]["interval"][1] + 0.01 and fig["pair_across"]["interval"][0] - 0.01 <= fr["across"] <= fig["pair_across"]["interval"][1] + 0.01; ok &= t
    R["fresh_rows"] = {k: round(x, 3) for k, x in fr.items()}
    print("check 7: the two-layer figures from %d fresh pairs on other seeds: %.3f nm along, %.3f across, against %.3f [%.3f, %.3f] and %.3f [%.3f, %.3f] from the %d seeds -> %s" % (NTEST * NFRESH, fr["along"], fr["across"], along, *fig["pair_along"]["interval"], across, *fig["pair_across"]["interval"], POOL, "PASS" if t else "FAIL"), flush=True)
    # ------------------------------------------------------------------ 5. the budget
    Bd, t = budget(along, across); ok &= t; R["budget"] = Bd
    print("check 8: the rows rebuilt reproduce version 1.6's figure (%.3f / %.3f nm) and chain 10 run 2's position (%.3f / %.3f nm) before the row is changed -> %s" % (*Bd["v16_was"], *Bd["position_was"], "PASS" if t else "FAIL"))
    t = all(abs(a - b) < 0.01 for a, b in zip(Bd["position_new"], Bd["position_new_quadrature"])); ok &= t
    print("check 9: the new figure by the budget's own drawing (%.3f / %.3f nm) against the old figure with the one row replaced in quadrature (%.3f / %.3f nm) -> %s" % (*Bd["position_new"], *Bd["position_new_quadrature"], "PASS" if t else "FAIL"))
    print("\nTHE BUDGET: the tables' row %.3f / %.3f nm (was %.3f / %.3f); version 1.6's figure %.3f / %.3f (was %.3f / %.3f); the position of chain 10 run 2 %.3f / %.3f nm (%+.1f%% / %+.1f%% under %.1f nm; was %.3f / %.3f)"
          % (*Bd["row_new"], *Bd["row_was"], *Bd["v16_new"], *Bd["v16_was"], *Bd["position_new"], *Bd["spare_new"], ONE, *Bd["position_was"]))
    R["validation_ok"] = bool(ok); return R
NAMES = (("wafer", "Wafer table, one exposure, along the scan"), ("step", "Wafer table, one exposure, after the sideways step"), ("mask", "Mask table, one exposure, along the scan"), ("standing", "Mask table standing, across the scan"),
         ("pair_along", "Two tables between the two exposures of a pair, along the scan"), ("pair_across", "Two tables between the two exposures of a pair, across the scan"))
def table(R):
    S, fig, M, Bd = R["series"], R["figures"], R["marks"], R["budget"]; pc = lambda x: "%.1f%%" % (100 * x)
    out = ["| Seeds | Wafer table, one exposure (nm) | Mask table, one exposure (nm) | Two tables between two layers (nm) | The same with 100 ppm of drift: the budget's row (nm) |", "|---|---|---|---|---|"]
    for n in sorted(S, key=int): out.append("| %s | %.3f | %.3f | %.3f | %.3f |" % (n, S[n]["wafer_one"], S[n]["mask_one"], S[n]["along"], S[n]["along_drift"]))
    out.append("| 95%% interval at %d seeds | %.3f to %.3f | %.3f to %.3f | | %.3f to %.3f |" % (R["at"]["pool"], *fig["wafer"]["interval"], *fig["mask"]["interval"], *fig["pair_along"]["interval"]))
    out += ["", "| Statistic of a forty-exposure test | Model expects: 1000 seeds / 40,000 fresh exposures (nm) | Mark carried in version 1.6 (nm) | Tests failing it: four lots of ten | Mark by resampling (nm) | Tests failing it: own calibration each / four lots / one lot | Mark set on four lots of ten (nm) | Failing it, other half of the tests | A machine a quarter worse fails |", "|---|---|---|---|---|---|---|---|---|"]
    for k, name in NAMES:
        m = M[k]; out.append("| %s | %.3f / %.3f | %.3f | %s | %.3f | %s / %s / %s | %.3f | %s | %s |" % (name, m["model"], m["model_fresh"], m["carried"], pc(m["carried_fails"]["four"]), m["resampled"], pc(m["resampled_fails"]["each"]), pc(m["resampled_fails"]["four"]), pc(m["resampled_fails"]["one"]), m["set_on_four_lots"], pc(m["its_rate_on_the_other_half"]), pc(m["power_quarter_worse"])))
    out += ["", "| The overlay budget, layers printed alike | Along the scan (nm) | Across the scan (nm) |", "|---|---|---|",
            "| The tables' row as carried | %.3f | %.3f |" % tuple(Bd["row_was"]), "| The tables' row on %d seeds | %.3f | %.3f |" % (R["at"]["pool"], *Bd["row_new"]),
            "| Version 1.6's figure as printed (one fine reading at every wafer) | %.3f | %.3f |" % tuple(Bd["v16_was"]), "| The same with the new row | %.3f | %.3f |" % tuple(Bd["v16_new"]),
            "| Chain 10 run 2's position (a running average of ten wafers) as on file | %.3f | %.3f |" % tuple(Bd["position_was"]), "| The same with the new row | %.3f | %.3f |" % tuple(Bd["position_new"]),
            "| Spare under 1.4 nm with the new row | %+.1f%% | %+.1f%% |" % tuple(Bd["spare_new"])]
    return "\n".join(out)
if __name__ == "__main__":
    R = build(); R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest(); json.dump(R, open(HERE + "/seeds17.results.json", "w"), indent=1, sort_keys=True)
    print("\n" + table(R)); print("\nvalidation: %s" % ("ALL PASS" if R["validation_ok"] else "FAIL")); sys.exit(0 if R["validation_ok"] else 1)
