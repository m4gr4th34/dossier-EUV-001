#!/usr/bin/env python3
"""Chapter 2, chain 9 run 2 (ledger E52, G27; sources U14-U18): THE ALLOWANCES, READ - AND THE BUDGET AS THE READING LEAVES IT.

budget15.py (E48, the overlay budget of record of v1.5, NOT changed here) has 31 rows; 18 are ALLOWANCES picked by the drafter.
The tenth referee showed its fifth to spare is lost if those rows are a third larger, and that four of them are values
tightened in chain 4 run 4 with no source. This script puts what was READ on 2026-12-11
(expedition/research_notes/allowances_read_2026-12-11.md) into the same rows and the same typed Monte Carlo:

  noise      x 1.41 between two layers        bound   a slow state inside a bound, unrelated in the two layers (uniform)
  one-sided  half a bound                      two     already the difference between two layers
  rows of one cause share one draw; the total is what 99.73% of the drawn differences stay inside.

Each allowance row now carries ONE status:
  SOURCED    a figure someone published (REPORTED), with its ledger row;
  MODEL      a calculation whose inputs are published figures;
  ALLOWANCE  still picked: nothing read supports its size.
Rule followed: where what was read is LOOSER than the allowance, the looser figure is used, and the four values tightened in
chain 4 run 4 go back to what they were unless a source supports the tighter one.

Three readings of the rows:
  carried   v1.5's rows as they stand (must reproduce budget15.py);
  read      THE BUDGET AS READ: mask height 15 nm (half the 30 nm peak-to-valley of the best mask-flatness class, U14);
            wafer alignment by MODEL, 1 nm (3 sigma) per mark over 60 marks and a three-parameter fit per axis (U15);
            mirror drift back to 0.28 nm and frame drift back to 0.15 nm (nothing read supports the tighter values);
  old tool  'read' with the two rows for which a figure from a 2009-2011 pre-production tool or an old patent exists set to
            it: mask clamping 0.66 nm (U16), frame drift of the order of 0.5 nm over a lot (U18). NOT a description of the
            design: it shows what hardware of that day would give.
Then the pair of layers a chip uses (placed17.py's five cases) with the unlike-layer changing errors of 'read'.
Writes sourced17.results.json; table() is the block BLUEPRINT.md carries between SOURCED17 BEGIN / END."""
import sys, os, math, json, hashlib
import numpy as np
from scipy.special import ndtr
HERE = os.path.dirname(os.path.abspath(__file__))
def _r(p): return json.load(open(HERE + "/../" + p))
ONE, TWO, NEXT, RULE = 1.4, 2.0, 1.9, 0.20                      # U9's two figures; the next generation's scanner budget (U8); a fifth to spare
MASK_HEIGHT_CARRIED, MASK_FLATNESS_PV = 11.0, 30.0             # nm at the mask; SEMI P37's best class, peak-to-valley (U14)
MARK_3S, MARKS, FIT = 1.0, 60, 3                               # nm (3 sigma) per mark on weak marks; marks a wafer; parameters per axis (U15)
MIRROR_BACK, FRAME_BACK = 0.28 / 0.20, 0.15 / 0.10             # chain 4 run 4's tightening undone
CLAMP_OLD, FRAME_OLD, FRAME_LOT = 0.66, 0.5, 0.10              # nm: Hynix 2011 (U16); an old patent's 'order of' (U18); v1.5's per-lot bound
PLATES, FRAME = ("plate reading", "plate"), "frame temperature"
def spare(v, t): return 100.0 * (t - v) / t
def align_model(n=MARKS, r=MARK_3S, p=FIT): return r * math.sqrt(p / float(n))

def load():
    B = _r("budget/budget15.results.json"); src = dict((r["row"], (r["source"], r["ledger"])) for r in B["rows"])
    like = [dict(cause=r["cause"], kind=r["kind"], one=list(r["one"]), source=r["source"], row=r["row"], ledger=r["ledger"]) for r in B["rows"]]
    by_cause = {"wafer pattern": ("SIMULATED", "E20, E48"), "mask's light known": ("COMPUTED", "H17"), "mask model": ("ALLOWANCE", "H6, H15")}
    unlike = []
    for r in B["rows_unlike"]:
        s, l = src.get(r["row"], by_cause.get(r["cause"], ("?", "?"))); assert s != "?", r["row"]
        unlike.append(dict(cause=r["cause"], kind=r["kind"], one=list(r["one"]), source=s, row=r["row"], ledger=l))
    return B, like, unlike

