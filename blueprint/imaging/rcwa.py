#!/usr/bin/env python3
"""Stage 1d: a rigorous one-dimensional calculation of an EUV mask (coupled-wave method).

Geometry: vacuum / absorber lines of height h and period p (lines across the
plane of incidence) / ruthenium cap / 40 pairs of silicon and molybdenum /
substrate. Light polarised along the lines (TE) or across them (TM, added in
chain 3; the tables printed by this file are TE, system.py combines both). In the absorber layer the
field is expanded in diffraction orders and Maxwell's equations are solved
exactly for the periodic permittivity (Moharam's rigorous coupled-wave
analysis); the uniform layers underneath are handled exactly by a thin-film
recursion for every order. Truncation in the number of orders is the only
approximation, and convergence is tested.

Optical constants at 13.5 nm:
  Ta absorber   n 0.95595  k 0.03481   measured, Thakare et al. (imec, PTB), Ta-Co absorber paper
  Si            n 0.99900  k 0.00183   Henke/CXRO tables, as recalled by the drafter (not re-read)
  Mo            n 0.92347  k 0.00644   same
  Ru            n 0.88636  k 0.01706   same
Stack: 40 x (Si 4.17 nm on Mo 2.78 nm), period 6.95 nm, ideal sharp interfaces
(a real coating reflects a few points less), Ru cap 2.5 nm, absorber 60 nm.

Validation is printed first by `python3 rcwa.py`; nothing else in this dossier
may quote this script unless every validation line says PASS."""
import math, cmath
import numpy as np
LAM = 13.5
N_TA, N_SI, N_MO, N_RU = 0.95595 + 0.03481j, 0.99900 + 0.00183j, 0.92347 + 0.00644j, 0.88636 + 0.01706j
def kz(n, kx, k0):
    v = np.sqrt((k0 * n) ** 2 - kx ** 2 + 0j)
    return np.where(v.imag < 0, -v, v)
def stack(cap=2.5, pairs=40, d_si=4.17, d_mo=2.78, sub=N_SI):
    L = [(N_RU, cap)] if cap > 0 else []
    for _ in range(pairs): L += [(N_SI, d_si), (N_MO, d_mo)]
    return L, sub
def r_film(kx, layers, sub, lam=LAM, pol="TE"):
    """Reflection coefficient, incidence from vacuum, of uniform layers on a substrate, for transverse wavenumber(s) kx.
    TE: of the electric field along the lines. TM: of the magnetic field along the lines (admittances kz / n^2)."""
    k0 = 2 * math.pi / lam; kx = np.atleast_1d(np.asarray(kx, complex))
    ns = [1.0] + [n for n, _ in layers] + [sub]; ds = [0.0] + [d for _, d in layers]
    kzs = [kz(n, kx, k0) for n in ns]; g = kzs if pol == "TE" else [k / n ** 2 for k, n in zip(kzs, ns)]
    r = (g[-2] - g[-1]) / (g[-2] + g[-1])
    for j in range(len(ns) - 2, 0, -1):
        ph = np.exp(2j * kzs[j] * ds[j]); rij = (g[j - 1] - g[j]) / (g[j - 1] + g[j])
        r = (rij + r * ph) / (1 + rij * r * ph)
    return r
