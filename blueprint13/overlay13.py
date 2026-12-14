#!/usr/bin/env python3
"""Chapter 3, chain 11 run 4: THE OVERLAY ALLOCATION, TOP-DOWN, against the requirement of ledger Y3 - 1.1 nm for layers printed
alike on one wafer table, a fifth to spare (so 0.88 nm), and the pair of unlike layers scored two ways (the machine's part against
1.1 nm; the whole pair against the 1.7 nm 'on product'), counted under neither until the author rules.

THE STAND-IN. No 13 nm machine has been designed, so there are no 13 nm rows. Chapter 2's 34 rows for its 17 nm machine, at the
position it reached (the image re-zeroed from a running average of ten wafers' readings at the one published figure, 0.43 nm;
blueprint/budget/pair20.py's rows_of_the_position(), not edited), are the STRUCTURE: the same causes, the same kinds (noise, a
slow state inside a bound, one-sided, a pattern that repeats), the same convention (what 99.73% of a million drawn differences
between two layers stay inside; blueprint/budget/eleventh17.py's draw and total). Every figure in a row is Chapter 2's; NONE has
been computed for 13 nm lines, a 0.33 aperture or a 6 degree mask.
A. EVERY ROW ALLOTTED THE SAME SHARE: the factor that brings layers alike to 0.88 nm, binding over both directions; each row's
   allotment beside Chapter 2's figure, typed as Chapter 2 typed it (computed, simulated, model, sourced, or PICKED).
B. ONLY THE PICKED ROWS SQUEEZED: Chapter 2's computed, simulated, sourced and model rows held, the eighteen picked rows scaled
   until 0.88 nm; if the held rows alone exceed it, said.
C. FROM WHEN: the allotment holds from the first wafer of a lot ONLY if the per-wafer reading's row is met from the first wafer;
   with one reading at the published 1.36 nm (0.43 nm after ten wafers' averaging) the number of readings needed before the first
   wafer, and the time it costs against the ten counted in Y10.
D. THE PAIR: unlike layers at the same share; the largest fixed difference between the two pole settings, per machine, that each
   scoring leaves room for (quadrature, masks' placement 0.354 nm at the wafer and the device measurement 0.3-0.4 nm as an offset
   for the whole pair), beside Chapter 2's per-machine figure (90th percentile, profile written into a mask at 17 places).
E. THE ROWS WHOSE GAP IS A WALL: where the allotment is below the one figure anything published gives, named with that figure.
CHECKS: 1 the rows reproduce Chapter 2's 1.295 / 1.343 (alike) and 1.393 / 1.411 nm (unlike); 2 the total scales exactly with a
common factor; 3 the squeeze reproduces its target within 0.5% at a million draws; 4 the reading arithmetic inverts.
Run: python3 overlay13.py (about two minutes). Writes overlay13.results.json."""
import sys, os, io, math, json, hashlib, contextlib
HERE = os.path.dirname(os.path.abspath(__file__)); BP = os.path.normpath(HERE + '/../blueprint')
for p in ("/budget", "/imaging", "/optics"): sys.path.insert(0, BP + p)
ONE13, PRODUCT, RULE = 1.1, 1.7, 0.20
T_ONE, T_PROD = ONE13 * (1 - RULE), PRODUCT * (1 - RULE)
PUBLISHED_ONE = 1.36; MASKS = 0.354; SEM = (0.3, 0.4); READ_S = (0.16, 0.84); LOT = 25; COUNTED = 10
WALLS = {"the per-wafer reading": "one reading 1.36 nm, 0.43 nm after ten wafers' averaging (the one published figure; Chapter 2 ledger U26)",
         "mask clamping": "the only measured figures, on 2009-2011 tools, are 0.62 nm and above (Chapter 2 ledger U16)",
         "the mirrors' position sensors": "sensors steady to a few picometres over a lot: no published instrument (Chapter 2 ledger G14)",
         "what the mirrors' servo leaves": "as for the sensors: nothing published",
         "the alignment sensor reading the plate": "1.0 nm a mark is the only figure on file (Chapter 2 ledger U15)",
         "the mask alignment sensor": "the same kind of reading as the per-wafer reading: 1.36 nm published",
         "the two tables": "the row is assumed sensor and force noise through a simulated loop; no table's figure is published (Chapter 2 ledger U19)"}