def reading(L, which):
    """The rows under one of the three readings; each row gains 'status' and 'was' (its v1.5 value)."""
    out = []
    for r in L:
        q = dict(r); q["was"] = list(r["one"]); q["status"] = r["source"]; row = r["row"]
        if which != "carried" and r["source"] == "ALLOWANCE":
            if row.startswith("mask height"):
                f = 0.5 * MASK_FLATNESS_PV / MASK_HEIGHT_CARRIED; q["one"] = [f * v for v in r["one"]]; q["status"] = "SOURCED"; q["ledger"] = "U14"
            elif r["cause"] == "wafer alignment":
                a = align_model(); q["one"] = [a, a]; q["status"] = "MODEL"; q["ledger"] = "U15, E52"
            elif r["cause"] in ("mirror sensors", "mirror servo") or row.startswith("mirror mounts"): q["one"] = [MIRROR_BACK * v for v in r["one"]]
            elif row.startswith("frame drift"): q["one"] = [FRAME_BACK * v for v in r["one"]]
            if which == "old tool":
                if row.startswith("mask clamping"): q["one"] = [CLAMP_OLD, CLAMP_OLD]
                elif row.startswith("frame drift"): q["one"] = [FRAME_OLD / FRAME_LOT * v for v in r["one"]]
        out.append(q)
    return out
def once_a_lot(L): return [dict(r, one=[5.0 * v for v in r["one"]]) if r["cause"] == FRAME else r for r in L if r["cause"] not in PLATES]

def draw(L, i=0, n=1000000, seed=17):
    rng = np.random.default_rng(seed); d = np.zeros(n); drv = {}
    u = lambda z: 2 * ndtr(z) - 1
    for r in L:
        if r["cause"] not in drv: drv[r["cause"]] = (rng.standard_normal(n), rng.standard_normal(n))
        za, zb = drv[r["cause"]]; v = r["one"][i]; k = r["kind"]
        if k == "noise": d += v * (za - zb) / 3
        elif k == "bound": d += v * (u(za) - u(zb))
        elif k == "one-sided": d += 0.5 * v * (u(za) - u(zb))
        elif k == "two": d += v * za / 3
        elif k != "repeats": raise ValueError(k)
    return d
def total(L, i=0, **kw): return float(np.percentile(np.abs(draw(L, i, **kw)), 99.73))
def as_tested(L, i=0, lots=200000, seed=23):
    """The same rows scored the way the maker's test is reported to be run (U17): both layers of every wafer of a lot printed with the machine
    in one slow state per layer, positions compared over the field and the wafer, the lot scored by |mean| + 3 sigma. Slow states (bound and
    one-sided rows) are one draw per layer and lot; noise rows and the tables vary from point to point. Returns the median lot, the figure nine
    lots in ten stay inside, three lots in a row at that confidence, and the case with every slow state at opposite limits."""
    rng = np.random.default_rng(seed); b = np.zeros(lots); var = 0.0; worst = 0.0; drv = {}; nz = {}
    for r in L:
        v = r["one"][i]; k = r["kind"]; c = r["cause"]
        if k in ("bound", "one-sided"):
            if c not in drv: drv[c] = (2 * rng.random(lots) - 1, 2 * rng.random(lots) - 1)
            f = v if k == "bound" else 0.5 * v; b += f * (drv[c][0] - drv[c][1]); worst += 2 * f
        elif k == "noise": nz[c] = nz.get(c, 0.0) + v / 3
        elif k == "two": var += (v / 3) ** 2
    var += sum(2 * x * x for x in nz.values()); s3 = 3 * math.sqrt(var); st = np.abs(b) + s3
    return dict(noise_3sigma=round(s3, 3), median_lot=round(float(np.median(st)), 3), nine_lots_in_ten=round(float(np.percentile(st, 90)), 3),
                three_lots_at_nine_in_ten=round(float(np.percentile(st, 100 * 0.9 ** (1 / 3.0))), 3), slow_states_at_opposite_limits=round(worst + s3, 3))
