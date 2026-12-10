#!/usr/bin/env python3
"""Chapter 2, chain 6 run 6 (ledger G16, H15): THE DESIGNS THAT ARE MISSING, AS REQUIREMENTS WITH NUMBERS.

The seventh referee pass scored P1 (complete) NOT MET: vibration isolation, the illuminator and the mirror heaters are requirements
without designs. Nothing here is a design either. Each part below turns an allowance into the numbers a designer would be held to,
by a model small enough to check by hand, and says what it leaves out.
  A. floor vibration -> the 0.08 nm overlay row: what the isolation and the stiffness of what it carries must be;
  B. the illuminator's 66%: a set of factors whose product reaches it;
  C. the heaters of the three-zone position: infrared power, the share absorbed, and the stray light it makes;
  D. cooling 15 mm under a mirror's surface: what the coolant's pressure prints through, and the flow the temperature trim asks for;
  E. the mask's heat at the source's reserve;
  F. what kind of number each overlay row is.
Order-of-magnitude models: one isolator and one internal resonance; a plate and an elastic half-space. Writes missing17.results.json."""
import sys, os, math, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import overlay17 as OV, budgets17 as BU
V_FLOOR, ROW_VIB = 6.25e-6, 0.08                      # m/s RMS in each third-octave band from 1 to 80 Hz (the level called VC-D, an ASSUMED site); nm, three standard deviations
BANDS = [2 ** (k / 3.0) for k in range(0, 20)]         # 1 Hz ... 80.6 Hz
def image_motion(f0, fn, Q=3.0, active=False, Qn=50.0):
    """RMS deflection (nm) of something with an internal resonance fn riding on an isolator of corner f0 on that floor.
    passive: damper between floor and frame (rolls off as 1/f far above f0); active: damping against inertial space (1/f2)."""
    s = 0.0
    for f in BANDS:
        r = f / f0; num = 1.0 if active else 1 + (r / Q) ** 2; T = math.sqrt(num / ((1 - r * r) ** 2 + (r / Q) ** 2)); a = 2 * math.pi * f * V_FLOOR * T
        rn = f / fn; s += (a / (2 * math.pi * fn) ** 2 / math.sqrt((1 - rn * rn) ** 2 + (rn / Qn) ** 2)) ** 2
    return 1e9 * math.sqrt(s)
def corner_for(fn, **kw):
    lo, hi = 0.05, 30.0
    for _ in range(60):
        mid = math.sqrt(lo * hi); lo, hi = (mid, hi) if 3 * image_motion(mid, fn, **kw) < ROW_VIB else (lo, mid)
    return lo
