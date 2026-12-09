#!/usr/bin/env python3
"""Chapter 2 rework: the reflective coatings as a source of wavefront error.

Fifth referee pass, finding 11: the wavefront budget had no row for the multilayer coatings. Here:
  1. the range of angles at which light meets each mirror (from the ray trace), and so how much the coating's layer
     thickness must vary across each mirror to stay tuned (a graded coating);
  2. how far the reflecting surface effectively moves when the whole stack is a fraction too thick (thin-film
     calculation, the same code that models the mask blank), and so the thickness evenness a figure allowance needs;
  3. what is left if the grading is right: the difference in reflected phase between the two polarisations and between
     the angles that meet at one point.
Scope: 40 pairs of molybdenum and silicon, 6.95 nm period at normal incidence, sharp interfaces, tabulated indices at
13.5 nm, 2.5 nm ruthenium cap; no interdiffusion layers, no stress; the grading is taken as ideal (each point tuned to
its own mean angle); errors of thickness are taken as the same fraction in every layer. Validation first."""
import sys, math
import numpy as np
HERE = __file__.rsplit('/', 1)[0] if '/' in __file__ else '.'
sys.path.insert(0, HERE); sys.path.insert(0, HERE + '/../imaging')
import rcwa
LAM = rcwa.LAM; K0 = 2 * math.pi / LAM
def save(name, res):
    """Write the headline results beside the script, with the script's own hash, so blueprint/consistency.py can check the text against them without re-running the model."""
    import json, hashlib
    res = dict(res); res["script_sha256"] = hashlib.sha256(open(__file__, 'rb').read()).hexdigest()
    json.dump(res, open(HERE + '/' + name, 'w'), indent=1, sort_keys=True)
def stack(scale=1.0, pairs=40): return [(n, d * scale) for n, d in rcwa.stack(pairs=pairs)[0]]
def thickness(layers): return sum(d for _, d in layers)
def refl(theta_deg, scale=1.0, pol="TE", lam=LAM): return rcwa.r_film(2 * math.pi / lam * math.sin(math.radians(theta_deg)), stack(scale), rcwa.N_SI, lam=lam, pol=pol)[0]
def tuned(theta_deg):
    """Thickness scale that puts the reflectivity peak (mean of both polarisations) at this angle."""
    s = np.linspace(0.98, 1.12, 1401); R = [0.5 * (abs(refl(theta_deg, x)) ** 2 + abs(refl(theta_deg, x, "TM")) ** 2) for x in s]
    return float(s[int(np.argmax(R))])
def height(theta_deg, scale, dscale, pol="TE"):
    """Equivalent movement of the reflecting surface (nm, toward the light) when every layer grows by the fraction dscale."""
    r0, r1 = refl(theta_deg, scale, pol), refl(theta_deg, scale * (1 + dscale), pol); c = math.cos(math.radians(theta_deg))
    grown = thickness(stack(scale)) * dscale                       # the top surface rises by this much
    return grown - np.angle(r1 / r0) / (2 * K0 * c), grown         # a higher surface advances the phase by 2 k cos(theta) x rise; add the change in the film's own phase