def scaled(L, f, pick): return [dict(r, one=[f * v for v in r["one"]]) if pick(r) else r for r in L]

def pair_cases(ch, chx):
    P = _r("budget/placed17.results.json"); masks = P["masks"]; out = []
    for c in P["cases"]:
        pr = [math.sqrt(ch ** 2 + f ** 2 + masks ** 2) + o for f, o in zip(c["fixed"], c["offset"])]
        out.append(dict(key=c["key"], name=c["name"], fixed=c["fixed"], offset=c["offset"], pair=[round(x, 3) for x in pr], was=c["pair"],
                        spare=[round(spare(pr[1], TWO), 1), round(spare(pr[0], TWO), 1)], spare_next=[round(spare(pr[1], NEXT), 1), round(spare(pr[0], NEXT), 1)],
                        keeps=bool(pr[1] <= (1 - RULE) * TWO), outside=bool(pr[1] > TWO)))
    sem = P["sem_as_offset"]; fx = P["across"]["fixed"]; ax = [math.sqrt(chx ** 2 + f ** 2 + masks ** 2) + o for f, o in zip(fx, sem)]
    room2 = ((1 - RULE) * TWO - sem[1]) ** 2 - ch ** 2 - masks ** 2
    return out, dict(calibrated=[round(x, 3) for x in ax], was=P["across"]["calibrated"], outside=bool(ax[1] > TWO)), (round(math.sqrt(room2), 3) if room2 > 0 else None), masks, sem

