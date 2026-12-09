#!/usr/bin/env python3
"""Chapter 2: the PROPOSED light, throughput, dose and line-width budgets for the 17 nm machine.

These are this dossier's own allocations. Where a number is computed it is checked against an
independent answer first; where it is an allowance it is printed as one. Nothing here is ASML's budget."""
import sys, math
import numpy as np
HERE = __file__.rsplit('/', 1)[0] if '/' in __file__ else '.'
sys.path.insert(0, HERE + '/../imaging'); sys.path.insert(0, HERE + '/../throughput'); sys.path.insert(0, HERE + '/../optics')
import fit as F

# THE SCAN LENGTH (sixth referee pass, finding 1). The strip of light is an arc, not a bar: radius = object height / reduction = 120 mm / 4,
# chord = the 26 mm field width. Its ends trail its middle by the arc's depth, and the wafer must travel that much further before
# every point of the field has passed through the light. Earlier versions used field + strip only (34 mm).
FIELD_L, STRIP_W, ARC_R, CHORD = 0.033, 0.001, 0.120 / 4, 0.026
def arc_depth(R=ARC_R, chord=CHORD): return R - math.sqrt(R * R - (chord / 2) ** 2)
def scan_length(field=FIELD_L, strip=STRIP_W, depth=None): return field + strip + (arc_depth() if depth is None else depth)
def scan_length_direct(field=FIELD_L, strip=STRIP_W, R=ARC_R, chord=CHORD, n=2001):
    """Independent of the formula: for each position across the field, find when the first point enters the strip and the last point leaves it."""
    xs = np.linspace(-chord / 2, chord / 2, n); yc = np.sqrt(R * R - xs * xs) - R          # where the strip's centre line sits at each x
    start = (yc - strip / 2).min(); end = (yc + strip / 2).max() + field                   # travel from first entry anywhere to last exit anywhere
    return end - start
def per_field(v, a=20.0, tj=0.010, settle=0.016, L=None):
    L = scan_length() if L is None else L
    return L / v + max(2 * v / a, 2 * math.sqrt(0.026 / a)) + tj + settle
def wph(P, dose, swap=4.0, fields=96, **kw):
    v = P / (dose * 0.026); return 3600.0 / (fields * per_field(v, **kw) + swap), v
def dose_noise(profile, sigma_p):
    w = np.asarray(profile, float); return sigma_p * math.sqrt((w ** 2).sum()) / w.sum()

