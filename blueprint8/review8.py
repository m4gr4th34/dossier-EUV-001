#!/usr/bin/env python3
"""Chapter 4: THE DRAFTER'S RERUNS OF THE FIRST REFEREE PASS's figures (blueprint8/referee/first_figures.json), each from the chapter's
own models and results, compared within a stated tolerance. Edits no model and no other results file.
  finding 1: what the chapter's time and light model needs at the wafer for the maker's reported 175 wph at 50 mJ/cm2, with no readings,
             no margin and fresh mirrors (80 m/s2, 192 fields, 4 s exchange); and what it makes at 1000 W of source, fresh mirrors, with no per-wafer
             costs (the referee's basis; also printed with the lowest per-wafer costs);
  finding 2: the heat rows the budget actually uses, as a fraction of Chapter 2's (share x heat factor x scale with light), and per watt;
  finding 3: the maker's reticle-stage 32 g in m/s2 against the 640 m/s2 asked;
  finding 6: the room left for the pair's fixed difference against 0.56 nm (a fifth) instead of 0.7 nm;
  finding 9: the spare that 36 nm of focus keeps over 29 nm.
Run: python3 review8.py (seconds). Writes review8.results.json."""
import os, sys, json, math, hashlib, io, contextlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
with contextlib.redirect_stdout(io.StringIO()):
    import budget8 as B
L13 = B.L13
def build():
    REF = json.load(open(os.path.join(HERE, 'referee', 'first_figures.json'))); BR = json.load(open(os.path.join(HERE, 'budget8.results.json'))); O = BR["overlay"]
    mine = {}
    with B.machine(B.RATING8, B.DOSE8, B.FIELDS8, B.FIELD8, B.CHAIN8, B.EOL8, BR["accel_chosen_m_s2"]):
        mine["model_wafer_W_for_maker_175wph"] = L13.watts(0.0, target=175.0, dose=500.0)
        mine["model_wph_at_1000W"] = L13.wph(1000.0 * L13.share(L13.CHAIN), 0.0, dose=500.0)          # the referee's basis: no per-wafer costs
        with_costs = L13.wph(1000.0 * L13.share(L13.CHAIN), L13.READ[0] + L13.PLATE + L13.CAL, dose=500.0)
    mine["heat_rows_of_chapter2"] = O["common_share"] * BR["heat_q_chosen"] * O["heat_factor"]
    mine["heat_per_watt_required"] = O["common_share"] * BR["heat_q_chosen"]
    mine["mask_accel_m_s2_vs_maker_32g"] = 32 * 9.80665
    mine["fixed_term_room_nm_vs_fifth"] = math.sqrt(max(0.0, 0.56 ** 2 - max(O["unlike_at_share"]) ** 2))
    mine["focus_fifth_spare_percent_at_36nm"] = 100 * (36 - 29) / 36
    tol = dict(model_wafer_W_for_maker_175wph=0.01, model_wph_at_1000W=0.01, heat_rows_of_chapter2=0.01, heat_per_watt_required=0.02, mask_accel_m_s2_vs_maker_32g=0.01, fixed_term_room_nm_vs_fifth=None, focus_fifth_spare_percent_at_36nm=0.01)
    agree = {}
    for k, v in mine.items():
        r = REF[k]["referee"]; agree[k] = (abs(v - r) < 1e-9) if tol[k] is None else (abs(v - r) <= tol[k] * max(abs(r), 1e-9))
        print("%-38s drafter %10.4f referee %10.4f -> %s" % (k, v, r, "AGREE" if agree[k] else "DIFFER"))
    ok = all(agree.values()); print("ALL AGREE" if ok else "SOME DIFFER")
    return dict(validation_ok=ok, mine={k: round(v, 4) for k, v in mine.items()}, agree=agree, of=len(agree), compared=sum(agree.values()),
                wph_at_1000W_with_lowest_costs=round(with_costs, 1), maker_scan_s=round(3600.0 / 175, 2), step_total_s=round(192 * BR["step_s_chosen"], 2))
if __name__ == "__main__":
    R = build(); R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest()
    json.dump(R, open(os.path.join(HERE, 'review8.results.json'), 'w'), indent=1, sort_keys=True); print("wrote review8.results.json")
