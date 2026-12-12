#!/usr/bin/env python3
"""Chapter 2, chain 10 run 6 (ledger E66): two small corrected figures for the documents. No model is edited.

 1. THE PLATES' GAS LOAD, corrected. hand20.py (chain 10 run 5) took the cooling plates as 10 mm long, the default of the wafer
    model's function; the design's plates are 2.5 mm long (plates17.py, point17.py, light17.py all pass 2.5 mm). The same hand
    formulas are called here with the length set right. A drafting catch: hand20.py keeps its figure on file.
 2. THE 'ONCE A LOT' CASE, corrected (eleventh referee pass, finding 19). sourced17.once_a_lot multiplies every row of the cause
    'frame temperature' by five, to undo the fifth those rows carry inside one wafer; the frame's scale across the wafer was added
    later under the same cause and never carried that fifth. Here the rows are rebuilt by eleventh17.rows_both and the case is
    drawn both ways. sourced17.py keeps its function as it is; nothing in the present design uses the once-a-lot case.
CHECKS: 1 with the length hand20.py used, its gas figures on file are reproduced; 2 the case as on file gives rows17.py's figure.
Run: python3 docs20.py (about a minute and a half). Writes docs20.results.json."""
import sys, os, json, hashlib, io, contextlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import hand20 as HD, eleventh17 as E, sourced17 as SO
def _r(p): return json.load(open(HERE + "/../" + p))
PLATE_L = 0.0025; SCALE_ROW = "the frame's scale across the wafer between alignments"
def gas(length):
    keep = HD.PLATE_L; HD.PLATE_L = length
    try:
        with contextlib.redirect_stdout(io.StringIO()): g = HD.build()["gas"]
    finally: HD.PLATE_L = keep
    return g
def build():
    R = {}; ok = True; H = _r("budget/hand20.results.json"); g0 = gas(HD.PLATE_L); t = g0 == H["gas"]; ok &= t
    print("check 1: with plates %.0f mm long the gas figures of hand20.py on file are reproduced -> %s" % (1e3 * HD.PLATE_L, "PASS" if t else "FAIL"))
    R["gas"] = gas(PLATE_L); R["gas_on_file"] = dict(plate_mm=H["gas"]["plate_mm"], total_Pa_m3_s=H["gas"]["total_Pa_m3_s"], sccm=H["gas"]["sccm"], pumping_l_s_at_5Pa=H["gas"]["pumping_l_s_at_5Pa"], force_on_wafer_N=H["gas"]["force_on_wafer_N"])
    like = E.rows_both()[0]; a = [round(SO.total(SO.once_a_lot(like), i), 3) for i in (0, 1)]; f = _r("budget/rows17.results.json")["final"]["once_a_lot"]; t = a[0] == f; ok &= t
    print("check 2: 'once a lot' as on file gives %.3f nm along the scan (rows17.py: %.3f) -> %s" % (a[0], f, "PASS" if t else "FAIL"))
    assert sum(1 for r in like if r["row"] == SCALE_ROW and r["cause"] == SO.FRAME) == 1
    fixed = [dict(r, one=[5.0 * v for v in r["one"]]) if (r["cause"] == SO.FRAME and r["row"] != SCALE_ROW) else r for r in like if r["cause"] not in SO.PLATES]
    b = [round(SO.total(fixed, i), 3) for i in (0, 1)]
    R["once_a_lot"] = dict(as_on_file=a, corrected=b, difference=[round(x - y, 3) for x, y in zip(a, b)], row=SCALE_ROW, referee=[1.296, 1.285])
    print("the plates' gas, 2.5 mm plates: %s" % json.dumps(R["gas"])); print("once a lot: %s" % json.dumps(R["once_a_lot"]))
    R["validation_ok"] = bool(ok); return R
if __name__ == "__main__":
    R = build(); R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest(); json.dump(R, open(HERE + '/docs20.results.json', 'w'), indent=1, sort_keys=True)
    print("\nvalidation: %s" % ("ALL PASS" if R["validation_ok"] else "FAIL")); sys.exit(0 if R["validation_ok"] else 1)
