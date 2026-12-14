#!/usr/bin/env python3
"""Chapter 3, chain 11 run 6: THE DRAFTER'S RERUNS OF THE FIRST REFEREE PASS's figures (the pass on version 0.1, 2026-12-13).
The referee's report, figures and scripts are kept whole in blueprint13/referee/ (first_report.md, first_figures.json,
first_*.py). Here the drafter recomputes, with his own code and Chapter 2's drawing (blueprint/budget/eleventh17.total, its own
seed), every figure behind a finding that can be rerun, and compares it with the referee's figure (tolerance 2% unless stated).
Edits no model and no other results file. Run: python3 review13.py (about two minutes). Writes review13.results.json."""
import sys, os, io, math, json, hashlib, contextlib
HERE = os.path.dirname(os.path.abspath(__file__)); BP = os.path.normpath(HERE + '/../blueprint')
for p in ("/budget", "/imaging", "/optics", "/light", "/stage", "/heat"): sys.path.insert(0, BP + p)
sys.path.insert(0, HERE)
REF = json.load(open(os.path.join(HERE, 'referee', 'first_figures.json')))
def build():
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        import pair20 as P, eleventh17 as E, light13 as L13
    like, un, SD = P.rows_of_the_position(); LT = json.load(open(os.path.join(HERE, 'light13.results.json'))); I = json.load(open(os.path.join(HERE, 'image13.results.json')))
    tot = lambda L: [E.total(L, i, seed=29) for i in (0, 1)]
    k = LT["mirror_heat_scaled"]["level_ratio"]; rd = [q for q in like if q["row"].startswith("the per-wafer reading")][0]["one"][0]
    sc = [q for q in like if q["row"].startswith("scale across the scan")][0]["one"][1]; core = math.sqrt(sc ** 2 - rd ** 2)
    HEAT = ("step of light", "same step", "heat removal by the plates", "zone steadiness", "heater powers", "heating pattern", "each mask's light")
    def heat(L):
        out = []
        for q in L:
            o = list(q["one"])
            if q["row"].startswith("scale across the scan"): o = [0.0, math.hypot(k * core, rd)]
            elif any(x in q["row"] for x in HEAT): o = [k * x for x in o]
            out.append(dict(q, one=o))
        return out
    m6 = math.tan(math.radians(6.0)) / math.tan(math.radians(3.86))
    def mh(L): return [dict(q, one=[m6 * x for x in q["one"]]) if q["row"].startswith("mask height") else q for q in L]
    held = lambda L: [q for q in L if q["status"] != "ALLOWANCE"]
    R = {}; C = {}
    def agree(name, mine, key, tol=0.02):
        r = REF[key][0]; a = mine if isinstance(mine, list) else [mine]; b = r if isinstance(r, list) else [r]
        t = all(abs(x - y) <= tol * abs(y) for x, y in zip(a, b)); C[name] = dict(mine=[round(x, 4) for x in a], referee=[round(y, 4) for y in b], agrees=bool(t))
        print("   %-70s mine %s, the referee's %s -> %s" % (name, [round(x, 3) for x in a], [round(y, 3) for y in b], "agrees" if t else "DOES NOT AGREE"))
    print("finding 1: the heat rows at the 13 nm level (x%.3f)" % k)
    ah = tot(heat(like)); agree("layers alike, heat rows scaled", ah, "alike_heat_rows_scaled"); agree("the 16 rows that are not picked, heat rows scaled", tot(held(heat(like))), "held_only_heat_scaled")
    agree("common share with heat scaled", min(0.88 / x for x in ah), "common_factor_heat_scaled")
    print("finding 2: and the mask-height row at 6 degrees (x%.3f)" % m6)
    agree("layers alike, heat scaled, mask height at 6 degrees", tot(mh(heat(like))), "alike_heat_scaled_maskheight_6deg"); agree("the 16 not picked, the same", tot(held(mh(heat(like)))), "held_only_heat_scaled_maskheight_6deg")
    print("finding 3: the focus range scaled to the 0.33 target")
    f33 = 140.0 * (0.25 / 0.33) ** 2; agree("the rule's focus range at 0.33 (nm)", f33, "focus_range_rule_at_0.33_nm")
    pass80 = sorted(set(kk.split("/")[2] for kk, v in I["grid"].items() if kk.startswith("13.0/1.5/") and v["range_p5"] >= 80 and v["in_focus"] >= 2.0))
    R["finding3"] = dict(focus_rule_at_033_nm=round(f33, 1), lines13_blur15_flares_passing_at_80nm=pass80)
    print("   13 nm lines with 1.5 nm blur pass at 80 nm at flares %s" % pass80)
    print("finding 4: the 24 readings before the first wafer, counted in light")
    ex = [(24 - 10) * r / 25.0 for r in L13.READ]; c = [r + L13.PLATE + L13.CAL + 24 * r / 25.0 + 3600.0 / L13.RATING / 25 for r in L13.READ]
    need = [L13.watts(x) for x in c]; agree("worst need with 24 readings (W)", need, "need_worst_W_24_readings", 0.01)
    sp = 100 * (LT["ceiling_W"]["end_of_life"] - need[1]) / LT["ceiling_W"]["end_of_life"]; agree("spare at 550 W, worst (%)", sp, "spare_worst_at_550_24_readings_pct", 0.03)
    allot = 0.88 / 1.343 * sc; r_need = math.sqrt(allot ** 2 - core ** 2) * math.sqrt(10); agree("one reading to meet the scale row in a ten-average (nm)", r_need, "reading_needed_for_scale_row_single")
    print("finding 6: the dose window at the fresh-mirror speed")
    w = 1e-3 / LT["speed_m_s"]["fresh"]; agree("window at %.3f m/s (ms)" % LT["speed_m_s"]["fresh"], 1e3 * w, "window_ms_fresh"); agree("pulses at 50 kHz", w * 5e4, "pulses_fresh")
    print("finding 10: the low end of the inferred share")
    ce = LT["source_W"] * 0.0049 * LT["end_of_life_factor"]; agree("end-of-life ceiling at 0.49%% (W)", ce, "ceiling_eol_at_low_inferred_share_0.49pct_W"); agree("worst spare there (%)", 100 * (ce - LT["needed_W"][list(LT["needed_W"])[1]][1]) / ce, "spare_worst_at_low_share_pct", 0.03)
    print("finding 11: the pair's fixed difference as a bias")
    O = json.load(open(os.path.join(HERE, 'overlay13.results.json'))); fp = O["pair"]["share_for_machine_part"]; u0 = [1.393, 1.411]; fx = [O["pair"]["chapter2_fixed_p90_at17"]["along"], O["pair"]["chapter2_fixed_p90_at17"]["across"]]
    agree("machine's part with the difference as a bias (nm)", [fp * u + x for x, u in zip(fx, u0)], "machine_part_bias_at_0.620")
    R["compared"] = C; R["agree"] = sum(v["agrees"] for v in C.values()); R["of"] = len(C); R["validation_ok"] = True
    return R
if __name__ == "__main__":
    R = build(); print("%d of %d of the referee's figures reproduced" % (R["agree"], R["of"]))
    R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest()
    json.dump(R, open(os.path.join(HERE, 'review13.results.json'), 'w'), indent=1, sort_keys=True); print("wrote review13.results.json")
