#!/usr/bin/env python3
"""Chapter 2 rework (run 4): the throughput model tested on a machine it was not fitted to, the wafer-exchange
contradiction, and the light margin against a stated requirement.

Fifth referee pass, findings 6 and 7: the model 'reproduced' 170 wafers/hour only because it was fitted to that figure;
the 4 s wafer exchange the design assumes contradicts the 0.78 s that fit returns; and the source reserve was counted
both as margin and as cover for the illuminator.
Requirement used here: 135 wafers/hour at 20 mJ/cm2 for 96 fields - this dossier's own acceptance criterion A4.
Whether that counts as 'comparable' to current machines is the author's call, not the drafter's.
Scope: published throughputs are the maker's (REPORTED) and are lower bounds; the model is light-limited scanning plus
a sideways step, a ramp and a settling time per field and one exchange per wafer; nothing here is a measurement."""
import sys, math, json, hashlib
HERE = __file__.rsplit('/', 1)[0] if '/' in __file__ else '.'
sys.path.insert(0, HERE); sys.path.insert(0, HERE + '/../throughput')
import budget as B, fit as F
REQUIRED, P_WAFER, RESERVE = 135.0, 1.30, 1.20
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
    print("\n2. THE WAFER EXCHANGE. The design assumes 4 s; the fit above needs %.2f s. Both cannot describe the same machine." % swap)
    d4 = B.wph(P_WAFER, 200.0)[0]; dfit = B.wph(P_WAFER, 200.0, swap=swap)[0]; ref4 = 3600 / (96 * B.per_field(v, L=0.035) + 4.0)
    print("   The fit has two unknowns and two data, so its %.2f s is whatever time is left over once the per-field times are ASSUMED; it is not a measured exchange." % swap)
    print("   Design value kept: 4 s (a specification, build test BT-20): %.0f wafers/hour at 1.30 W. With the fitted %.2f s instead: %.0f. The same 4 s put into the fitted machine gives it %.0f, not 170:" % (d4, swap, dfit, ref4))
    print("   so this design's per-wafer assumption is %.0f%% more cautious than the real machine's figures imply." % (100 * (1 - ref4 / 170)))
    RES.update(fit_speed=round(v, 3), fit_swap=round(swap, 2), fit_share=round(share, 2), design_wph=round(d4, 1), design_wph_fitted_swap=round(dfit, 1), reference_with_4s=round(ref4, 1))
    print("\n3. MARGIN against the requirement of %.0f wafers/hour at 20 mJ/cm2" % REQUIRED)
    need = power_for(REQUIRED); res = B.wph(P_WAFER * RESERVE, 200.0)[0]
    print("   power needed at the wafer: %.3f W. Budgeted: %.2f W -> %.0f wafers/hour: %.1f%% more power than needed, %.0f wafer/hour to spare." % (need, P_WAFER, d4, 100 * (P_WAFER / need - 1), d4 - REQUIRED))
    print("   The source's 20%% reserve can be spent ONCE. If the illuminator passes its 66%% and all of the reserve reaches the wafer: %.2f W, %.0f wafers/hour, %.0f%% more power than needed." % (P_WAFER * RESERVE, res, 100 * (P_WAFER * RESERVE / need - 1)))
    geo_min = 0.66 * need / (P_WAFER * RESERVE)
    print("   If the reserve is instead spent covering the illuminator, the requirement is still met down to a geometric efficiency of %.0f%% (the specification is 66%%)." % (100 * geo_min))
    print("   Against the 20%% rule: the light budget has %.1f%% without the reserve and %.0f%% with all of it. It meets the rule only if the reserve is counted as margin and nothing else draws on it." % (100 * (P_WAFER / need - 1), 100 * (P_WAFER * RESERVE / need - 1)))
    for dose in (300.0,): print("   at 30 mJ/cm2: %.0f wafers/hour budgeted (%.0f with the reserve)" % (B.wph(P_WAFER, dose)[0], B.wph(P_WAFER * RESERVE, dose)[0]))
    low = d4 * (1 - (1 - w38 / 220)); print("   If the model is as wrong for this design as it was out of sample, and in the unfavourable direction: %.0f wafers/hour." % low)
    RES.update(power_needed=round(need, 3), margin_percent=round(100 * (P_WAFER / need - 1), 1), margin_with_reserve=round(100 * (P_WAFER * RESERVE / need - 1), 1), wph_with_reserve=round(res, 1), geometry_floor=round(100 * geo_min, 1), wph_if_model_low=round(low, 1))
    RES["script_sha256"] = hashlib.sha256(open(__file__, 'rb').read()).hexdigest(); json.dump(RES, open(HERE + '/throughput17.results.json', 'w'), indent=1, sort_keys=True)