def build():
    B, like, unlike = load(); R = dict(requirement=dict(one=ONE, two=TWO, next=NEXT, rule=RULE)); FIFTH = (1 - RULE) * ONE
    def line(L):
        a, x = total(L, 0), total(L, 1); return dict(along=round(a, 3), across=round(x, 3), spare_along=round(spare(a, ONE), 1), spare_across=round(spare(x, ONE), 1), keeps=bool(max(a, x) <= FIFTH), outside=bool(max(a, x) > ONE))
    R["like"] = {}
    for w in ("carried", "read", "old tool"):
        L = reading(like, w); R["like"][w] = dict(per_wafer=line(L), once_a_lot=line(once_a_lot(L)))
    Lr = reading(like, "read"); Ur = reading(unlike, "read"); Uc = reading(unlike, "carried")
    R["unlike"] = dict(carried=dict(along=round(total(Uc, 0), 3), across=round(total(Uc, 1), 3)), read=dict(along=round(total(Ur, 0), 3), across=round(total(Ur, 1), 3)),
                       read_once_a_lot=dict(along=round(total(once_a_lot(Ur), 0), 3), across=round(total(once_a_lot(Ur), 1), 3)))
    R["as_tested"] = dict((w, dict(per_wafer=as_tested(reading(like, w), 0), once_a_lot=as_tested(once_a_lot(reading(like, w)), 0), per_wafer_across=as_tested(reading(like, w), 1))) for w in ("carried", "read"))
    # the statuses of the 18 rows that were allowances
    rows = []
    for r in Lr:
        if r["source"] != "ALLOWANCE": continue
        rows.append(dict(cause=r["cause"], row=r["row"], kind=r["kind"], was=[round(v, 4) for v in r["was"]], now=[round(v, 4) for v in r["one"]], status=r["status"], ledger=r["ledger"], restored=bool(r["status"] == "ALLOWANCE" and abs(r["one"][0] / r["was"][0] - 1) > 1e-6)))
    R["rows"] = rows; R["counts"] = dict(total_rows=len(Lr), were_allowances=len(rows), sourced=sum(r["status"] == "SOURCED" for r in rows), model=sum(r["status"] == "MODEL" for r in rows),
                                         still=sum(r["status"] == "ALLOWANCE" for r in rows), restored=sum(r["restored"] for r in rows))
    still = lambda r: r.get("status") == "ALLOWANCE"
    v_all = [float(np.var(draw(Lr, i))) for i in (0, 1)]; v_no = [float(np.var(draw([r for r in Lr if not still(r)], i))) for i in (0, 1)]
    R["share_of_variance_still_allowance"] = [round(100 * (1 - b / a), 1) for a, b in zip(v_all, v_no)]
    # the factor on the rows still allowances at which the fifth is lost (per-wafer re-zeroing, along the scan)
    lo, hi = 0.0, 3.0
    for _ in range(26):
        m = 0.5 * (lo + hi)
        if total(scaled(Lr, m, still), 0, n=400000) > FIFTH: hi = m
        else: lo = m
    R["factor_fifth_lost"] = round(0.5 * (lo + hi), 3)
    lo, hi = 0.0, 3.0
    for _ in range(26):
        m = 0.5 * (lo + hi)
        if total(scaled(once_a_lot(Lr), m, still), 0, n=400000) > FIFTH: hi = m
        else: lo = m
    R["factor_fifth_lost_once_a_lot"] = round(0.5 * (lo + hi), 3)
    R["rows_alone_zero_allowances"] = dict(along=round(total([r for r in Lr if not still(r)], 0), 3), across=round(total([r for r in Lr if not still(r)], 1), 3))
    # each change alone, on the carried rows
    Lc = reading(like, "carried"); one = {}
    one["mask height 11 -> 15 nm"] = total(scaled(Lc, 0.5 * MASK_FLATNESS_PV / MASK_HEIGHT_CARRIED, lambda r: r["row"].startswith("mask height")), 0)
    one["wafer alignment 0.20 -> %.3f nm" % align_model()] = total(scaled(Lc, align_model() / 0.20, lambda r: r["cause"] == "wafer alignment"), 0)
    one["mirror drift 0.20 -> 0.28 nm"] = total(scaled(Lc, MIRROR_BACK, lambda r: r["cause"] in ("mirror sensors", "mirror servo") or r["row"].startswith("mirror mounts")), 0)
    one["frame drift 0.10 -> 0.15 nm"] = total(scaled(Lc, FRAME_BACK, lambda r: r["row"].startswith("frame drift")), 0)
    one["mask clamping 0.10 -> 0.66 nm (old tool)"] = total(scaled(Lc, CLAMP_OLD / 0.10, lambda r: r["row"].startswith("mask clamping")), 0)
    R["each_alone_along"] = dict((k, [round(v, 3), round(spare(v, ONE), 1)]) for k, v in one.items())
    # what the rows may be, for a fifth: mask clamping alone
    lo, hi = 0.0, 1.0
    for _ in range(24):
        m = 0.5 * (lo + hi)
        if total(scaled(Lr, m / 0.10, lambda r: r["row"].startswith("mask clamping")), 0, n=400000) > FIFTH: hi = m
        else: lo = m
    R["mask_clamping_room_nm"] = round(0.5 * (lo + hi), 3)
    # the alignment model
    R["alignment"] = dict(per_mark_3sigma=MARK_3S, marks=MARKS, parameters_per_axis=FIT, mean_over_wafer=round(align_model(), 4), at_edge=round(MARK_3S * math.sqrt(5.0 / MARKS), 4),
                          marks_for_carried=int(math.ceil(FIT * (MARK_3S / 0.20) ** 2)), marks_for_restored=int(math.ceil(FIT * (MARK_3S / 0.28) ** 2)), per_mark_for_carried_at_60=round(0.20 / math.sqrt(FIT / float(MARKS)), 3))
    R["mask_height"] = dict(carried_nm=MASK_HEIGHT_CARRIED, flatness_pv_nm=MASK_FLATNESS_PV, used_nm=0.5 * MASK_FLATNESS_PV, per_nm=round(math.tan(math.radians(3.86)) / 4.0, 5), before_chain4_nm=16.0)
    # other table, the pair
    ft = B["fixed_to_table"]["between_tables"] if isinstance(B.get("fixed_to_table"), dict) and "between_tables" in B["fixed_to_table"] else 0.316
    ot = math.sqrt(R["like"]["read"]["per_wafer"]["along"] ** 2 + ft ** 2); R["other_table"] = dict(fixed_to_table=ft, along=round(ot, 3), spare=round(spare(ot, TWO), 1))
    cs, ax, room, masks, sem = pair_cases(R["unlike"]["read"]["along"], R["unlike"]["read"]["across"])
    R["pair"] = dict(changing=[R["unlike"]["read"]["along"], R["unlike"]["read"]["across"]], changing_was=[B["unlike"]["along"], B["unlike"]["across"]], masks=masks, sem_as_offset=sem, cases=cs, across=ax,
                     fixed_term_room_for_a_fifth=room, kept=[c["key"] for c in cs if c["keeps"]], outside=[c["key"] for c in cs if c["outside"]])
    cs2, ax2, room2, _, _ = pair_cases(R["unlike"]["read_once_a_lot"]["along"], R["unlike"]["read_once_a_lot"]["across"]); R["pair_once_a_lot"] = dict(cases=[dict(key=c["key"], pair=c["pair"], outside=c["outside"]) for c in cs2])
    # the changing errors the pair may have, for a fifth under 2.0 nm in case D and E
    P = _r("budget/placed17.results.json"); need = {}
    for c in P["cases"]:
        q = ((1 - RULE) * TWO - c["offset"][1]) ** 2 - c["fixed"][1] ** 2 - masks ** 2; need[c["key"]] = round(math.sqrt(q), 3) if q > 0 else None
    R["changing_allowed_for_a_fifth"] = need
    return R