def grating(theta_sin, p, h, n_line=N_TA, duty=0.5, M=20, below=None, lam=LAM, n_gap=1.0, pol="TE"):
    """Reflected order amplitudes R_m (m = -M..M) of a lamellar grating on top of whatever `below(kx)` returns as the
    reflection coefficient seen from vacuum. Incidence from vacuum with sin(angle) = theta_sin, TE."""
    k0 = 2 * math.pi / lam; m = np.arange(-M, M + 1); N = len(m)
    kx = k0 * theta_sin + 2 * math.pi * m / p; kzv = kz(1.0, kx, k0)
    e_l, e_g = n_line ** 2, n_gap ** 2
    def fc(q):                                              # Fourier coefficient q of the permittivity; the GAP is centred at x = 0 (as in mask3d.py)
        return e_g + duty * (e_l - e_g) if q == 0 else (-1) ** q * (e_l - e_g) * math.sin(math.pi * q * duty) / (math.pi * q)
    E = np.array([[fc(i - j) for j in range(N)] for i in range(N)], complex)
    if pol == "TE":
        A = k0 ** 2 * E - np.diag(kx ** 2)
    else:
        # TM (magnetic field along the lines), with the factorisation rules that make the Fourier series converge
        # (Lalanne & Morris 1996; Li 1996): d2H/dz2 = -[[1/eps]]^-1 (k0^2 - Kx [[eps]]^-1 Kx) H, and E_x ~ [[1/eps]] dH/dz
        def fi(q): return 1 / e_g + duty * (1 / e_l - 1 / e_g) if q == 0 else (-1) ** q * (1 / e_l - 1 / e_g) * math.sin(math.pi * q * duty) / (math.pi * q)
        EI = np.array([[fi(i - j) for j in range(N)] for i in range(N)], complex); Kx = np.diag(kx)
        A = np.linalg.solve(EI, k0 ** 2 * np.eye(N) - Kx @ np.linalg.solve(E, Kx))
    w2, W = np.linalg.eig(A); Q = np.sqrt(w2 + 0j); Q = np.where(Q.imag < 0, -Q, Q); X = np.exp(1j * Q * h)
    V = W if pol == "TE" else EI @ W                         # what multiplies dF/dz in the second continuity condition
    r = below(kx) if below is not None else np.zeros(N, complex)
    inc = (m == 0).astype(complex); Z = np.zeros((N, N), complex); I = np.eye(N)
    # unknowns [R, c+, c-, D]
    S = np.block([[-I, W, W * X, Z],
                  [1j * np.diag(kzv), 1j * V * Q, -1j * V * (Q * X), Z],
                  [Z, W * X, W, -np.diag(1 + r)],
                  [Z, 1j * V * (Q * X), -1j * V * Q, -1j * np.diag(kzv * (1 - r))]])
    rhs = np.concatenate([inc, 1j * kzv * inc, np.zeros(2 * N)])
    sol = np.linalg.solve(S, rhs)
    return m, sol[:N], kx, kzv
