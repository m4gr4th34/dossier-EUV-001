#!/usr/bin/env python3
"""Chapter 2, chain 10 run 8 (ledger E68): THE DRAFTER'S RERUNS OF THE TWELFTH REFEREE PASS.

The twelfth referee (report, figures and tamper list kept whole in blueprint/referee/twelfth_*) rebuilt version 1.7's figures with
its own code and found them to agree. Its findings are about what the figures leave out. This script reruns, with the dossier's own
rows and drawing, every figure of those findings that can be rerun, and compares each with the referee's own figure
(referee/twelfth_figures.json) within a stated tolerance. It edits no model: the rows are those of pair20.rows_of_the_position's
steps (repeated here with the number of wafers in the average as an argument) and the totals are eleventh17.total's.

 1. CHECK: with ten wafers in the average the rows give the figures on file (1.295 / 1.343 nm).
 2. Finding 4, THE START OF A LOT: the same rows with 1, 2, 3 and 5 readings in the average in both layers; and a whole lot of 25
    wafers with the average started afresh at its first wafer, each layer's wafer anywhere in its lot (drawn class by class: a
    pair of wafers with a and b readings is given the two layers' mean variance; an approximation, said as such).
 3. Finding 4, the mask-alignment row at the published reading (0.43 nm) in place of its picked 0.10 nm.
 4. Finding 3, the picked rows 10% and 25% larger; finding 9, mask clamping at the one measured figure in the ledger (0.62 nm).
 5. Finding 7, the published 0.43 nm read as one standard deviation.
 6. Finding 6, the light chain: the product of the factors BT-04 lists, the factor it does not list, and what the share and the
    illuminator's need would be if the dose loop's hold-back were counted once; dose at the requirement's own 0.35%.
NOT rerun: the false-fail rate of the top overlay test (finding 2), the unlike total by the printed rule (finding 17), the trend
fit the referee tried. Run: python3 twelfth17.py (about four minutes). Writes twelfth17.results.json."""
import sys, os, json, math, hashlib, io, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
def _r(p): return json.load(open(HERE + "/../" + p))
def spare(v, t): return 100.0 * (t - v) / t
def build():
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        import pair20 as P, eleventh17 as E
        like0, un0, SO, RW, LT = E.rows_both()
    SD = _r("budget/seeds17.results.json")["budget"]; REF = json.load(open(HERE + "/../referee/twelfth_figures.json")); L20 = _r("budget/light20.results.json"); HD = _r("budget/hand20.results.json")
    row = lambda L, s: [q for q in L if q["row"].startswith(s)][0]
    def swap(L, s, one, **kw): return [dict(q, one=one, **kw) if q["row"].startswith(s) else q for q in L]
    SINGLE = round(P.PUBLISHED * math.sqrt(P.WAFERS), 2); core = math.sqrt(row(like0, "scale across the scan")["one"][1] ** 2 - P.SENSOR_WAS ** 2)
    fs15 = RW.FRAME_PPB * 1e-9 * P.MK_BOUND * 1e-3 * RW.WAFER_R * 1e9; edge = P.MARK * math.sqrt(5.0 / 60.0)
    def frame(L, f): return [dict(q, one=[x * f / P.IN_WAFER for x in q["one"]]) if "inside one wafer: a fifth of the bound" in q["row"] else q for q in L]
    def stale(L): return swap(swap(swap(L, "the frame's scale across the wafer", [fs15, fs15]), "alignment sensor and mark quality", [edge, edge]), "heat removal by the plates", row(L, "heat removal by the plates")["one"], status="ALLOWANCE")
    def reading(L, r_): return swap(swap(L, "the per-wafer reading", [r_, r_]), "scale across the scan", [0.0, math.hypot(core, r_)])
    def plate(L, p_): return swap(L, "the alignment sensor reading the plate", [p_, p_])
    lag = lambda N: min(1.0, P.IN_WAFER + (N - 1) / float(P.LOT))
    def tables(L): return [dict(q, one=list(SD["row_new"])) if q["kind"] == "two" else q for q in L]
    def position(L, inv_n, f, single=SINGLE): return plate(reading(frame(stale(tables(L)), f), single * math.sqrt(inv_n)), P.MARK / math.sqrt(P.MARKS) * math.sqrt(inv_n))
    def at(L, N, single=SINGLE): return position(L, 1.0 / N, lag(N), single)
    both = lambda L: [round(E.total(L, i), 3) for i in (0, 1)]
    R = {}; ok = True; cmp_ = {}
    def agree(name, mine, key, tol):
        ref = REF[key]; a = np.atleast_1d(np.array(mine, float)); b = np.atleast_1d(np.array(ref, float)); t = bool(np.all(np.abs(a - b) <= tol * np.abs(b)))
        cmp_[name] = dict(mine=mine, referee=ref, tolerance=tol, agrees=t); print("   %-78s mine %s, the referee's %s -> %s" % (name, mine, ref, "agrees" if t else "DOES NOT AGREE")); return t
    ten = both(at(like0, 10)); t = ten == SD["position_new"]; ok &= t
    print("1. ten wafers in the average: %.3f / %.3f nm (on file %.3f / %.3f) -> %s" % (*ten, *SD["position_new"], "PASS" if t else "FAIL")); R["ten"] = ten
    print("2. the start of a lot (finding 4)")
    R["start"] = {}
    for N in (1, 2, 3, 5):
        v = both(at(like0, N)); R["start"][str(N)] = dict(like=v, spare=[round(spare(x, 1.4), 1) for x in v]); agree("layers alike, %d reading(s) in the average in both layers" % N, v, "lot_start_alike_both_layers_at_N%d" % N, 0.02)
    ns = list(range(1, P.WAFERS + 1)); w = {n: 1.0 / P.LOT for n in ns}; w[P.WAFERS] = (P.LOT - P.WAFERS + 1.0) / P.LOT; tot = 2000000
    def lot(L):
        out = []
        for i in (0, 1):
            parts = []
            for a in ns:
                for b in ns:
                    if b < a: continue
                    wt = w[a] * w[b] * (1 if a == b else 2); n_ = int(round(wt * tot))
                    if n_ < 1: continue
                    Lc = position(L, 0.5 * (1.0 / a + 1.0 / b), math.sqrt(0.5 * (lag(a) ** 2 + lag(b) ** 2)))
                    parts.append(np.abs(E.draw(Lc, i, n=n_, seed=1000 + 31 * a + b)))
            d = np.concatenate(parts); out.append((round(float(np.percentile(d, 99.73)), 3), round(float(np.mean(d > 1.4)), 4)))
        return out
    lm = lot(like0); R["lot"] = dict(like=[lm[0][0], lm[1][0]], beyond=[lm[0][1], lm[1][1]], allowed=0.0027, wafers=P.LOT)
    agree("a whole lot of %d, the average started afresh, along the scan" % P.LOT, lm[0][0], "lot_start_alike_lot_mix_along", 0.04); agree("the same across the scan", lm[1][0], "lot_start_alike_lot_mix_across", 0.04)
    lu = lot(un0); R["lot"]["unlike"] = [lu[0][0], lu[1][0]]
    agree("unlike layers over such a lot, along the scan", lu[0][0], "lot_start_unlike_changing_along_average_restarted_each_lot", 0.04); agree("the same across the scan", lu[1][0], "lot_start_unlike_changing_across_average_restarted_each_lot", 0.04)
    print("3. the mask-alignment row at the published reading (finding 4)")
    pos = at(like0, 10); v = both(swap(pos, "the mask alignment sensor", [P.PUBLISHED, P.PUBLISHED])); R["mask_alignment_at_published"] = v; agree("mask-alignment row at %.2f nm" % P.PUBLISHED, v, "sensitivity_alike_mask_alignment_row_at_0.43", 0.02)
    print("4. the picked rows larger (finding 3); mask clamping as measured (finding 9)")
    def scaled(L, f): return [dict(q, one=[x * f for x in q["one"]]) if q["status"] == "ALLOWANCE" else q for q in L]
    npick = sum(1 for q in pos if q["status"] == "ALLOWANCE"); R["picked_rows"] = npick; R["picked"] = {}
    for f, key in ((1.1, "overlay_alike_picked_x1.1"), (1.25, "overlay_alike_picked_x1.25")):
        v = both(scaled(pos, f)); R["picked"]["%.2f" % f] = v; agree("the %d picked rows x %.2f" % (npick, f), v, key, 0.02)
    v = both(swap(pos, "mask clamping", [0.62, 0.62])); R["clamping_062"] = v; agree("mask clamping at 0.62 nm", v, "sensitivity_alike_mask_clamping_0.62", 0.02)
    print("5. the published 0.43 nm read as one standard deviation (finding 7)")
    v = both(at(like0, 10, single=3 * SINGLE)); R["one_sigma"] = v; agree("0.43 nm as one standard deviation", v, "sensitivity_alike_if_0.43_is_one_sigma", 0.02)
    print("6. the light chain and dose (finding 6)")
    listed = 0.67 ** 10 * 0.65 * 0.80 * 0.97 * 0.95; src = open(HERE + "/../light/budget.py").read(); has = '("held back for dose control", 0.90' in src
    share = listed * 0.90 * L20["floor"]["allocation_percent"] / 100.0; t = has and abs(100 * share - L20["cases"]["A1"]["share_percent"]) < 0.006; ok &= t
    R["chain"] = dict(listed_percent=round(100 * listed, 3), with_hold_back_percent=round(100 * listed * 0.90, 3), hold_back=0.90, in_script=bool(has), share_percent=round(100 * share, 3),
                      share_if_counted_once_percent=round(100 * listed * L20["floor"]["allocation_percent"] / 100.0, 3), illuminator_for_a_fifth_if_counted_once_percent=round(L20["floor"]["for_a_fifth_percent"] * 0.90, 1))
    print("   the factors the source-to-wafer test lists multiply to %.3f%%; with the 0.90 held back for dose control %.3f%%; times the illuminator's %.0f%%: %.3f%% (the share on file %.2f%%) -> %s" % (100 * listed, 100 * listed * 0.90, L20["floor"]["allocation_percent"], 100 * share, L20["cases"]["A1"]["share_percent"], "PASS" if t else "FAIL"))
    agree("the listed factors' product, percent", round(100 * listed, 4), "light_chain_product_of_BT04_listed_factors_percent", 0.001); agree("with the unlisted 0.90, percent", round(100 * listed * 0.90, 4), "light_chain_with_unlisted_0.90_percent", 0.001)
    dreq = round(HD["dose"]["source_may_be_percent"], 2); dt = math.hypot(dreq, 0.2); R["dose"] = dict(source_percent=dreq, sensor_percent=0.2, total_percent=round(dt, 3), spare_percent=round(spare(dt, 0.5), 1), source_for_a_fifth_percent=round(math.sqrt(0.4 ** 2 - 0.2 ** 2), 4))
    agree("dose to spare at the requirement's own %.2f%%" % dreq, round(spare(dt, 0.5), 2), "dose_spare_at_source_0.35_percent", 0.01)
    R["against_referee"] = cmp_; R["agree"] = sum(1 for v in cmp_.values() if v["agrees"]); R["compared"] = len(cmp_); R["validation_ok"] = bool(ok)
    R["not_rerun"] = ["the false-fail rate of the top overlay test", "the unlike total by the printed rule", "the trend fit"]
    print("\n%d of %d figures agree with the referee's within the stated tolerance; own checks: %s" % (R["agree"], R["compared"], "PASS" if ok else "FAIL"))
    return R
if __name__ == "__main__":
    R = build(); R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest()
    json.dump(R, open(HERE + "/twelfth17.results.json", "w"), indent=1, sort_keys=True); sys.exit(0 if R["validation_ok"] else 1)