def build():
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        import pair20 as P, eleventh17 as E
        like, un, SD = P.rows_of_the_position()
    F = json.load(open(BP + '/imaging/fixed20.results.json'))["new"]
    both = lambda L, n=1000000: [E.total(L, i, n=n) for i in (0, 1)]
    def scale(L, f, only=None): return [dict(q, one=[x * f for x in q["one"]]) if (only is None or q["status"] in only) else q for q in L]
    ok = True; R = dict(requirement=dict(one_nm=ONE13, product_nm=PRODUCT, fifth=RULE, alike_target=round(T_ONE, 3), product_target=round(T_PROD, 3)))
    a0, u0 = both(like), both(un); t1 = [round(x, 3) for x in a0] == [1.295, 1.343] and [round(x, 3) for x in u0] == [1.393, 1.411]
    print("1. Chapter 2's 34 rows: alike %.3f / %.3f, unlike %.3f / %.3f nm (on file 1.295 / 1.343, 1.393 / 1.411) -> %s" % (*a0, *u0, "PASS" if t1 else "FAIL")); ok &= t1
    f = min(T_ONE / x for x in a0); a1 = both(scale(like, f)); t2 = all(abs(y - f * x) < 1e-9 * x for x, y in zip(a0, a1))
    print("2. a common factor %.4f gives %.4f / %.4f nm = %.4f x Chapter 2's exactly -> %s" % (f, *a1, f, "PASS" if t2 else "FAIL")); ok &= t2
    held = [q for q in like if q["status"] != "ALLOWANCE"]; picked = [q for q in like if q["status"] == "ALLOWANCE"]
    h0 = both(held); R["held_only"] = [round(x, 3) for x in h0]
    def squeeze(i):
        if E.total(held, i) >= T_ONE: return None
        lo, hi = 0.0, 1.0
        for _ in range(20):
            m = 0.5 * (lo + hi); (lo, hi) = (m, hi) if E.total(scale(like, m, ("ALLOWANCE",)), i) < T_ONE else (lo, m)
        return lo
    g = [squeeze(i) for i in (0, 1)]; gb = min(x for x in g if x is not None) if any(x is not None for x in g) else None
    if gb is not None:
        chk = both(scale(like, gb, ("ALLOWANCE",))); t3 = max(chk) <= T_ONE * 1.005 and max(chk) >= T_ONE * 0.995; R["squeeze_check"] = [round(x, 3) for x in chk]
    else: t3 = True
    print("3. only the %d picked rows squeezed (the %d others held: %.3f / %.3f nm): factor %s -> %s" % (len(picked), len(held), *h0, ("%.3f along, %.3f across" % tuple(g)) if None not in g else str(g), "PASS" if t3 else "FAIL")); ok &= t3
    rd = [q for q in like if q["row"].startswith("the per-wafer reading")][0]; allot_rd = f * rd["one"][0]; n_need = math.ceil((PUBLISHED_ONE / allot_rd) ** 2)
    t4 = PUBLISHED_ONE / math.sqrt(n_need) <= allot_rd < PUBLISHED_ONE / math.sqrt(n_need - 1)
    print("4. the reading allotted %.3f nm needs %d readings averaged at 1.36 nm each (%.3f nm) -> %s" % (allot_rd, n_need, PUBLISHED_ONE / math.sqrt(n_need), "PASS" if t4 else "FAIL")); ok &= t4
    print("ALL PASS" if ok else "CHECKS FAILED - do not use")
    if not ok: sys.exit(1)
    R.update(validation_ok=True, chapter2=dict(alike=[round(x, 3) for x in a0], unlike=[round(x, 3) for x in u0], requirement_nm=1.4), common_factor=round(f, 4),
             factor_by_direction=[round(T_ONE / x, 4) for x in a0], alike_allotted=[round(x, 3) for x in a1], picked_rows=len(picked), held_rows=len(held),
             picked_factor=[None if x is None else round(x, 3) for x in g], picked_factor_binding=None if gb is None else round(gb, 3))
    rows = []
    for q in like:
        w = next((v for k, v in WALLS.items() if q["row"].startswith(k)), None)
        rows.append(dict(row=q["row"], status=q["status"], kind=q["kind"], chapter2=[round(x, 3) for x in q["one"]], allotted=[round(f * x, 3) for x in q["one"]],
                         allotted_if_picked_squeezed=[round((gb if (gb is not None and q["status"] == "ALLOWANCE") else 1.0) * x, 3) for x in q["one"]], wall=w))
    R["rows"] = rows; R["walls"] = sum(1 for r in rows if r["wall"])
    R["start_of_lot"] = dict(allotted_reading=round(allot_rd, 3), readings_needed=n_need, counted_in_Y10=COUNTED, extra_s_per_wafer=[round((n_need - COUNTED) * s / LOT, 3) for s in READ_S],
                             first_wafer_one_reading_row=PUBLISHED_ONE, note="the allotment holds from the first wafer only if this many readings are taken before it; one reading alone is %.2f nm, more than the whole 1.1 nm" % PUBLISHED_ONE)
    u1 = both(scale(un, f)); R["unlike_allotted"] = [round(x, 3) for x in u1]
    fx_part = [math.sqrt(max(0.0, T_ONE ** 2 - x ** 2)) for x in u1]
    fx_whole = [[math.sqrt(max(0.0, (T_PROD - s) ** 2 - x ** 2 - MASKS ** 2)) for s in SEM] for x in u1]
    ch2_p90 = dict(along=max(F[k]["along"]["at17"]["machine3_p90"] for k in ("f2", "f3")), across=max(F[k]["across"]["at17"]["machine3_p90"] for k in ("f2", "f3")))
    ch2_cal = dict(along=max(F[k]["along"]["calibrated"]["machine3_p90"] for k in ("f2", "f3")), across=max(F[k]["across"]["calibrated"]["machine3_p90"] for k in ("f2", "f3")))
    R["pair"] = dict(fixed_room_machine_part=[round(x, 3) for x in fx_part], fixed_room_whole=[[round(y, 3) for y in x] for x in fx_whole], masks_nm=MASKS, sem_offset_nm=list(SEM),
                     chapter2_fixed_p90_at17=dict(along=ch2_p90["along"], across=ch2_p90["across"]), chapter2_fixed_p90_calibrated=dict(along=ch2_cal["along"], across=ch2_cal["across"]),
                     note="the fixed difference between the two pole settings that is left after offset and rotation, per machine (90th percentile of machines): Chapter 2's for 17 nm lines on its own mirrors")
    fxp = [ch2_p90["along"], ch2_p90["across"]]; fp = min(math.sqrt(T_ONE ** 2 - x ** 2) / u for x, u in zip(fxp, u0))
    R["pair"]["share_for_machine_part"] = round(fp, 4); R["pair"]["alike_at_that_share"] = [round(fp * x, 3) for x in a0]; R["pair"]["unlike_at_that_share"] = [round(fp * x, 3) for x in u0]
    R["pair"]["whole_at_that_share"] = [[round(math.sqrt((fp * u) ** 2 + x ** 2 + MASKS ** 2) + s_, 3) for s_ in SEM] for x, u in zip(fxp, u0)]
    R["start_of_lot"]["single_needed_with_ten"] = round(allot_rd * math.sqrt(COUNTED), 3); R["start_of_lot"]["gap_with_ten"] = round(PUBLISHED_ONE / (allot_rd * math.sqrt(COUNTED)), 2)
    return R
