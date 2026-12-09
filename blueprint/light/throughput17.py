#!/usr/bin/env python3
"""Chapter 2 rework (run 4): the throughput model tested on a machine it was not fitted to, the wafer-exchange
contradiction, and the light margin against a stated requirement.

Fifth referee pass, findings 6 and 7: the model 'reproduced' 170 wafers/hour only because it was fitted to that figure;
the 4 s wafer exchange the design assumes contradicts the 0.78 s that fit returns; and the source reserve was counted
both as margin and as cover for the illuminator.
Requirement used here: 130 wafers/hour at 20 mJ/cm2 for 96 fields - the AUTHOR's ruling of 2026-12-09 for a first-attempt
blueprint ('130 is acceptable ... let's get into the same ballpark first'); it was 135 before.
Sixth referee pass, findings 1 and 6: the scan length now includes the arc's depth (budget.scan_length: 36.96 mm, not 34);
the margin is reported in watts AND in wafers/hour; the out-of-sample test is also run with the design's own 4 s exchange
and with an arc depth assumed for the maker's machine, whose strip shape is not public.
Scope: published throughputs are the maker's (REPORTED) and are lower bounds; the model is light-limited scanning plus
a sideways step, a ramp and a settling time per field and one exchange per wafer; nothing here is a measurement."""
import sys, math, json, hashlib
HERE = __file__.rsplit('/', 1)[0] if '/' in __file__ else '.'
sys.path.insert(0, HERE); sys.path.insert(0, HERE + '/../throughput')
import budget as B, fit as F
REQUIRED, P_WAFER, RESERVE = 130.0, 1.30, 1.20
MAKER_ARC = 0.003      # m, ASSUMED depth of the maker's arc for the sensitivity case (this design's is 2.96 mm); the maker's strip shape is not public
def bang_bang(d, a, dt=1e-6):
    """Time to move a distance d from rest to rest at acceleration +-a, by stepping the motion (independent of the formula 2 sqrt(d/a))."""
    x = v = t = 0.0
    while x < d / 2: v += a * dt; x += v * dt; t += dt
    return 2 * t
def reversal(v0, a, dt=1e-6):
    v, t = v0, 0.0
    while v > -v0: v -= a * dt; t += dt
    return t
def power_for(target, dose=200.0, **kw):
    lo, hi = 0.3, 5.0
    for _ in range(60):
        mid = 0.5 * (lo + hi); lo, hi = (mid, hi) if B.wph(mid, dose, **kw)[0] < target else (lo, mid)
    return lo
