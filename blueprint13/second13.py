#!/usr/bin/env python3
"""Chapter 3: THE DRAFTER'S RERUNS OF THE SECOND REFEREE PASS's figures (the pass on version 0.2, 2026-12-14).
The referee's report, findings, figures and scripts are kept whole in blueprint13/referee/ (second_report.md, second_findings.json,
second_figures.json, second_*.py). Here the drafter recomputes, with his own code, every figure behind a major finding that can be
rerun, and a few moderate ones, and compares each with the referee's figure. Edits no model and no other results file.
Run: python3 second13.py (a few minutes). Writes second13.results.json.

  1 and 17  the image bar calibrated with the SAME blur and flare for the anchor (32 nm pitch lines, 212 nm) and the requirement;
            the bar found on a 0.025 grid as the highest bar at which the anchor's range (5th percentile) is at least 212 nm;
            then 14 nm and 13 nm lines at that bar; and the anchor's resist given 4 nm while the requirement keeps 3 nm.
  2         the bar at which 13 nm lines hold 150 nm (the 2016 report) at 3.35 nm blur and 5% flare.
  3         the image spare at the version's own figures: (90 - 80) / 90.
  4         the reading sized on the binding row (the scale row) and its light: readings before a lot and the source.
  6         one heat state: 580 / 415 against the 1.564 used.
  8         ledger Y18 against anchor13's results.
  11        contacts at 36 and 40 nm pitch, +-50 nm, 5% flare, at 3.0 / 3.35 / 4.0 nm blur (the referee's method)."""
import sys, os, io, math, json, hashlib, contextlib, csv
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); BP = os.path.normpath(HERE + '/../blueprint')
for p in ("/budget", "/imaging", "/optics", "/light", "/stage", "/heat"): sys.path.insert(0, BP + p)
sys.path.insert(0, HERE)
REF = json.load(open(os.path.join(HERE, 'referee', 'second_figures.json')))
BARS = [round(x, 3) for x in np.arange(1.30, 2.101, 0.025)]
def windows(A, hp, blur, flare, rms=0.21, trials=100, seed=9):
    """anchor13.window's construction, kept to the bar grid above (anchor13 keys its bars to one decimal)."""
    G, M, SY = A.G, A.M, A.SY
    with G.machine(hp, A.NA, A.ANG, 1.0):
        sx, sy, fill, D, whole = G.leaf(hp, A.NA); S = M.basis(SY.setup(hp, A.NA, A.ANG, (sx, sy), h=60.0))
        rng = np.random.default_rng(seed); wins = {b: [] for b in BARS}
        for t in range(trials):
            r = np.zeros(M.NZ); v = rng.normal(size=33); r[M.RAND] = v / np.sqrt((v ** 2).sum()) * rms
            worst = np.min([M.nils(S, c + r, M.DZ, flare=flare, blur=blur, jitter=0.2)[:, 0] for c in A.FLAT], 0)
            for b in BARS:
                g = M.DZ[worst >= b]; wins[b].append(float(g.max() - g.min()) if len(g) else 0.0)
    return {b: float(np.percentile(w, 5)) for b, w in wins.items()}
def bar_for(W, need):
    """the bar at which the range falls to `need`, interpolated linearly between grid points (the referee's reading)."""
    for b0, b1 in zip(BARS, BARS[1:]):
        if W[b0] >= need > W[b1]: return b0 + (b1 - b0) * (W[b0] - need) / (W[b0] - W[b1])
    return None
def at(W, b):
    """the range at bar b, interpolated linearly between grid points."""
    for b0, b1 in zip(BARS, BARS[1:]):
        if b0 <= b <= b1: return W[b0] + (W[b1] - W[b0]) * (b - b0) / (b1 - b0)
    return 0.0
