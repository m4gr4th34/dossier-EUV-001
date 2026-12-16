#!/usr/bin/env python3
"""Chapter 4: THE DRAFTER'S RERUNS OF THE SECOND REFEREE PASS's figures (blueprint8/referee/second_figures.json), from the chapter's own
code: final8.loop with consistent booking at version 0.2's heat factor (0.12) and both reading times; version 0.2's worst need at 0.16 s
over 0.8; the calibration's sensitivity through final8.fit2; the model's largest throughput at the fitted overhead; the chain's source
on the patent's 7 per cent. Edits nothing else. Run: python3 review8b.py (about two minutes). Writes review8b.results.json."""
import os, sys, json, math, hashlib, io, contextlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
with contextlib.redirect_stdout(io.StringIO()):
    import final8 as F
R8 = F.R8
def build():
    REF = json.load(open(os.path.join(HERE, 'referee', 'second_figures.json'))); V2 = json.load(open(os.path.join(HERE, 'repair8.results.json')))["cases"]["tighter: 0.7 nm read as matched, one table 0.62 nm"]
    Pm, C = R8.fit(); T = 0.7 * 0.8 / 0.9 * 0.8
    r = F.loop(T, C, 0.12, tuple(F.L13.READ))
    vmax = math.sqrt(R8.LS * R8.A_SCAN / 2)
    s = lambda pts, LS=R8.LS: F.fit2(pts, LS)
    mine = dict(ceiling_consistent_q012_W=r["ceil"], readings_before_lot_consistent_q012=r["n"], readings_each_wafer_consistent_q012=r["m"],
                ceiling_at_0p16s_reading_W=min(V2["needed_W"]["a table slot idling a lot (worst listed)"]) / 0.8,
                model_max_wph=3600 / (C + R8.FIELDS * (R8.LS / vmax + 2 * vmax / R8.A_SCAN)),
                fit_220_210_W=s(((175.0, 500.0), (210.0, 300.0)))["wafer_W"], fit_220_230_W=s(((175.0, 500.0), (230.0, 300.0)))["wafer_W"],
                fit_scan_17p5_W=s(((175.0, 500.0), (220.0, 300.0)), R8.LS - 0.0035)["wafer_W"], fit_scan_25_W=s(((175.0, 500.0), (220.0, 300.0)), R8.LS + 0.004)["wafer_W"],
                exe5000_W=s(((185.0, 200.0), (150.0, 300.0)))["wafer_W"], exe5000_overhead_s=s(((185.0, 200.0), (150.0, 300.0)))["overhead_s"],
                chain_patent_source_W=V2["source_W"]["chain"] * (0.67 ** 8) / 0.07, focus_spare_37_pct=100 * (37 - 29) / 37)
    agree = {}
    for k, v in mine.items():
        ref = REF[k]["referee"]; tol = 0 if isinstance(ref, int) and k.startswith("readings") else (0.02 if k in ("fit_scan_17p5_W", "exe5000_overhead_s") else 0.01)
        agree[k] = (v == ref) if tol == 0 else abs(v - ref) <= tol * abs(ref)
        print("%-38s drafter %10.4f referee %10.4f -> %s" % (k, v, ref, "AGREE" if agree[k] else "DIFFER"))
    ok = all(agree.values()); print("ALL AGREE" if ok else "SOME DIFFER")
    return dict(validation_ok=ok, mine={k: round(v, 4) for k, v in mine.items()}, agree=agree, of=len(agree), compared=sum(agree.values()))
if __name__ == "__main__":
    R = build(); R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest()
    json.dump(R, open(os.path.join(HERE, 'review8b.results.json'), 'w'), indent=1, sort_keys=True); print("wrote review8b.results.json")