if __name__ == "__main__":
    ok = True; print("VALIDATION of throughput17.py")
    t1 = abs(bang_bang(0.026, 20.0) / (2 * math.sqrt(0.026 / 20.0)) - 1) < 1e-3 and abs(reversal(0.25, 20.0) / (2 * 0.25 / 20.0) - 1) < 1e-3
    print("1. the two times in the per-field formula against a stepped motion: sideways step of 26 mm at 20 m/s2 %.4f s (formula %.4f); reversal from 0.25 m/s %.4f s (formula %.4f) -> %s"
          % (bang_bang(0.026, 20.0), 2 * math.sqrt(0.026 / 20.0), reversal(0.25, 20.0), 2 * 0.25 / 20.0, "PASS" if t1 else "FAIL")); ok &= t1
    v, swap, P, share = F.fit(20.0, 0.010, 0.016, step=True); back20 = 3600 / (96 * B.per_field(v, L=0.035) + swap); back30 = 3600 / (96 * B.per_field(v / 1.5, L=0.035) + swap)
    t2 = abs(back20 - 170) < 0.01 and abs(back30 - 135) < 0.01
    print("2. the fit returns both of the figures it was fitted to (%.1f and %.1f): this is a consistency check, NOT evidence for the model -> %s" % (back20, back30, "PASS" if t2 else "FAIL")); ok &= t2
    print("ALL PASS" if ok else "VALIDATION FAILED"); 
    if not ok: sys.exit(1)
    RES = {}
    print("\n1. OUT OF SAMPLE. The model fitted to ASML's 2019 machine (two throughputs, two unknowns: %.3f m/s at 20 mJ/cm2, %.2f s per wafer outside the fields, %.2f%% of 250 W at the wafer)" % (v, swap, share))
    print("   is asked for a machine it has not seen: the NXE:3800E, for which the maker reports at least 220 wafers/hour at 30 mJ/cm2 with a source above 500 W (ledger R1). Nothing is refitted.")
    for label, kw in (("same tables as the fitted machine (20 m/s2, 10 ms ramp, 16 ms settling)", dict(a=20.0)), ("tables twice as quick (40 m/s2)", dict(a=40.0)), ("tables four times as quick (80 m/s2)", dict(a=80.0))):
        Pw = share / 100 * 500.0; v38 = Pw / (300.0 * 0.026); w38 = 3600 / (96 * B.per_field(v38, L=0.035, **kw) + swap)
        print("   %s: %.2f W at the wafer, %.3f m/s, %.0f wafers/hour against a reported 220 (%+.0f%%)" % (label, Pw, v38, w38, 100 * (w38 / 220 - 1)))
        RES.setdefault("out_of_sample", []).append(dict(a=kw["a"], wph=round(w38, 1), error_percent=round(100 * (w38 / 220 - 1), 1)))
    w38 = RES["out_of_sample"][0]["wph"]
    print("   With the fitted machine's tables the model is %.0f%% low. Twice the light buys little because the time between fields does not shrink: the newer machine must also have quicker tables, which the model cannot know." % (100 * (1 - w38 / 220)))
    print("   Taken as the model's error on a machine it was not fitted to: about %.0f%%." % (100 * (1 - w38 / 220)))
    Pw = share / 100 * 500.0; v38 = Pw / (300.0 * 0.026); w38_4 = 3600 / (96 * B.per_field(v38, L=0.035) + 4.0)
    print("   With this design's own 4 s wafer exchange in place of the fitted %.2f s, the same question gives %.0f wafers/hour (%.0f%% low)." % (swap, w38_4, 100 * (1 - w38_4 / 220)))
    va, swapa, Pa, sharea = F.fit(20.0, 0.010, 0.016, L=0.035 + MAKER_ARC, step=True); v38a = sharea / 100 * 500.0 / (300.0 * 0.026); w38a = 3600 / (96 * B.per_field(v38a, L=0.035 + MAKER_ARC) + swapa)
    print("   THE MAKER'S ARC. The fit took the maker's scan as 35 mm (33 + a 2 mm strip, no arc depth). If its strip is an arc %.0f mm deep (ASSUMED; not public) the fit becomes %.3f m/s, %.2f s, %.2f%% of 250 W," % (1e3 * MAKER_ARC, va, swapa, sharea))
    print("   and the out-of-sample figure %.0f wafers/hour (%.0f%% low). So the share of light a real machine's throughputs imply moves from %.2f%% to %.2f%% with that assumption; the exchange time and the out-of-sample error barely move." % (w38a, 100 * (1 - w38a / 220), share, sharea))
    RES.update(out_of_sample_4s=round(w38_4, 1), out_of_sample_4s_low=round(100 * (1 - w38_4 / 220), 1), maker_arc_mm=1e3 * MAKER_ARC, fit_share_with_arc=round(sharea, 2), fit_speed_with_arc=round(va, 3), fit_swap_with_arc=round(swapa, 2), out_of_sample_with_arc=round(w38a, 1))
    print("\n2. THE WAFER EXCHANGE. The design assumes 4 s; the fit above needs %.2f s. Both cannot describe the same machine." % swap)
    d4 = B.wph(P_WAFER, 200.0)[0]; dfit = B.wph(P_WAFER, 200.0, swap=swap)[0]; ref4 = 3600 / (96 * B.per_field(v, L=0.035) + 4.0)
    print("   The fit has two unknowns and two data, so its %.2f s is whatever time is left over once the per-field times are ASSUMED; it is not a measured exchange." % swap)
    print("   Design value kept: 4 s (a specification, build test BT-20): %.0f wafers/hour at 1.30 W. With the fitted %.2f s instead: %.0f. The same 4 s put into the fitted machine gives it %.0f, not 170:" % (d4, swap, dfit, ref4))
    print("   so this design's per-wafer assumption is %.0f%% more cautious than the real machine's figures imply." % (100 * (1 - ref4 / 170)))
    RES.update(fit_speed=round(v, 3), fit_swap=round(swap, 2), fit_share=round(share, 2), design_wph=round(d4, 1), design_wph_fitted_swap=round(dfit, 1), reference_with_4s=round(ref4, 1))
    print("\n3. MARGIN against the requirement of %.0f wafers/hour at 20 mJ/cm2" % REQUIRED)
    need = power_for(REQUIRED); res = B.wph(P_WAFER * RESERVE, 200.0)[0]
    print("   scan length %.2f mm (field 33 + strip 1 + arc depth %.2f); %.0f ms per field at %.3f m/s." % (1e3 * B.scan_length(), 1e3 * B.arc_depth(), 1e3 * B.per_field(P_WAFER / (200.0 * 0.026)), P_WAFER / (200.0 * 0.026)))
    print("   power needed at the wafer: %.3f W. Budgeted: %.2f W -> %.1f wafers/hour: %.1f%% more power than needed, %.1f wafers/hour to spare." % (need, P_WAFER, d4, 100 * (P_WAFER / need - 1), d4 - REQUIRED))
    print("   The source's 20%% reserve can be spent ONCE. If the illuminator passes its 66%% and all of the reserve reaches the wafer: %.2f W, %.0f wafers/hour, %.0f%% more power than needed." % (P_WAFER * RESERVE, res, 100 * (P_WAFER * RESERVE / need - 1)))
    geo_min = 0.66 * need / (P_WAFER * RESERVE)
    print("   If the reserve is instead spent covering the illuminator, the requirement is still met down to a geometric efficiency of %.0f%% (the specification is 66%%)." % (100 * geo_min))
    print("   Against the 20%% rule, IN WATTS: %.1f%% without the reserve and %.1f%% with all of it. IN WAFERS/HOUR: %.1f%% and %.1f%% (throughput rises more slowly than power, because the time between fields does not shrink)."
          % (100 * (P_WAFER / need - 1), 100 * (P_WAFER * RESERVE / need - 1), 100 * (d4 / REQUIRED - 1), 100 * (res / REQUIRED - 1)))
    print("   Plainly: the budget has NO margin of its own. The 20% is the source's reserve (300 W specified, 250 W used), counted once; it is a harder specification on the source, not spare light found elsewhere,")
    print("   and it is spent if the illuminator passes less than 66%, if a membrane is added, or if any element falls short.")
    for a_ in (30.0, 40.0):
        wa = B.wph(P_WAFER, 200.0, a=a_)[0]; print("   A quicker table is the other lever: at %.0f m/s2 instead of 20 the same 1.30 W gives %.0f wafers/hour (%.1f%% over the requirement) - not adopted here: the table simulations (E19) are for 20 m/s2." % (a_, wa, 100 * (wa / REQUIRED - 1)))
        RES["wph_at_%d" % a_] = round(wa, 1)
    RES.update(margin_wph_percent=round(100 * (d4 / REQUIRED - 1), 1), margin_wph_with_reserve=round(100 * (res / REQUIRED - 1), 1), required=REQUIRED, scan_length_mm=round(1e3 * B.scan_length(), 2), per_field_ms=round(1e3 * B.per_field(P_WAFER / (200.0 * 0.026)), 0), wph_30mJ=round(B.wph(P_WAFER, 300.0)[0], 1))
    for dose in (300.0,): print("   at 30 mJ/cm2: %.0f wafers/hour budgeted (%.0f with the reserve)" % (B.wph(P_WAFER, dose)[0], B.wph(P_WAFER * RESERVE, dose)[0]))
    low = d4 * (1 - (1 - w38 / 220)); print("   If the model is as wrong for this design as it was out of sample, and in the unfavourable direction: %.0f wafers/hour." % low)
    RES.update(power_needed=round(need, 3), margin_percent=round(100 * (P_WAFER / need - 1), 1), margin_with_reserve=round(100 * (P_WAFER * RESERVE / need - 1), 1), wph_with_reserve=round(res, 1), geometry_floor=round(100 * geo_min, 1), wph_if_model_low=round(low, 1))
    RES["script_sha256"] = hashlib.sha256(open(__file__, 'rb').read()).hexdigest(); json.dump(RES, open(HERE + '/throughput17.results.json', 'w'), indent=1, sort_keys=True)