if __name__ == "__main__":
    ok = True; rng = np.random.default_rng(3)
    print("VALIDATION")
    # 1. the throughput formula here reproduces the fitted machine of fit.py
    v, swap, P, share = F.fit(20.0, 0.010, 0.016, step=True); t = 3600.0 / (96 * per_field(v, L=0.035) + swap); t1 = abs(t - 170) < 0.01
    print("1. throughput formula with fit.py's fitted speed and swap time (2 mm strip): %.2f wafers/hour (published: 170) -> %s" % (t, "PASS" if t1 else "FAIL")); ok &= t1
    # 2. dose noise through a strip profile: formula against direct simulation
    N = 203; trap = np.concatenate([np.linspace(0, 1, 31)[1:], np.ones(N - 60), np.linspace(1, 0, 31)[:-1]]); sp = 0.02
    sim = (rng.normal(1, sp, size=(20000, len(trap))) @ trap / trap.sum()).std(); frm = dose_noise(trap, sp); t2 = abs(sim / frm - 1) < 0.03
    print("2. dose noise, %d pulses through a trapezoidal strip, 2%% per pulse: %.4f%% by 20,000 simulated exposures, %.4f%% by formula (a flat strip would give %.4f%%) -> %s" % (len(trap), 100 * sim, 100 * frm, 100 * sp / math.sqrt(len(trap)), "PASS" if t2 else "FAIL")); ok &= t2
    # 3. line width against dose: 2/NILS, checked by solving the threshold crossing of the image directly
    hp = 17.0; p = 2 * hp; nils = 2.11; C = nils / math.pi; dl = 0.01
    xs = np.linspace(0, p / 2, 2000001); I = (1 + dl) * (1 + C * np.cos(2 * math.pi * xs / p)); edge = xs[np.argmin(np.abs(I - 1.0))]; dcd = 2 * (edge - p / 4)
    t3 = abs(dcd / (2 * dl * hp / nils) - 1) < 0.02; print("3. 1%% more dose widens a 17 nm space by %.4f nm by direct solution, %.4f nm by 2 x dose / steepness -> %s" % (dcd, 2 * dl * hp / nils, "PASS" if t3 else "FAIL")); ok &= t3
    import json as _json
    P_ = _json.load(open(HERE + '/../optics/hudyma_reopt_na025_ring1mm.json')); hts = P_.get("object_heights_mm"); mid_h = float(np.mean(hts)) if hts else 120.0
    t4 = abs(scan_length() - scan_length_direct()) < 1e-6 and abs(arc_depth() - ARC_R * (1 - math.cos(math.asin(CHORD / 2 / ARC_R)))) < 1e-12 and abs(mid_h / P_["reduction"] / 1e3 - ARC_R) < 1e-9
    print("4. scan length: field %.0f mm + strip %.0f mm + arc depth %.2f mm = %.2f mm by formula, %.2f mm by following the strip across the field; arc radius %.1f mm from the prescription's object height %.0f mm at %dx -> %s"
          % (1e3 * FIELD_L, 1e3 * STRIP_W, 1e3 * arc_depth(), 1e3 * scan_length(), 1e3 * scan_length_direct(), 1e3 * ARC_R, mid_h, P_["reduction"], "PASS" if t4 else "FAIL")); ok &= t4
    print("ALL PASS" if ok else "VALIDATION FAILED - do not use")
    if ok:
        print("\nA. LIGHT, doorway to wafer, as an allocation (250 W in band at the doorway)")
        rows = [("four illuminator mirrors at 67% each", 0.67 ** 4, "reflectivity of a real coating; G4"),
                ("illuminator geometric efficiency (facet gaps, fill, strip overfill)", None, "THE SPECIFICATION this budget hands to the illuminator"),
                ("mask, clear area", 0.65, "H5"),
                ("six projection mirrors at 67% each", 0.67 ** 6, "as above"),
                ("colour: light the mirrors pass less of than the source meter counts", 0.80, "E1: over-count 1.2-1.3"),
                ("hydrogen gas", 0.97, "H1: about 3% over 5 m"),
                ("light scattered out of the image", 0.95, "allowance (roughness 1.05-1.24 in G4)"),
                ("held back for dose control", 0.90, "allowance"),
                ("protective membrane on the mask", 1.00, "none in this proposal")]
        known = np.prod([r[1] for r in rows if r[1] is not None]); target_W = 1.30; need = target_W / 250.0 / known
        for name, val, why in rows: print("   %-70s %s   %s" % (name, ("%.3f" % val) if val is not None else ">= %.2f" % need, why))
        print("   everything but the illuminator's geometry: %.3f%%; target at the wafer %.2f W = %.2f%% of 250 W; so the geometry must pass at least %.0f%%" % (100 * known, target_W, 100 * target_W / 250, 100 * need))
        print("   (with 70%% mirrors instead of 67%% the same target needs only %.0f%%; the published throughputs of a real machine imply 0.49-0.64%% overall, H4)" % (100 * target_W / 250 / (known * (0.70 / 0.67) ** 10)))
        print("\nB. THROUGHPUT for %.2f W at the wafer, 96 fields, 1 mm strip (%.2f mm scans: the arc is %.2f mm deep), 20 m/s2, 26 ms of jerk and settling, 4 s to exchange wafers (assumed)" % (target_W, 1e3 * scan_length(), 1e3 * arc_depth()))
        for dose in (200.0, 300.0):
            w, v = wph(target_W, dose); print("   %.0f mJ/cm2: %.3f m/s, %.0f ms per field, %.0f wafers/hour; pulses per point at 50 kHz: %.0f" % (dose / 10, v, 1e3 * per_field(v), w, 1e-3 / v * 5e4))
        w64, v64 = wph(0.0064 * 250, 200.0); print("   if the wafer received 0.64%% (the top of the range implied by a real machine): %.0f wafers/hour" % w64)
        print("\nC. ETENDUE: optics accept 26 mm x 1 mm x pi x 0.25^2 x 13.1%% (matched poles) = %.2f mm2 sr; a 0.2 mm plasma over 5 sr has %.2f; it fits %.1f times over" % (26 * math.pi * 0.0625 * 0.131, math.pi * 0.01 * 5, 26 * math.pi * 0.0625 * 0.131 / (math.pi * 0.01 * 5)))
        print("\nD. DOSE at a point, 20 mJ/cm2: %d pulses; with 2%% pulse-to-pulse noise (1 sigma, an allowance): %.2f%% (1 sigma), %.2f%% (3 sigma)" % (N, 100 * dose_noise(trap, 0.02), 300 * dose_noise(trap, 0.02)))
        import rcwa, system as SY
        src = rcwa.poles("matched poles", 17.0, 0.25); S = SY.setup(17.0, 0.25, 4.0, src)
        print("\nE. POLE BALANCE: one pole brighter than the other tilts the image through focus")
        base = (SY.image(S, 50.0)[2] - SY.image(S, -50.0)[2]) / 100.0
        for eps in (0.02, 0.05):
            S2 = dict(S); wgt = np.where(S["sx"] > 0, math.sqrt(1 + eps), 1.0); S2["pols"] = [(pol, A * wgt) for pol, A in S["pols"]]
            sl = (SY.image(S2, 50.0)[2] - SY.image(S2, -50.0)[2]) / 100.0
            print("   %.0f%% imbalance: pattern slides %+.2f thousandths of a nm per nm of focus more than balanced (%+.2f); over 46 nm of focus error: %.3f nm" % (100 * eps, 1e3 * (sl - base), 1e3 * base, abs(sl - base) * 46))
        print("\nF. LINE WIDTH of 17 nm lines (3 sigma, nm), steepness 2.11 (matched poles, design wavefront, 3 nm blur)")
        k = 2 * 17.0 / 2.11; terms = [("dose repeatability 0.5%", k * 0.005), ("uniformity along the strip 0.5%", k * 0.005), ("flare variation 0.5% of the dose", k * 0.005),
                 ("focus: steepness 2.11 -> 2.00 at the edge of the range, with a 5% dose offset", 2 * 0.05 * 17 * (1 / 2.00 - 1 / 2.11)), ("1 nm of jitter, with a 5% dose offset", 2 * 0.05 * 17 * (1 / (2.11 * 0.983) - 1 / 2.11))]
        for n_, v_ in terms: print("   %-80s %.3f" % (n_, v_))
        tot = math.sqrt(sum(v_ ** 2 for _, v_ in terms)); print("   in quadrature: %.2f nm = %.1f%% of the line; proposed machine allowance 0.34 nm (2%%): %.0f%% used" % (tot, 100 * tot / 17, 100 * tot / 0.34))
        ph = 200.0 / (1240.0 / 13.5 * 1.602e-19) * (17e-9) ** 2; ab = 0.2 * ph
        print("   photon counting (a limit of physics, not of the machine): %.0f photons land on a 17 nm square at 20 mJ/cm2; if a fifth are absorbed, %.0f: +-%.1f%%, which moves 17 nm of edge by %.2f nm (1 sigma)" % (ph, ab, 100 / math.sqrt(ab), 17 / 2.11 / math.sqrt(ab)))
        print("\nG. WAFER HEATING with the strip halved (same power, twice the brightness), clamp 1e12 N/m3, 20 mJ/cm2, %.3f m/s" % wph(target_W, 200.0)[1])
        sys.path.insert(0, HERE + '/../heat'); import wafer as WH
        for slit in (2e-3, 1e-3):
            for cool, lp in ((0.0, 10e-3), (1.0, 2.5e-3)):
                WH.show("strip %.0f mm, %s" % (slit * 1e3, "no cooling" if cool == 0 else "cooling plates 2.5 mm long"), ks=1e12, dose=200.0, v=wph(target_W, 200.0)[1], slit=slit, cool=cool, lp=lp)