def table(R):
    f2 = lambda v: "%.3g" % v
    L = ["| Row that was an allowance | In v1.5, nm (along / across) | As read, nm | Status after the reading | Ledger |", "|---|---|---|---|---|"]
    for r in R["rows"]:
        st = {"SOURCED": "SOURCED: a published figure", "MODEL": "MODEL on published inputs"}.get(r["status"], "still an ALLOWANCE" + (", put back to its value before chain 4 tightened it" if r["restored"] else ""))
        L.append("| %s: %s | %s / %s | %s / %s | %s | %s |" % (r["cause"], r["row"].split(",")[0].split(" (")[0], f2(r["was"][0]), f2(r["was"][1]), f2(r["now"][0]), f2(r["now"][1]), st, r["ledger"]))
    M = ["| Layers printed alike, one machine, one wafer table (requirement 1.4 nm) | Along the scan, nm | To spare | Across, nm | To spare | A fifth? |", "|---|---|---|---|---|---|"]
    nm = {"carried": "v1.5's rows as they stood", "read": "THE ROWS AS READ", "old tool": "as read, with the two 2009-2011 figures put in (not the design)"}
    for w in ("carried", "read", "old tool"):
        for k, kn in (("per_wafer", "image re-zeroed at every wafer"), ("once_a_lot", "image re-zeroed once a lot")):
            c = R["like"][w][k]; M.append("| %s; %s | %.3f | %+.1f%% | %.3f | %+.1f%% | %s |" % (nm[w], kn, c["along"], c["spare_along"], c["across"], c["spare_across"], "expected" if c["keeps"] else ("NO: OUTSIDE 1.4 nm" if c["outside"] else "NO")))
    N = ["| The pair of layers a chip uses, along the scan (requirement 2.0 nm) | With v1.5's rows, nm | With the rows as read, nm | To spare under 2.0 nm | Under 1.9 nm | A fifth under 2.0? |", "|---|---|---|---|---|---|"]
    for c in R["pair"]["cases"]:
        N.append("| %s. %s | %.3f-%.3f | %.3f-%.3f | %+.1f%% to %+.1f%% | %+.1f%% to %+.1f%% | %s |" % (c["key"], c["name"], *c["was"], *c["pair"], *c["spare"], *c["spare_next"], "expected" if c["keeps"] else ("NO: outside 2.0 nm at the upper end" if c["outside"] else "NO")))
    T = ["| The rows as read, scored as the maker's test is reported to be run: a lot's mean plus three sigma (1.4 nm) | The median lot, nm | Nine lots in ten inside, nm | Three lots in a row, nine times in ten, nm | Every slow state at opposite limits, nm |", "|---|---|---|---|---|"]
    for k, kn in (("per_wafer", "along the scan, image re-zeroed at every wafer"), ("per_wafer_across", "across the scan, image re-zeroed at every wafer"), ("once_a_lot", "along the scan, image re-zeroed once a lot")):
        c = R["as_tested"]["read"][k]; T.append("| %s | %.3f | %.3f | %.3f | %.3f |" % (kn, c["median_lot"], c["nine_lots_in_ten"], c["three_lots_at_nine_in_ten"], c["slow_states_at_opposite_limits"]))
    return "\n".join(L) + "\n\n" + "\n".join(M) + "\n\n" + "\n".join(T) + "\n\n" + "\n".join(N)

