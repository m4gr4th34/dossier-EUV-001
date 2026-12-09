#!/usr/bin/env python3
"""Chapter 2 rework: the cooling plates beside the strip, with a gas-gap conductance that matches the pressure.

Fifth referee pass, finding 10: the wafer model used 1,800 W/m2K (the continuum value for 0.1 mm of hydrogen), while
at the 400 Pa the design names the gap carries about half that. Here the conductance comes from the pressure, and the
pass mark for the plates is the displacement left in the strip, not a temperature.
Scope: parallel plates, hydrogen, the standard interpolation between free-molecular and continuum conduction
(1/h = gap/k + 1/h_free); accommodation coefficient assumed (1 and 0.5); gas flow out of the gap, and what it does to the
chamber's 5 Pa, are NOT modelled."""
import math, sys
HERE = __file__.rsplit('/', 1)[0] if '/' in __file__ else '.'
sys.path.insert(0, HERE); sys.path.insert(0, HERE + '/../light')
K_H2, GAMMA, RS, T = 0.18, 1.405, 4124.0, 295.0
def save(name, res):
    """Write the headline results beside the script, with the script's own hash, so blueprint/consistency.py can check the text against them without re-running the model."""
    import json, hashlib
    res = dict(res); res["script_sha256"] = hashlib.sha256(open(__file__, 'rb').read()).hexdigest()
    json.dump(res, open(HERE + '/' + name, 'w'), indent=1, sort_keys=True)
def h_free(p, a=1.0): return a / (2 - a) * (GAMMA + 1) / (GAMMA - 1) * p * math.sqrt(RS / (8 * math.pi * T))
def h_gap(p, gap=1e-4, a=1.0): return 1.0 / (gap / K_H2 + 1.0 / h_free(p, a))
if __name__ == "__main__":
    ok = True; print("VALIDATION of plates17.py")
    t1 = abs(h_free(5.0) - 22.1) < 0.3; print("1. free-molecular hydrogen at 5 Pa: %.1f W/m2K (the 22 quoted since the second referee pass) -> %s" % (h_free(5.0), "PASS" if t1 else "FAIL")); ok &= t1
    t2 = abs(h_gap(1e7) / 1800 - 1) < 0.01 and abs(h_gap(0.5) / h_free(0.5) - 1) < 0.01; print("2. limits: at very high pressure %.0f W/m2K (continuum 1,800); at 0.5 Pa %.2f against free-molecular %.2f -> %s" % (h_gap(1e7), h_gap(0.5), h_free(0.5), "PASS" if t2 else "FAIL")); ok &= t2
    t3 = abs(h_gap(400.0) - 900) < 30; print("3. at 400 Pa: %.0f W/m2K (the referee's 'about 900') -> %s" % (h_gap(400.0), "PASS" if t3 else "FAIL")); ok &= t3
    print("ALL PASS" if ok else "VALIDATION FAILED"); 
    if not ok: sys.exit(1)
    print("\nCONDUCTANCE of a 0.1 mm hydrogen gap")
    for p in (5, 100, 400, 1000, 3000):
        print("   %5d Pa: %5.0f W/m2K if every molecule takes the wall's temperature; %5.0f if half do" % (p, h_gap(p), h_gap(p, a=0.5)))
    lo, hi = 100.0, 1e5
    for _ in range(60):
        mid = math.sqrt(lo * hi); lo, hi = (mid, hi) if h_gap(mid) < 1620 else (lo, mid)
    print("   to come within a tenth of 1,800 the gap needs %.0f Pa" % lo); RES = {"h_400": round(h_gap(400.0)), "h_400_half": round(h_gap(400.0, a=0.5)), "h_free_5": round(h_free(5.0), 1), "pa_for_1620": round(lo), "runs": {}}
    import wafer as W, budget as B
    v = B.wph(1.30, 200.0)[1]; need = 200.0 * v / (2 * 2.5e-3)
    print("\nDESIGN POINT: 1 mm strip, 20 mJ/cm2, %.3f m/s, two plates 2.5 mm long; each must remove %.0f W/m2" % (v, need))
    for p, a in ((400, 1.0), (400, 0.5), (3000, 1.0)):
        g = h_gap(p, a=a)
        for cool in (1.0, 0.95, 0.9):
            r = W.run(ks=1e12, dose=200.0, v=v, slit=1e-3, cool=cool, lp=2.5e-3, gp=g)
            RES["runs"]["%d_%.1f_%d" % (p, a, round(100 * cool))] = dict(plate_K=round(-r["tp"], 1), left_nm=round(r["lin_max"] * 1e9, 2))
            print("   %4d Pa, accommodation %.1f: %4.0f W/m2K, plates %4.1f K below the wafer, removal matched to %3.0f%%: %.2f nm left in the strip after the per-field correction (rms %.2f)" % (p, a, g, -r["tp"], 100 * cool, r["lin_max"] * 1e9, r["lin_rms"] * 1e9))
    r = W.run(ks=1e12, dose=200.0, v=v, slit=1e-3); print("   no plates: %.2f nm" % (r["lin_max"] * 1e9))
    RES.update(no_plates_nm=round(r["lin_max"] * 1e9, 2), flux_each=round(need)); save("plates17.results.json", RES)