def build():
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        import anchor13 as A, light13 as L, gate13 as G
    R = {}; C = {}; ok = True
    def agree(name, mine, key, tol=0.02, absol=0.0):
        r = REF[key][0]; a = mine if isinstance(mine, list) else [mine]; b = r if isinstance(r, list) else [r]
        t = all(abs(x - y) <= max(tol * abs(y), absol) for x, y in zip(a, b)); C[name] = dict(mine=[round(x, 4) for x in a], referee=[round(y, 4) for y in b], agrees=bool(t))
        print("   %-72s mine %s, the referee's %s -> %s" % (name, [round(x, 3) for x in a], [round(y, 3) for y in b], "agrees" if t else "DOES NOT AGREE"))
    # ---- check first: the grid routine reproduces anchor13's 200 nm at bar 1.8 (3.35 nm, 5%)
    W = windows(A, 16.0, 3.35, 0.05); t0 = abs(W[1.8] - 200) <= 10; ok &= t0
    print("check: anchor at bar 1.8, 3.35 nm, 5%%: %.0f nm (anchor13: 200) -> %s" % (W[1.8], "PASS" if t0 else "FAIL"))
    print("finding 1: one blur and one flare for the anchor and the requirement")
    cal = {}
    for blur in (3.0, 3.35, 4.0, 5.0):
        for flare in (0.02, 0.05):
            Wa = W if (blur, flare) == (3.35, 0.05) else windows(A, 16.0, blur, flare); b = bar_for(Wa, 212.0)
            W14 = windows(A, 14.0, blur, flare); W13 = windows(A, 13.0, blur, flare)
            cal["%g/%g" % (blur, flare)] = dict(bar=round(b, 3), lines14_nm=round(at(W14, b)), lines13_nm=round(at(W13, b)), lines14_at_bar_plus_0025_nm=round(at(W14, b + 0.025)))
            print("   blur %.2f nm, flare %d%%: bar %s; 14 nm lines %s nm, 13 nm lines %s nm (need 80)" % (blur, 100 * flare, b, cal["%g/%g" % (blur, flare)]["lines14_nm"], cal["%g/%g" % (blur, flare)]["lines13_nm"]))
    for k, key in (("3/0.02", "selfconsistent_bar_blur3.0_flare2pct"), ("3/0.05", "selfconsistent_bar_blur3.0_flare5pct"), ("3.35/0.02", "selfconsistent_bar_blur3.35_flare2pct"), ("3.35/0.05", "selfconsistent_bar_blur3.35_flare5pct"),
                   ("4/0.02", "selfconsistent_bar_blur4.0_flare2pct"), ("4/0.05", "selfconsistent_bar_blur4.0_flare5pct"), ("5/0.05", "selfconsistent_bar_blur5.0_flare5pct")):
        agree("self-consistent bar, blur/flare %s" % k, cal[k]["bar"], key, tol=0.0, absol=0.0251)
    for k, key in (("3/0.02", "lines14_range_at_selfconsistent_bar_blur3.0_flare2pct_nm"), ("3/0.05", "lines14_range_at_selfconsistent_bar_blur3.0_flare5pct_nm"),
                   ("3.35/0.02", "lines14_range_at_selfconsistent_bar_blur3.35_flare2pct_nm"), ("3.35/0.05", "lines14_range_at_selfconsistent_bar_blur3.35_flare5pct_nm")):
        agree("14 nm lines at that bar, %s (nm)" % k, cal[k]["lines14_nm"], key, tol=0.0, absol=25.0)
    R["finding1"] = dict(calibrated=cal, every_consistent_case_fails_14nm=all((v["lines14_nm"] or 0) < 80 for v in cal.values()))
    print("   the anchor's resist given 4 nm (5%), the requirement at 3 nm (5%)")
    b4 = bar_for(windows(A, 16.0, 4.0, 0.05), 212.0); W14_3 = windows(A, 14.0, 3.0, 0.05); W13_3 = windows(A, 13.0, 3.0, 0.05)
    R["finding1"]["anchor_4nm_requirement_3nm"] = dict(bar=round(b4, 3), lines14_nm=round(at(W14_3, b4)), lines13_nm=round(at(W13_3, b4)))
    b5 = bar_for(windows(A, 16.0, 5.0, 0.05), 212.0); R["finding1"]["anchor_5nm_requirement_3nm"] = dict(bar=round(b5, 3), lines13_nm=round(at(W13_3, b5)))
    agree("13 nm lines, anchor blur 4 nm, requirement 3 nm (nm)", round(at(W13_3, b4)), "lines13_range_req3nm_if_anchor_blur4.0_nm", tol=0.0, absol=25.0)
    agree("14 nm lines, the same (nm)", round(at(W14_3, b4)), "lines14_range_req3nm_if_anchor_blur4.0_nm", tol=0.0, absol=25.0)
    agree("13 nm lines, anchor blur 5 nm, requirement 3 nm (nm)", round(at(W13_3, b5)), "lines13_range_req3nm_if_anchor_blur5.0_nm", tol=0.0, absol=25.0)
    print("finding 2: the bar at which 13 nm lines hold 150 nm (3.35 nm, 5%)")
    W13 = windows(A, 13.0, 3.35, 0.05); b150 = bar_for(W13, 150.0); R["finding2"] = dict(bar_for_150nm=round(b150, 3), anchor_bar=cal["3.35/0.05"]["bar"])
    agree("bar for 13 nm lines at 150 nm", b150, "bar_needed_for_smeets_13nm_150nm_blur3.35_flare5pct", tol=0.0, absol=0.0251)
    print("finding 3: the image spare on the version's own figures")
    sp = 100.0 * (90 - 80) / 90; R["finding3"] = dict(image_spare_pct=round(sp, 1)); agree("image spare (%)", sp, "image_spare_lines14_3nm_5pct_percent")
    print("finding 4: the reading sized on the scale row")
    F = json.load(open(os.path.join(HERE, 'fix13.results.json'))); LT = json.load(open(os.path.join(HERE, 'light13.results.json')))
    sc1 = F["overlay"]["reading"]["scale_row_one_reading"]; per = sc1 / math.sqrt(10); n45 = math.ceil((1.36 / per) ** 2)
    agree("binding gap against the published 1.36 nm", 1.36 / sc1, "binding_gap_vs_published_1.36"); agree("readings before a lot, scale row", n45, "readings_before_lot_scale_row", tol=0.0)
    S = L.share(); worst = [L.watts(r + L.PLATE + L.CAL + n45 * r / 25.0 + 3600.0 / L.RATING / 25.0) for r in L.READ]
    src = max(worst) / 0.8 / (S * L.EOL); SRC = 10 * math.ceil(src / 10); ce = 580 * S * L.EOL; lo = ce * 0.0049 / S
    agree("worst need with %d readings (W)" % n45, worst, "light_need_worst_45reads_W"); agree("source, exact (W)", src, "source_exact_W_45reads")
    agree("worst spare at 580 W (%)", [100 * (ce - max(worst)) / ce, 100 * (ce - min(worst)) / ce], "spare_worst_580W_45reads_percent", tol=0.03); agree("at the low share (%)", 100 * (lo - max(worst)) / lo, "spare_low_share_580W_45reads_percent", tol=0.03)
    nsens = math.ceil((sc1 / per) ** 2)
    R["finding4"] = dict(scale_row_one_reading_nm=sc1, gap=round(1.36 / sc1, 2), readings_before_lot=n45, need_worst_W=[round(x, 3) for x in worst], source_exact_W=round(src, 1), source_W=SRC,
                         spare_at_580_pct=round(100 * (ce - max(worst)) / ce, 1), spare_low_share_pct=round(100 * (lo - max(worst)) / lo, 1), readings_if_sensor_meets_it=nsens)
    print("finding 6: one heat state")
    h = F["heat"]; r = 580.0 / 415.0; agree("end-of-life ratio 580 / 415", r, "heat_ratio_eol_580_over_415")
    agree("heaters at end of life, consistent (W)", h["carried_W"] / h["ratio"] * r, "heaters_W_consistent_eol", tol=0.01)
    R["finding6"] = dict(ratio_used=h["ratio"], ratio_consistent=round(r, 3), heaters_eol_W=round(h["carried_W"] / h["ratio"] * r, 1), zone_eol_mW=round(h["zone_mW"] * h["ratio"] / r, 2))
    print("finding 8: ledger Y18 against anchor13's results")
    AR = json.load(open(os.path.join(HERE, 'anchor13.results.json')))["anchors"]
    a32 = [k for k in AR if k.startswith("32 nm")][0]; a13 = [k for k in AR if k.startswith("13 nm")][0]
    fig = lambda k, f: "%d / %d / %d" % tuple(AR[k][f]["range_p5"][x] for x in ("2.0", "1.5", "1.0"))
    row = [r_ for r_ in csv.reader(open(os.path.normpath(HERE + '/../claim_ledger.csv'), encoding='utf-8')) if r_ and r_[0] == "Y18"][0][1]
    i32 = row.find("32 nm pitch lines"); i13 = row.find("13 nm lines, the same")
    swapped = fig(a13, "0.020") in row[i32:i13] and fig(a32, "0.020") in row[i13:]
    R["finding8"] = dict(results_32nm_2pct=fig(a32, "0.020"), results_13nm_2pct=fig(a13, "0.020"), ledger_swapped_as_found=bool(swapped))
    print("   32 nm pitch (2%%): %s; 13 nm lines (2%%): %s; the ledger as found prints them swapped: %s" % (fig(a32, "0.020"), fig(a13, "0.020"), swapped))
    print("finding 11: contacts at +-50 nm, 5% flare, by blur")
    CT = G.CT; ct = {}
    for pitch in (36.0, 40.0):
        old = (CT.NA, CT.PITCH, CT.CD, CT.D); CT.NA, CT.PITCH, CT.CD, CT.D = 0.33, pitch, pitch / 2, G.LAM / (pitch * 0.33)
        x, y = CT.quad(math.sqrt(0.2 / 4), CT.D / 2)
        for bl in (3.0, 3.35, 4.0): ct["%g/%g" % (pitch, bl)] = round(float(min(CT.nils(CT.harmonics(x, y, dz=50.0), blur=bl, flare=0.05))), 3)
        CT.NA, CT.PITCH, CT.CD, CT.D = old
    for k, key in (("36/3", "contacts36_nils_50nm_blur3.0"), ("36/3.35", "contacts36_nils_50nm_blur3.35"), ("36/4", "contacts36_nils_50nm_blur4.0"), ("40/3.35", "contacts40_nils_50nm_blur3.35")):
        agree("contacts %s (steepness, the lower direction)" % k, ct[k], key, tol=0.03)
    R["finding11"] = ct
    R["compared"] = C; R["agree"] = sum(v["agrees"] for v in C.values()); R["of"] = len(C); R["validation_ok"] = bool(ok)
    return R
if __name__ == "__main__":
    R = build(); print("\nAGREE: %d of %d" % (R["agree"], R["of"]))
    R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest()
    json.dump(R, open(os.path.join(HERE, 'second13.results.json'), 'w'), indent=1, sort_keys=True); print("wrote second13.results.json")