def main():
    R = build(); ok = True; B = _r("budget/budget15.results.json"); T10 = _r("budget/tenth17.results.json")
    c = R["like"]["carried"]["per_wafer"]; t = abs(c["along"] / B["record"]["along"] - 1) < 0.01 and abs(c["across"] / B["record"]["across"] - 1) < 0.01; ok &= t
    print("check 1: the carried rows reproduce budget15.py's record (%.3f / %.3f against %.3f / %.3f, own draw) -> %s" % (c["along"], c["across"], B["record"]["along"], B["record"]["across"], "PASS" if t else "FAIL"))
    u = R["unlike"]["carried"]; t = abs(u["along"] / B["unlike"]["along"] - 1) < 0.012 and abs(u["across"] / B["unlike"]["across"] - 1) < 0.012; ok &= t
    print("check 2: and its unlike-layer figure (%.3f / %.3f against %.3f / %.3f) -> %s" % (u["along"], u["across"], B["unlike"]["along"], B["unlike"]["across"], "PASS" if t else "FAIL"))
    _, like, _ = load(); Lc = reading(like, "carried")
    pick_m = lambda r: r["cause"] in ("mirror sensors", "mirror servo", "wafer alignment") or r["row"].startswith("mirror mounts")
    Lt = scaled(scaled(scaled(Lc, 16 / 11.0, lambda r: r["row"].startswith("mask height")), 1.4, pick_m), 1.5, lambda r: r["row"].startswith("frame drift"))
    a, b = total(Lt, 0), total(once_a_lot(Lt), 0); ref = T10["finding13"]; t = abs(a / ref["restored"][0] - 1) < 0.01 and abs(b / ref["restored_once_a_lot"][0] - 1) < 0.01; ok &= t
    print("check 3: the tenth referee's own restoration (16 nm, 0.28, 0.28, 0.15) reproduces tenth17.py (%.3f / %.3f against %.3f / %.3f) -> %s" % (a, b, ref["restored"][0], ref["restored_once_a_lot"][0], "PASS" if t else "FAIL"))
    # the alignment model against a fit drawn at random: 60 marks on a disc, plane fit per axis, error at wafer points
    rng = np.random.default_rng(3); n = MARKS; errs, edge = [], []
    for _ in range(4000):
        rr = np.sqrt(rng.random(n)); th = 2 * math.pi * rng.random(n); A = np.c_[np.ones(n), rr * np.cos(th), rr * np.sin(th)]; y = rng.standard_normal(n) * MARK_3S / 3
        co = np.linalg.lstsq(A, y, rcond=None)[0]; q = np.sqrt(rng.random(40)); ph = 2 * math.pi * rng.random(40); errs.append(co[0] + co[1] * q * np.cos(ph) + co[2] * q * np.sin(ph)); edge.append(co[0] + co[1])
    m3 = 3 * float(np.sqrt(np.mean(np.concatenate(errs) ** 2))); e3 = 3 * float(np.std(edge)); t = abs(m3 / align_model() - 1) < 0.05 and abs(e3 / R["alignment"]["at_edge"] - 1) < 0.08; ok &= t
    print("check 4: the alignment model against 4000 random fits of 60 marks (mean over the wafer %.3f nm against %.3f; at the edge %.3f against %.3f) -> %s" % (m3, align_model(), e3, R["alignment"]["at_edge"], "PASS" if t else "FAIL"))
    R["alignment"]["random_fit"] = [round(m3, 4), round(e3, 4)]
    h = MASK_HEIGHT_CARRIED * R["mask_height"]["per_nm"]; t = abs(h - 0.19) < 0.006; ok &= t
    print("check 5: 11 nm of mask height at 3.86 degrees and fourfold reduction is %.4f nm at the wafer (the row carried 0.19) -> %s" % (h, "PASS" if t else "FAIL"))
    d = [c for c in R["pair"]["cases"] if c["key"] == "D"][0]; hand = math.sqrt(R["pair"]["changing"][0] ** 2 + d["fixed"][1] ** 2 + R["pair"]["masks"] ** 2) + d["offset"][1]; t = abs(hand - d["pair"][1]) < 0.002; ok &= t
    print("check 6: case D by hand, sqrt(%.3f^2 + %.3f^2 + %.3f^2) + %.1f = %.3f -> %s" % (R["pair"]["changing"][0], d["fixed"][1], R["pair"]["masks"], d["offset"][1], hand, "PASS" if t else "FAIL"))
    c = R["as_tested"]["read"]["per_wafer"]; _, like2, _ = load(); Lr2 = reading(like2, "read"); sb = sum((2 * r["one"][0] if r["kind"] == "bound" else r["one"][0]) for r in Lr2 if r["kind"] in ("bound", "one-sided"))
    t = abs(c["slow_states_at_opposite_limits"] - (sb + c["noise_3sigma"])) < 0.002 and c["median_lot"] < c["nine_lots_in_ten"] < c["three_lots_at_nine_in_ten"] < c["slow_states_at_opposite_limits"] and c["noise_3sigma"] < R["like"]["read"]["per_wafer"]["along"]; ok &= t
    print("check 7: scored as the test is run, the limit case is the sum of the slow states' spans plus the noise (%.3f + %.3f = %.3f) and the lot figures are ordered -> %s" % (sb, c["noise_3sigma"], c["slow_states_at_opposite_limits"], "PASS" if t else "FAIL"))
    print("\n" + table(R))
    k = R["counts"]; print("\nrows: %d; were allowances %d; now sourced %d, model %d, still allowances %d (of which put back %d); the rows still allowances carry %.1f%% / %.1f%% of the variance (along / across)" % (k["total_rows"], k["were_allowances"], k["sourced"], k["model"], k["still"], k["restored"], *R["share_of_variance_still_allowance"]))
    print("the fifth is lost when the rows still allowances are multiplied by %.3f (per wafer) / %.3f (once a lot); with every allowance at zero the rest is %.3f / %.3f nm" % (R["factor_fifth_lost"], R["factor_fifth_lost_once_a_lot"], R["rows_alone_zero_allowances"]["along"], R["rows_alone_zero_allowances"]["across"]))
    for kk, v in R["each_alone_along"].items(): print("   alone: %-44s %.3f nm (%+.1f%%)" % (kk, *v))
    print("mask clamping may be at most %.3f nm for a fifth (read: 0.62-0.66 nm on a 2011 tool)" % R["mask_clamping_room_nm"])
    print("alignment:", R["alignment"]); print("unlike layers:", R["unlike"]); print("other table:", R["other_table"])
    print("pair: changing errors allowed for a fifth, by case:", R["changing_allowed_for_a_fifth"], "| across, calibrated only:", R["pair"]["across"], "| fixed-term room:", R["pair"]["fixed_term_room_for_a_fifth"])
    print("pair, image re-zeroed once a lot:", R["pair_once_a_lot"])
    R["validation_ok"] = bool(ok); R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest()
    json.dump(R, open(HERE + "/sourced17.results.json", "w"), indent=1, sort_keys=True)
    print("\nvalidation: %s" % ("ALL PASS" if ok else "FAIL")); return 0 if ok else 1
if __name__ == "__main__": sys.exit(main())