def efficiency(R, kzv): return (np.abs(R) ** 2 * kzv.real / kzv[len(kzv) // 2].real)
def validate():
    ok = True; k0 = 2 * math.pi / LAM; L, sub = stack()
    # 1. bare multilayer
    best = max(((abs(r_film(k0 * math.sin(math.radians(6.0)), L, sub, lam)[0]) ** 2, lam) for lam in np.arange(13.2, 13.8, 0.005)))
    r6 = abs(r_film(k0 * math.sin(math.radians(6.0)), L, sub)[0]) ** 2
    ang = [abs(r_film(k0 * math.sin(math.radians(a)), L, sub)[0]) ** 2 for a in (0, 6, 10, 12, 14, 16)]
    # sensible = the known shape of a Bragg mirror tuned for 6 degrees: flat to about 10 degrees, falling steeply by 12-14,
    # with weak side lobes beyond (so NOT monotonic; a first version of this test wrongly demanded that)
    t1 = 0.60 <= r6 <= 0.78 and min(ang[0], ang[1], ang[2]) > 0.68 and 0.3 < ang[3] < 0.7 and ang[4] < 0.2 and ang[5] < 0.25
    print("1. bare multilayer with Ru cap, ideal interfaces: %.1f%% at 13.5 nm and 6 deg (peak %.1f%% at %.3f nm); by angle 0/6/10/12/14/16 deg: %s  -> %s" % (100 * r6, 100 * best[0], best[1], " ".join("%.0f%%" % (100 * a) for a in ang), "PASS" if t1 else "FAIL")); ok &= t1
    # 2. uniform absorber layer: coupled-wave vs thin-film recursion
    s6 = math.sin(math.radians(6.0)); below = lambda kx: r_film(kx, L, sub)
    m, R, kx, kzv = grating(s6, 136.0, 60.0, duty=1.0, M=8, below=below)
    rt = r_film(k0 * s6, [(N_TA, 60.0)] + L, sub)[0]; r0 = R[len(R) // 2]
    t2 = abs(r0 - rt) < 1e-9 and np.abs(np.delete(R, len(R) // 2)).max() < 1e-9
    print("2. uniform 60 nm Ta layer: coupled-wave %.6f%+.6fj, thin-film %.6f%+.6fj -> %s" % (r0.real, r0.imag, rt.real, rt.imag, "PASS" if t2 else "FAIL")); ok &= t2
    rb = r_film(k0 * s6, L, sub)[0]
    print("   absorber reflects %.2f%% (%.2f%% of the bare mirror's), phase %.0f deg from the mirror's; a published 60 nm Ta-based reference: about 1.3%% and 156 deg  [a check of the film-stack function only, not of the coupled-wave code; the published definition may differ]" % (100 * abs(rt) ** 2, 100 * abs(rt / rb) ** 2, abs(math.degrees(cmath.phase(rt / rb * cmath.exp(-2j * k0 * 60.0 * math.cos(math.radians(6.0))))))))
    # 3. energy: a lossless grating on a perfect mirror must return all the light
    m, R, kx, kzv = grating(0.2, 40.0, 25.0, n_line=1.5 + 0j, M=25, below=lambda kx: -np.ones(len(kx), complex))
    tot = efficiency(R, kzv)[np.abs(kzv.imag) < 1e-12].sum(); t3 = abs(tot - 1) < 1e-6
    print("3. lossless grating on a perfect mirror: reflected orders carry %.8f of the light -> %s" % (tot, "PASS" if t3 else "FAIL")); ok &= t3
    # 4. convergence with the number of orders (the hardest case used below)
    vals = []
    for M in (10, 20, 30, 45):
        m, R, kx, kzv = grating(math.sin(math.radians(9.3)) + 0.79 * 0.30 / 4, 4 * 26.0, 60.0, M=M, below=below); c = len(R) // 2; vals.append((R[c], R[c - 1]))
    d = max(abs(vals[-2][0] - vals[-1][0]), abs(vals[-2][1] - vals[-1][1])); t4 = d < 2e-4
    print("4. convergence, 13 nm lines at 12.7 deg: |R0|, |R-1| for 10/20/30/45 orders each side: %s ; last change %.1e -> %s" % ("  ".join("%.5f,%.5f" % (abs(a), abs(b)) for a, b in vals), d, "PASS" if t4 else "FAIL")); ok &= t4
    # 5. order coupling against an independent answer (added after the fourth referee pass): a thin, weak grating in
    #    vacuum must scatter into order m with the first-order (Born) amplitude i k0^2 eps_m / (2 kz_m) x integral of exp(i (kz_0 + kz_m) z) over the depth
    dn, hh, pp, sn = 1e-4, 2.0, 100.0, 0.1; m, R, kx, kzv = grating(sn, pp, hh, n_line=1 + dn + 0j, M=12, below=None); c = len(R) // 2
    eps1 = (-1) * ((1 + dn) ** 2 - 1) * math.sin(math.pi * 0.5) / math.pi
    phi = (kzv[c] + kzv[c + 1]) * hh   # the layer is not thin against the wavelength, so keep the phase integral through its depth
    born = 1j * k0 ** 2 * eps1 / (2 * kzv[c + 1]) * (cmath.exp(1j * phi) - 1) / (1j * (kzv[c] + kzv[c + 1])); rel = abs(R[c + 1] - born) / abs(born); t5 = rel < 5e-3
    print("5. weak grating in vacuum, first order: coupled-wave %.4e%+.4ej, first-order theory %.4e%+.4ej (difference %.1e) -> %s" % (R[c + 1].real, R[c + 1].imag, born.real, born.imag, rel, "PASS" if t5 else "FAIL")); ok &= t5
    # ---- second polarisation (TM), added in chain 3 run 2; each test against an independent answer ----
    m, R, kx, kzv = grating(s6, 136.0, 60.0, duty=1.0, M=8, below=lambda k: r_film(k, L, sub, pol="TM"), pol="TM")
    rt = r_film(k0 * s6, [(N_TA, 60.0)] + L, sub, pol="TM")[0]; r0 = R[len(R) // 2]; t6 = abs(r0 - rt) < 1e-9 and np.abs(np.delete(R, len(R) // 2)).max() < 1e-9
    rte = r_film(k0 * s6, L, sub)[0]; rtm = r_film(k0 * s6, L, sub, pol="TM")[0]; rn = (r_film(0.0, L, sub)[0], r_film(0.0, L, sub, pol="TM")[0])
    t6 &= abs(rn[0] + rn[1]) < 1e-12 and abs(rtm) ** 2 < abs(rte) ** 2
    print("6. TM, uniform 60 nm Ta layer: coupled-wave %.6f%+.6fj, thin-film %.6f%+.6fj; at normal incidence TM = -TE to %.0e; bare mirror at 6 deg TE %.2f%%, TM %.2f%% -> %s" % (r0.real, r0.imag, rt.real, rt.imag, abs(rn[0] + rn[1]), 100 * abs(rte) ** 2, 100 * abs(rtm) ** 2, "PASS" if t6 else "FAIL")); ok &= t6
    vals = []
    for M_ in (15, 25, 40):
        m, R, kx, kzv = grating(0.2, 40.0, 25.0, n_line=1.5 + 0j, M=M_, below=lambda k: -np.ones(len(k), complex), pol="TM"); vals.append(efficiency(R, kzv)[np.abs(kzv.imag) < 1e-12].sum())
    t7 = abs(vals[-1] - 1) < 1e-6
    print("7. TM, lossless grating on a perfect mirror: reflected orders carry %.8f of the light -> %s" % (vals[-1], "PASS" if t7 else "FAIL")); ok &= t7
    dn, hh, pp, sn = 1e-4, 2.0, 30.0, 0.5; m, R, kx, kzv = grating(sn, pp, hh, n_line=1 + dn + 0j, M=12, below=None, pol="TM"); c = len(R) // 2
    mte, Rte, _, _ = grating(sn, pp, hh, n_line=1 + dn + 0j, M=12, below=None)
    eps1 = (-1) * ((1 + dn) ** 2 - 1) * math.sin(math.pi * 0.5) / math.pi; geo = kx[c] * kx[c + 1] - kzv[c] * kzv[c + 1]
    born = 1j * geo * eps1 / (2 * kzv[c + 1]) * (cmath.exp(1j * (kzv[c] + kzv[c + 1]) * hh) - 1) / (1j * (kzv[c] + kzv[c + 1])); rel = abs(R[c + 1] - born) / abs(born); t8 = rel < 5e-3
    print("8. TM, weak grating in vacuum at 30 deg, first order leaving at 72 deg: coupled-wave %.4e%+.4ej, first-order theory %.4e%+.4ej (difference %.1e); TM/TE amplitude ratio %.3f, theory %.3f -> %s" % (R[c + 1].real, R[c + 1].imag, born.real, born.imag, rel, abs(R[c + 1] / Rte[c + 1]), abs(geo) / k0 ** 2, "PASS" if t8 else "FAIL")); ok &= t8
    vals = []
    for M_ in (10, 20, 30, 45):
        m, R, kx, kzv = grating(math.sin(math.radians(4.0)) + 0.79 * 0.25 / 4, 4 * 34.0, 60.0, M=M_, below=lambda k: r_film(k, L, sub, pol="TM"), pol="TM"); c = len(R) // 2; vals.append((R[c], R[c - 1]))
    d = max(abs(vals[1][0] - vals[-1][0]), abs(vals[1][1] - vals[-1][1])); t9 = d < 5e-4
    print("9. TM convergence, 17 nm lines at 4 deg: |R0|, |R-1| for 10/20/30/45 orders each side: %s ; 20 against 45 orders: %.1e -> %s" % ("  ".join("%.5f,%.5f" % (abs(a), abs(b)) for a, b in vals), d, "PASS" if t9 else "FAIL")); ok &= t9
    return ok
def poles(kind, hp, NA, n=41):
    g = np.linspace(-1, 1, n); X, Y = np.meshgrid(g, g); R = np.hypot(X, Y)
    if kind == "20% poles": m = (np.abs(X) >= 0.55) & (R <= 0.98) & (np.abs(Y) <= 0.42)
    else:                                                    # poles centred where the two beams sit symmetrically in the pupil
        c = LAM / (2 * hp * NA) / 2; m = (np.abs(np.abs(X) - c) <= 0.18) & (R <= 0.98) & (np.abs(Y) <= 0.30)
    return X[m], Y[m]
def image(order_fn, hp, NA, chief_deg, kind, flare=0.085, n=41):
    """Abbe sum over the source; order_fn(sin_i, p_mask) -> {-1: A, 0: A, 1: A}."""
    p = 2 * hp; d = LAM / (p * NA); sx, sy = poles(kind, hp, NA, n); Z = 0j; B = 0.0; bal = []; cache = {}
    for x, y in zip(sx, sy):
        key = round(float(x), 6)
        if key not in cache: cache[key] = order_fn(math.sin(math.radians(chief_deg)) + x * NA / 4, 4 * p)
        A = cache[key]; B += abs(A[0]) ** 2
        for nn in (-1, 1):
            if math.hypot(x + nn * d, y) <= 1.0:
                B += abs(A[nn]) ** 2; Z += (A[0].conjugate() * A[1]) if nn == 1 else (A[0] * A[-1].conjugate()); bal.append((x, abs(A[nn]) / abs(A[0]), abs(A[0]) ** 2))
    C = 2 * abs(Z) / B * (1 - flare); shift = -math.atan2(Z.imag, Z.real) / (2 * math.pi) * p
    L_ = [b for b in bal if b[0] < 0]; R_ = [b for b in bal if b[0] > 0]
    return C, math.pi * C, shift, np.mean([b[1] for b in L_]), np.mean([b[1] for b in R_]), np.mean([b[2] for b in L_]), np.mean([b[2] for b in R_])
def rigorous(sin_i, p_mask, h=60.0, M=20, scale=1.0, pol="TE"):
    L, sub = stack(d_si=4.17 * scale, d_mo=2.78 * scale); m, R, kx, kzv = grating(sin_i, p_mask, h, M=M, below=lambda k: r_film(k, L, sub, pol=pol), pol=pol); c = len(R) // 2
    return {-1: R[c - 1], 0: R[c], 1: R[c + 1]}
if __name__ == "__main__":
    print("VALIDATION"); ok = validate(); print("ALL PASS" if ok else "VALIDATION FAILED - do not use")
    if ok:
        import mask3d
        est = lambda s_, p_: mask3d.orders(s_, p_)
        print("\nIMAGE through the mask (TE light, 8.5% flare, best focus). 'estimate' = the double-pass model of mask3d.py on the same source points.")
        for name, hp, NA, angles in (("17 nm lines, NA 0.25", 17.0, 0.25, (4.0, 6.0)), ("14.4 nm lines, NA 0.30", 14.4, 0.30, (6.0, 9.3)), ("13 nm lines, NA 0.30", 13.0, 0.30, (6.0, 9.3))):
            print(name)
            for kind in ("20% poles", "matched poles"):
                for ang in angles:
                    C, N, S, l, r, zl, zr = image(rigorous, hp, NA, ang, kind); Ce, Ne, Se, le, re_, _, _ = image(est, hp, NA, ang, kind)
                    print("   %-13s %4.1f deg: rigorous contrast %.2f steepness %.2f displaced %+.2f nm, side/main beam %.2f | %.2f, main-beam strength %.3f | %.3f   [estimate: %.2f, %.2f, %+.2f]" % (kind, ang, C, N, S, l, r, zl, zr, Ce, Ne, Se))
        # ---- added after the fourth referee pass ----
        print("\nMASK BLANK TUNED FOR THE ANGLE. The blank above is tuned for 6 degrees. A blank for a 9.3 degree machine would have a thicker period.")
        k0 = 2 * math.pi / LAM
        for sc in (1.0, 1.0100, 1.0125, 1.0150):
            L, sub = stack(d_si=4.17 * sc, d_mo=2.78 * sc)
            refl = ["%.0f%%" % (100 * abs(r_film(k0 * math.sin(math.radians(a)), L, sub)[0]) ** 2) for a in (5.9, 9.3, 12.7, 13.0)]
            fn = lambda s_, p_, sc=sc: rigorous(s_, p_, scale=sc)
            res = [image(fn, hp, 0.30, 9.3, kind)[1] for hp in (14.4, 13.0) for kind in ("20% poles", "matched poles")]
            print("   period x%.4f: bare mirror at 5.9/9.3/12.7/13.0 deg: %s ; steepness at 9.3 deg, 20%% poles / matched poles: 14.4 nm lines %.2f / %.2f, 13 nm lines %.2f / %.2f" % ((sc, " ".join(refl)) + tuple(res)))
        print("\nSOURCE GRID. Steepness with 41 and with 161 source points across the aperture (the order count above converges far faster than this):")
        for name, hp, NA, ang in (("17 nm lines at 4 deg", 17.0, 0.25, 4.0), ("13 nm lines at 9.3 deg", 13.0, 0.30, 9.3)):
            print("   %s, 20%% poles: %.2f and %.2f" % (name, image(rigorous, hp, NA, ang, "20% poles", n=41)[1], image(rigorous, hp, NA, ang, "20% poles", n=161)[1]))
        g = np.linspace(-1, 1, 161); X, Y = np.meshgrid(g, g); disc = (np.hypot(X, Y) <= 1.0).sum()
        print("   the '20%% poles' fill %.1f%% of the aperture; the matched poles %.1f%% at 17 nm lines and %.1f%% at 13 nm lines" % (100 * len(poles("20% poles", 17.0, 0.25, 161)[0]) / disc, 100 * len(poles("matched poles", 17.0, 0.25, 161)[0]) / disc, 100 * len(poles("matched poles", 13.0, 0.30, 161)[0]) / disc))