if __name__ == "__main__":
    R = build(); p = R["pair"]
    print("\nLAYERS ALIKE, 1.1 nm with a fifth -> 0.88 nm. Chapter 2's rows give %.3f / %.3f nm against its own 1.4 nm; a common factor of %.3f brings them to %.3f / %.3f nm." % (*R["chapter2"]["alike"], R["common_factor"], *R["alike_allotted"]))
    print("ONLY THE %d PICKED ROWS SQUEEZED: the %d others alone give %.3f / %.3f nm; picked rows to %s of Chapter 2's." % (R["picked_rows"], R["held_rows"], *R["held_only"], R["picked_factor"]))
    for r in R["rows"]: print("   %-62s %-10s %-9s Ch2 %-16s allotted %-16s %s" % (r["row"][:62], r["status"], r["kind"], r["chapter2"], r["allotted"], ("WALL: " + r["wall"][:60]) if r["wall"] else ""))
    s = R["start_of_lot"]
    print("FROM THE FIRST WAFER: the reading allotted %.3f nm needs %d readings before the first wafer (Y10 counted %d): %.3f-%.3f s more a wafer over a lot" % (s["allotted_reading"], s["readings_needed"], s["counted_in_Y10"], *s["extra_s_per_wafer"]))
    print("THE PAIR: unlike layers at the same share %.3f / %.3f nm; room for the fixed difference: machine's part %.3f / %.3f nm; whole pair %s / %s nm (offset 0.3 / 0.4); Chapter 2's per machine (p90): at 17 places %.3f / %.3f, calibrated only %.3f / %.3f" % (
          *R["unlike_allotted"], *p["fixed_room_machine_part"], p["fixed_room_whole"][0], p["fixed_room_whole"][1], p["chapter2_fixed_p90_at17"]["along"], p["chapter2_fixed_p90_at17"]["across"], p["chapter2_fixed_p90_calibrated"]["along"], p["chapter2_fixed_p90_calibrated"]["across"]))
    print("FOR THE PAIR'S MACHINE PART TO KEEP A FIFTH with Chapter 2's per-machine fixed difference at 17 places: every row at %.3f of Chapter 2's (alike %.3f / %.3f, unlike %.3f / %.3f nm; whole pair %s / %s nm)" % (p["share_for_machine_part"], *p["alike_at_that_share"], *p["unlike_at_that_share"], p["whole_at_that_share"][0], p["whole_at_that_share"][1]))
    print("WITH TEN READINGS AVERAGED the reading row needs one reading good to %.3f nm: %.2f times finer than the one published figure" % (s["single_needed_with_ten"], s["gap_with_ten"]))
    R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest()
    json.dump(R, open(HERE + '/overlay13.results.json', 'w'), indent=1, sort_keys=True); print("wrote overlay13.results.json")