def main():
    RES = {}; ok = True
    print("VALIDATION")
    f0, fn, Q = 3.0, 400.0, 3.0; num = image_motion(f0, fn, Q=Q, active=True); k0 = min(range(len(BANDS)), key=lambda k: abs(BANDS[k] - f0)); res = 1e9 * V_FLOOR * Q * f0 / (2 * math.pi * fn ** 2)
    tail = 1e9 * V_FLOOR * f0 ** 2 / (2 * math.pi * fn ** 2) * math.sqrt(sum(1 / f ** 2 for f in BANDS[k0 + 1:])); low = 1e9 * V_FLOOR / (2 * math.pi * fn ** 2) * math.sqrt(sum(f ** 2 for f in BANDS[:k0])); hand = math.sqrt(res ** 2 + tail ** 2 + low ** 2)
    t1 = abs(num / hand - 1) < 0.25; ok &= t1; print("1. isolation sum against a hand formula (resonant band + the bands above and below it), corner 3 Hz, internal resonance 400 Hz: %.4f nm against %.4f nm -> %s" % (num, hand, "PASS" if t1 else "FAIL"))
    g = BU.geometry(); t2 = abs(g - 0.66) < 0.005; ok &= t2; print("2. the illuminator's share the light budget needs: %.3f (0.66 on file) -> %s" % (g, "PASS" if t2 else "FAIL"))

    print("\nA. FLOOR VIBRATION to the %.2f nm row (3 sigma), the image taken to move as far as the part that carries the last mirror bends" % ROW_VIB); RES["isolation"] = {}
    for fn in (200.0, 300.0, 500.0):
        row = {}
        for tag, kw in (("passive", dict(active=False)), ("active", dict(active=True))):
            fc = corner_for(fn, **kw); r = lambda f: f / fc; T = lambda f, a=kw["active"]: math.sqrt((1.0 if a else 1 + (r(f) / 3.0) ** 2) / ((1 - r(f) ** 2) ** 2 + (r(f) / 3.0) ** 2))
            row[tag] = dict(corner_Hz=round(fc, 2), T_1Hz=float("%.2g" % T(1.0)), T_10Hz=float("%.2g" % T(10.0)), T_100Hz=float("%.2g" % T(100.0)))
        RES["isolation"]["%d Hz" % fn] = row
        print("   internal resonance %3.0f Hz: passive isolator corner %.2f Hz (passes %.2g / %.2g / %.2g of the floor's motion at 1 / 10 / 100 Hz); damped against inertial space %.2f Hz (%.2g / %.2g / %.2g)"
              % (fn, row["passive"]["corner_Hz"], row["passive"]["T_1Hz"], row["passive"]["T_10Hz"], row["passive"]["T_100Hz"], row["active"]["corner_Hz"], row["active"]["T_1Hz"], row["active"]["T_10Hz"], row["active"]["T_100Hz"]))
    un = 3 * image_motion(1e6, 300.0, active=True); RES["isolation"]["no_isolation_300Hz_nm"] = round(un, 2); print("   with no isolation and a 300 Hz resonance the same sum gives %.2f nm" % un)
    print("   NOT in this: the tables' own reaction forces, sound, pumps and coolant flow, anything above 80 Hz, more than one resonance, how far the image moves per nanometre of bending (taken as 1)")

    print("\nB. THE ILLUMINATOR'S %.0f%%: one set of requirements whose product reaches it (every factor is the drafter's; none has a source)" % (100 * g))
    F = [("poles formed by steering every field facet's light into them, none thrown away", 1.00), ("field-facet mirror: lit area that is facet, not gap or edge", 0.90), ("the arc on the mask: light that falls inside the strip, not on its trimmed border", 0.88),
         ("blades that even out the dose along the arc", 0.95), ("openings, shadows of mounts, the doorway's edge", 0.95)]
    prod = math.prod(v for _, v in F); RES["illuminator"] = dict(needed=round(g, 4), factors=[[n_, v_] for n_, v_ in F], product=round(prod, 4), slack_percent=round(100 * (prod / g - 1), 1), masked_dipole=round(0.28 * prod, 3))
    for n_, v_ in F: print("   %.2f  %s" % (v_, n_))
    print("   product %.3f against %.3f needed: %.1f%% left for what is not listed. If the poles were cut from an evenly filled pupil by a mask (two poles, 28%% of the pupil) the product would be %.2f: the facets must steer." % (prod, g, 100 * (prod / g - 1), 0.28 * prod))

    print("\nC. THE HEATERS of the three-zone position (heat/flood17.py: what the heaters must be able to supply with the darkest mask)")
    FL = json.load(open(HERE + "/../heat/flood17.results.json")); hp = [FL["mirrors"]["M%d" % i]["states"]["S2u"]["heater_max_W"] for i in range(1, 7)]; tot = sum(hp); P_res = BU.WAFER_W * 1.2; ir_ok = 0.05 * P_res; RES["heater"] = dict(per_mirror_W=hp, total_W=round(tot, 1), cases={})
    print("   absorbed heater power by mirror, first to sixth: %s W; %.1f W in all" % (" / ".join("%.2f" % x for x in hp), tot))
    for A in (0.3, 0.4, 0.5):
        em = tot / A; refl = em - tot; RES["heater"]["cases"]["%.1f" % A] = dict(emitted_W=round(em, 1), reflected_W=round(refl, 1), share_allowed_to_wafer_percent=round(100 * ir_ok / refl, 2))
        print("   if the mirror coatings absorb %.0f%% of the infrared (ASSUMED; no figure on file): %.0f W shone, %.0f W reflected; no more than %.3f W of infrared may reach the wafer (5%% of the light in band), so %.2f%% of what is reflected"
              % (100 * A, em, refl, ir_ok, 100 * ir_ok / refl))
    print("   the absorbed share must stay steady to the zones' steadiness, 0.5%, as the coatings age; no source or wavelength is chosen here")

    print("\nD. COOLING 15 mm UNDER THE SURFACE: what the coolant's pressure prints through to the surface (glass 67.6 GPa, Poisson 0.17; pressure 2 bar against vacuum)")
    E_, nu, p, h = 67.6e9, 0.17, 2e5, 0.015; RES["cooling"] = dict(print={})
    for w, L in ((3e-3, 6e-3), (5e-3, 10e-3), (8e-3, 16e-3)):
        plate = 1e9 * p * w ** 4 * (1 - nu * nu) / (32 * E_ * h ** 3); k = 2 * math.pi / L; p0 = 2 / math.pi * p * math.sin(math.pi * w / L); half = 1e9 * 2 * (1 - nu * nu) * p0 / (E_ * k) * (1 + k * h) * math.exp(-k * h)
        RES["cooling"]["print"]["%g mm channels at %g mm" % (1e3 * w, 1e3 * L)] = dict(plate_nm=float("%.2g" % plate), halfspace_nm=float("%.2g" % half))
        print("   channels %.0f mm wide every %.0f mm: %.2g nm by a plate formula, %.2g nm as a ripple fading through thick glass (two rough estimates)" % (1e3 * w, 1e3 * L, plate, half))
    print("   a steady ripple of this size can be polished out with the coolant at pressure; a 1% pulsation of the pressure moves the surface a hundredth of it. Channels 8 mm wide at 16 mm print more than the mirror's whole figure allowance: they must be 5 mm at 10 mm or finer.")
    P1m = FL["mirrors"]["M1"]["states"]["S2u"]["power_W"]; trim = FL["depth"]["15 mm"]["S2u"]["trim_mK_min"]; flow = P1m / (4180.0 * 0.5 * trim * 1e-3) * 60.0
    RES["cooling"].update(first_mirror_W=P1m, trim_mK=trim, rise_mK_at_1Lmin=round(1e3 * P1m / (4180.0 / 60.0), 0), flow_Lmin_for_half_trim=round(flow, 1))
    print("   the first mirror carries %.2f W: at 1 litre of water a minute the coolant warms %.0f mK from inlet to outlet, against a trim of %.0f mK; to keep the rise to half the trim it needs %.1f litres a minute. What that flow shakes is not computed."
          % (P1m, 1e3 * P1m / (4180.0 / 60.0), trim, flow))

    print("\nE. THE MASK'S HEAT at the reserve (its front 2 to 7 K warmer than its cooled back at the design level, on file; glass 5 parts in a billion per kelvin; 66 mm from the centre of the pattern to its end; a quarter at the wafer)")
    RES["mask"] = {}
    for tag, fac in (("design", 1.0), ("reserve", 1.2)):
        lo, hi = (5e-9 * 0.066 * dT * fac / 4 * 1e9 for dT in (2.0, 7.0)); need = max(0.0, 1 - 0.20 / hi); RES["mask"][tag] = dict(nm=[round(lo, 3), round(hi, 3)], correction_needed_percent=round(100 * need, 0))
        print("   %-8s uncorrected %.2f to %.2f nm at the wafer against a row of 0.20: the correction must take out up to %.0f%%" % (tag, lo, hi, 100 * need))

    print("\nF. WHAT KIND OF NUMBER EACH OVERLAY ROW IS (seventh referee pass, finding 13)")
    KIND = {"SIMULATED": "the largest value met in a simulation (three random runs and three errors of tuning for the tables; the worst point of a field for the wafer)", "COMPUTED": "the largest value along the strip from a model, for stated loads", "ALLOWANCE": "a limit the part must be built to; read as three standard deviations when rows are added"}
    RES["rows"] = [[n_, v_, k_] for n_, v_, k_, _, _ in OV.ROWS]; cnt = {k: sum(1 for r in OV.ROWS if r[2] == k) for k in KIND}; RES["row_kinds"] = cnt
    for k, d in KIND.items(): print("   %d rows %s: %s" % (cnt[k], k, d))
    print("   adding them in quadrature treats all three kinds as if they were three standard deviations of independent errors; largest values are larger than that, so the sum leans high for the simulated and computed rows and says nothing about the allowances until parts are measured")
    RES["validation_ok"] = bool(ok); print("\nvalidation: %s" % ("ALL PASS" if ok else "FAIL"))
    RES["script_sha256"] = hashlib.sha256(open(__file__, "rb").read()).hexdigest(); json.dump(RES, open(HERE + "/missing17.results.json", "w"), indent=1, sort_keys=True); return ok
if __name__ == "__main__": sys.exit(0 if main() else 1)