if __name__ == "__main__":
    ok = True; print("VALIDATION of coating17.py")
    a = refl(6.0, 1.0); b = rcwa.r_film(2 * math.pi / (LAM * 1.01) * math.sin(math.radians(6.0)), stack(1.01), rcwa.N_SI, lam=LAM * 1.01)[0]; t1 = abs(a - b) < 1e-12
    print("1. scaling: a stack 1%% thicker at a wavelength 1%% longer reflects exactly as before (same indices): difference %.1e -> %s" % (abs(a - b), "PASS" if t1 else "FAIL")); ok &= t1
    R6 = abs(refl(6.0, 1.0)) ** 2; t2 = 0.60 < R6 < 0.76; print("2. the mask blank's stack at 6 degrees reflects %.1f%% (ideal sharp layers; published real mirrors reach about 65-70%%) -> %s" % (100 * R6, "PASS" if t2 else "FAIL")); ok &= t2
    h1, g1 = height(6.0, 1.0, 1e-4); h2, g2 = height(6.0, 1.0, 2e-4); t3 = abs(h2 / h1 - 2) < 0.01; print("3. linear: twice the thickness error moves the surface twice as far (%.5f and %.5f nm) -> %s" % (h1, h2, "PASS" if t3 else "FAIL")); ok &= t3
    L = [(rcwa.N_RU, 300.0)]; r0 = rcwa.r_film(0.0, L, rcwa.N_SI)[0]; t4 = abs(abs(r0) ** 2 - abs((1 - rcwa.N_RU) / (1 + rcwa.N_RU)) ** 2) < 1e-4
    print("4. a thick absorbing film reflects like its bare surface: %.4f against %.4f -> %s" % (abs(r0) ** 2, abs((1 - rcwa.N_RU) / (1 + rcwa.N_RU)) ** 2, "PASS" if t4 else "FAIL")); ok &= t4
    print("ALL PASS" if ok else "VALIDATION FAILED - do not use")
    if not ok: sys.exit(1)
    import tolerance_ring1mm as T
    rt = T.rt; ch = rt.aim(120.0, 0, 0)
    def angles(lm):
        p = np.array([0.0, 120.0, 0.0]); d = np.array([lm[0], lm[1], math.sqrt(1 - lm[0] ** 2 - lm[1] ** 2)]); out = []
        for i in range(6):
            p, d2, t, q = rt.hit(i, p, d, {}); out.append(0.5 * math.degrees(math.acos(max(-1.0, min(1.0, float(-d @ d2)))))); d = d2
        return out
    A = [angles(ch)]
    for k in range(6):
        r = T.RSTOP * math.sqrt((k + 0.5) / 6)
        for j in range(16):
            th = 2 * math.pi * j / 16; A.append(angles(rt.aim(120.0, r * math.cos(th), r * math.sin(th), guess=ch)))
    A = np.array(A); lo, hi = A.min(0), A.max(0)
    print("\n1. ANGLES at which light meets each mirror (one field point, whole pupil) and the grading a tuned coating needs")
    t0 = thickness(stack(1.0)); tot = 0.0; RES = {"angles": [[round(float(lo[i]), 1), round(float(hi[i]), 1)] for i in range(6)], "grading_nm": [], "grading_percent": []}
    for i in range(6):
        s_lo, s_hi = tuned(lo[i]), tuned(hi[i]); dt = t0 * (s_hi - s_lo); tot = max(tot, dt); RES["grading_nm"].append(round(dt, 1)); RES["grading_percent"].append(round(100 * (s_hi / s_lo - 1), 2))
        print("   M%d: %.1f to %.1f degrees; layer thickness %.2f%% thicker at the steep end; the %.0f nm stack is %.1f nm thicker there (a shape the substrate's figure must allow for)" % (i + 1, lo[i], hi[i], 100 * (s_hi / s_lo - 1), t0 * s_lo, dt))
    print("\n2. THICKNESS ERRORS. If every layer is a fraction too thick, the reflecting surface moves by:")
    for th in (2.0, 9.0, 16.0):
        s = tuned(th); h, g = height(th, s, 1e-4); hm, _ = height(th, s, 1e-4, "TM"); print("   at %4.1f degrees: %.1f nm per 1%% of thickness (the stack's top rises %.1f nm per 1%%; the rest is the film's own phase); TM %.1f" % (th, h * 100, g * 100, hm * 100))
    s9 = tuned(9.0); per = height(9.0, s9, 1e-4)[0] / 1e-4; RES.update(stack_nm=round(t0, 1), nm_per_percent=round(per / 100, 2), even_for_002_percent=round(100 * 0.02 / per, 4), one_part_in=round(per / 0.02))
    for allow in (0.02, 0.04):
        print("   to hold a mirror's coating to %.2f nm of figure (after tilt and focus are taken out) the thickness must be even to %.4f%% (1 part in %.0f)" % (allow, 100 * allow / per, per / allow))
    print("\n3. IF THE GRADING IS RIGHT, what is left")
    for i in range(6):
        ph = []
        for th in (lo[i], hi[i]):
            s = tuned(th); ph.append((np.angle(refl(th, s)), np.angle(refl(th, s, "TM")), abs(refl(th, s)) ** 2, abs(refl(th, s, "TM")) ** 2))
        dpol = max(abs((p[0] - p[1]) % (2 * math.pi) - math.pi) for p in ph) * LAM / (2 * math.pi)       # the TM coefficient is of the magnetic field: half a wave of convention removed
        dang = abs((ph[0][0] - ph[1][0] + math.pi) % (2 * math.pi) - math.pi) * LAM / (2 * math.pi)
        print("   M%d: phase differs between the two ends of the angle range by %.3f nm of wavefront (smooth across the mirror - part of the optical design's shape, not an error); between polarisations by up to %.3f nm; reflectivity %.1f%% to %.1f%% (TM %.1f%% to %.1f%%)"
              % (i + 1, dang, dpol, 100 * ph[0][2], 100 * ph[1][2], 100 * ph[0][3], 100 * ph[1][3]))
    mis = 0.001; s = tuned(hi[4]); r0 = refl(hi[4], s); r1 = refl(hi[4] , s * (1 + mis)); print("   a grading wrong by 0.1%% at M5's steep end changes the reflectivity from %.2f%% to %.2f%%" % (100 * abs(r0) ** 2, 100 * abs(r1) ** 2))
    # 4. the two polarisations see slightly different mirrors: half the difference is a wavefront error for each
    grid = np.linspace(0.5, 17.5, 35); dtab = []
    for th in grid:
        s = tuned(th); dtab.append(((np.angle(refl(th, s)) - np.angle(refl(th, s, "TM"))) % (2 * math.pi) - math.pi) * LAM / (2 * math.pi))
    D = np.stack([np.interp(A[1:, i], grid, dtab) for i in range(6)], 1); tot = D.sum(1); w = np.ones(len(tot))
    rms = lambda v: float(np.sqrt(((v - v.mean()) ** 2).mean()))
    print("\n4. POLARISATION. Phase of one polarisation against the other, ideal graded coatings, over the pupil (piston removed), nm of wavefront RMS:")
    print("   by mirror: " + "; ".join("M%d %.3f" % (i + 1, rms(D[:, i])) for i in range(6)) + "; all six together %.3f" % rms(tot))
    print("   unpolarised light is half of each, so each polarisation's wavefront sits %.3f nm RMS from the mean: a fixed row for the wavefront budget" % (rms(tot) / 2))
    RES.update(polarisation_split=round(rms(tot) / 2, 3), polarisation_m5=round(rms(D[:, 4]), 3)); save("coating17.results.json", RES)
