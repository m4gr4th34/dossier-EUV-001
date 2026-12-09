#!/usr/bin/env python3
"""Chapter 2 rework: what absorbed light does to a mirror's surface, mirror by mirror.

Fifth referee pass, finding 5: the earlier figure was a constant-expansion half-space bound, and the system's heat
allowance (0.035 nm of wavefront) had been given whole to each mirror. Here:
  * steady heat conduction in glass of finite thickness cooled at the back, for the pattern of light that actually lands
    on each mirror: with poles matched to 17 nm lines every field point puts two spots on the mirror, and the 26 mm arc
    of field points smears them by a different amount on each mirror (Fourier solution, three-dimensional);
  * the glass expands as the SQUARE of its distance from the zero-expansion temperature (slope 1.6 ppb/K2), so with a
    temperature gradient through the glass it cannot be at zero expansion everywhere;
  * the surface rise from the strain field (half-space kernel: the mirror is treated as the top of stiff, thick glass);
  * the wavefront over the patch one field point uses, with piston, tilt and focus removed, and what it does to the
    position of 17 nm lines (per-term sensitivities from imaging/shift17.py);
  * the 0.035 nm shared among the six mirrors in proportion to absorbed power (in variance).
An axisymmetric finite-difference solver with a ring-integrated kernel is kept as an independent check of the Fourier one.
Scope: back held at one temperature; no bending of a free plate (a through-thickness gradient also bends the mirror,
mostly as focus); zero-expansion temperature even through the blank; heat spreads sideways as if the glass went on for
ever (periodic copies far away); each pole taken as a round spot of the same area; loads from H5 (time-averaged, mask
half covered), a bracket of four; material numbers typical of titania-silica glass, assumed (k 1.31 W/m.K, Poisson
0.17); in-band light only. The tilt of the heated surface moves the whole image; it is reported separately because it
belongs to overlay, not sharpness. Validation first."""
import math, sys, json
import numpy as np
HERE = __file__.rsplit('/', 1)[0] if '/' in __file__ else '.'
sys.path.insert(0, HERE + '/../imaging')
from scipy import sparse, special
from scipy.sparse.linalg import spsolve
K, NU, BETA = 1.31, 0.17, 1.6e-9
def conduct(a, Rm, t, nr=120, nz=80):
    """Temperature per watt absorbed evenly over radius a on top of a disc (radius Rm, thickness t), back at zero."""
    dr, dz = Rm / nr, t / nz; r = (np.arange(nr) + 0.5) * dr; z = (np.arange(nz) + 0.5) * dz; N = nr * nz; idx = lambda i, j: i * nz + j
    rows, cols, vals = [], [], []; b = np.zeros(N); cover = np.clip((a - (r - dr / 2)) / dr, 0, 1); q = 1.0 / (2 * math.pi * (r * dr * cover).sum())
    for i in range(nr):
        for j in range(nz):
            d = 0.0
            for (ii, w) in ((i - 1, (r[i] - dr / 2) * dz / dr), (i + 1, (r[i] + dr / 2) * dz / dr)):
                if 0 <= ii < nr: rows.append(idx(i, j)); cols.append(idx(ii, j)); vals.append(-K * w); d += K * w
            for (jj, w) in ((j - 1, r[i] * dr / dz), (j + 1, r[i] * dr / dz)):
                if 0 <= jj < nz: rows.append(idx(i, j)); cols.append(idx(i, jj)); vals.append(-K * w); d += K * w
            if j == nz - 1: d += K * r[i] * dr / (dz / 2)
            if j == 0: b[idx(i, j)] = q * cover[i] * r[i] * dr
            rows.append(idx(i, j)); cols.append(idx(i, j)); vals.append(d)
    T = spsolve(sparse.csr_matrix((vals, (rows, cols)), shape=(N, N)), b).reshape(nr, nz)
    return r, z, T, dr, dz
def kernel(r, z, dr, dz):
    """Surface rise at radius r[o] per unit strain in the ring cell (r[i], z[j]): (1+nu)/pi x volume x depth / distance^3, integrated round the ring.
    The kernel is sharply peaked for the shallowest layer: the radial step must be at most half the layer thickness (a 1:1 grid reads 2% high)."""
    ro = r[:, None, None]; rp = r[None, :, None]; zp = z[None, None, :]; A = ro ** 2 + rp ** 2 + zp ** 2; B = 2 * ro * rp
    ring = 4 * zp * special.ellipe(2 * B / (A + B)) / ((A - B) * np.sqrt(A + B))
    return (1 + NU) / math.pi * ring * rp * dr * dz
def rise(Kk, strain): return np.tensordot(Kk, strain, axes=([1, 2], [0, 1]))
def residual(r, u, a_s):
    """RMS over the disc r < a_s after removing piston and focus (area weights), and the cleaned profile."""
    m = r < a_s; w = r[m]; G = np.stack([np.ones(m.sum()), r[m] ** 2], 1); W = np.sqrt(w)[:, None]
    c = np.linalg.lstsq(G * W, u[m] * W[:, 0], rcond=None)[0]; res = u[m] - G @ c
    return math.sqrt((w * res ** 2).sum() / w.sum()), res, m
def save(name, res):
    """Write the headline results beside the script, with the script's own hash, so blueprint/consistency.py can check the text against them without re-running the model."""
    import json, hashlib
    res = dict(res); res["script_sha256"] = hashlib.sha256(open(__file__, 'rb').read()).hexdigest()
    json.dump(res, open(HERE + '/' + name, 'w'), indent=1, sort_keys=True)
def spectral(q, dx, t, nz=40):
    """Temperature (K) in glass of thickness t, back at zero, for a surface heat map q (W/m2) on a periodic square grid."""
    n = q.shape[0]; kx = 2 * math.pi * np.fft.fftfreq(n, dx); KX, KY = np.meshgrid(kx, kx, indexing="ij"); k = np.hypot(KX, KY); dz = t / nz; z = (np.arange(nz) + 0.5) * dz; qh = np.fft.fft2(q)
    T = np.empty((nz, n, n)); ks = np.where(k == 0, 1.0, k)
    for j, zz in enumerate(z):
        g = (np.exp(-ks * zz) - np.exp(-ks * (2 * t - zz))) / (1 + np.exp(-2 * ks * t)) / (K * ks); g[k == 0] = (t - zz) / K
        T[j] = np.fft.ifft2(qh * g).real
    return z, dz, k, T
def lift(strain, z, dz, k):
    """Surface rise from a strain field: in Fourier space 2(1+nu) x the strain at depth z x exp(-kz), summed over depth."""
    acc = np.zeros(strain.shape[1:], complex)
    for j, zz in enumerate(z): acc += np.fft.fft2(strain[j]) * np.exp(-k * zz) * dz
    return np.fft.ifft2(2 * (1 + NU) * acc).real
def spots(n, dx, h, a_s, kind="poles", arc=25.7, steps=41, cy=None):
    """Heat map per watt: for every point of the arc, the light of one field point lands in a disc of radius a_s centred
    h from the axis; with matched poles it fills two round spots at +-0.79 a_s along the scan direction (y)."""
    x = (np.arange(n) - n // 2) * dx; X, Y = np.meshgrid(x, x, indexing="ij"); Y = Y + (h if cy is None else cy); q = np.zeros((n, n)); b = a_s * math.sqrt(0.066)
    for p in np.radians(np.linspace(-arc, arc, steps) if arc else [0.0]):
        cx, cyy = h * math.sin(p), h * math.cos(p)
        if kind == "poles":
            for s in (-1, 1): q += np.clip((b + dx / 2 - np.hypot(X - cx, Y - cyy - s * 0.79 * a_s)) / dx, 0, 1)
        else: q += np.clip((a_s + dx / 2 - np.hypot(X - cx, Y - cyy)) / dx, 0, 1)
    return X, Y, q / (q.sum() * dx * dx)
def zfit(X, Y, u, cx, cy, a_s):
    import system as SY
    m = np.hypot(X - cx, Y - cy) < a_s; px, py = (Y[m] - cy) / a_s, (X[m] - cx) / a_s; G = np.stack([SY.zern(j, px, py) for j in range(1, 37)], 1)
    return np.linalg.lstsq(G, u[m], rcond=None)[0]
SLOPES = np.array(json.load(open(HERE + '/../imaging/shift17_slopes.json'))["slopes"])[:36]
def mirror(h, a_s, P0, t=0.05, kind="poles", offset=0.0, n=192, tz=None):
    L = 4 * (a_s + 0.45 * h) + 4 * t; dx = L / n; X, Y, q = spots(n, dx, h, a_s, kind); z, dz, k, T = spectral(q, dx, t)
    U0 = lift(np.ones_like(T), z, dz, k); U1 = lift(T, z, dz, k); U2 = lift(T * T, z, dz, k); out = {"peak": P0 * T[0].max(), "mean": P0 * (T[0] * q).sum() * dx * dx}
    for tag, p in (("mid", 0.0), ("end", math.radians(25.7))):
        cx, cy = h * math.sin(p), h * math.cos(p); c0, c1, c2 = (zfit(X, Y, U, cx, cy, a_s) for U in (U0, U1, U2))
        if tag == "mid":
            if tz is None: tz = P0 * (c1[4:] @ c2[4:]) / (c1[4:] @ c1[4:])
            tz_used = tz + offset; out["tz"] = tz
        dv = 2e9 * BETA * (P0 * c2 - tz_used * c1); fr = 1e9 * BETA * (P0 ** 2 * c2 - 2 * P0 * tz_used * c1 + tz_used ** 2 * c0)     # wavefront nm per W; frozen-in wavefront nm
        out[tag] = dict(wf=math.sqrt((dv[4:] ** 2).sum()), shift=float(SLOPES[4:] @ dv[4:]), hot=math.sqrt((fr[4:] ** 2).sum()), hot_shift=float(SLOPES[4:] @ fr[4:]), focus=dv[3], move=8.0 * dv[1], move_x=8.0 * dv[2], hot_move=8.0 * fr[1])   # whole-image shift = 2 x tilt coefficient / NA, NA 0.25
    return out
MIRRORS = [  # name, radius used by one field point (mm), distance of its centre from the axis (mm), absorbed W (low, high) - geometry from the ray trace (the outermost ring of rays traced, 0.97 of the marginal ray), loads from H5
    ("M1", 47, 67, 1.5, 5.9), ("M2", 68, 0, 1.1, 4.1), ("M3", 34, 67, 0.7, 2.9), ("M4", 67, 284, 0.5, 2.0), ("M5", 30, 20, 0.4, 1.4), ("M6", 117, 30, 0.3, 1.0)]
HEAT_WAVEFRONT = 0.035
def table(t=0.05, kind="poles", quiet=False):
    """Per mirror, at the low and high end of the load bracket: (name, load, share nm, result at best temperature, result 1 K off)."""
    tot = {0: sum(m[3] for m in MIRRORS), 1: sum(m[4] for m in MIRRORS)}; rows = []
    for name, a_s, h, lo, hi in MIRRORS:
        for which, P0 in ((0, lo), (1, hi)):
            best = mirror(h * 1e-3, a_s * 1e-3, P0, t, kind); off = mirror(h * 1e-3, a_s * 1e-3, P0, t, kind, offset=1.0, tz=best["tz"]); rows.append((name, P0, HEAT_WAVEFRONT * math.sqrt(P0 / tot[which]), best, off))
    return rows
if __name__ == "__main__":
    ok = True; print("VALIDATION of mirror.py")
    a = 0.05; r, z, T, dr, dz = conduct(a * 0.99999, a, 0.03); ex = 0.03 / (K * math.pi * a * a); t1 = abs(T[0, 0] / ex - 1) < 0.02
    print("1. finite differences: lit over its whole face the disc is a slab - top %.4f K/W against thickness / (k x area) = %.4f -> %s" % (T[0, 0], ex, "PASS" if t1 else "FAIL")); ok &= t1
    r, z, T, dr, dz = conduct(a, 8 * a, 8 * a, nr=480, nz=120); ex = 1.0 / (math.pi * a * K); t2 = abs(T[0, 0] / ex - 1) < 0.06
    print("2. finite differences: small patch on deep, wide glass - centre %.3f K/W against the half-space value 1 / (pi x a x k) = %.3f -> %s" % (T[0, 0], ex, "PASS" if t2 else "FAIL")); ok &= t2
    Kk = kernel(r, z, dr, dz); u = rise(Kk, T); bump = np.interp(0.0, r, u) - np.interp(a, r, u); ex = (1 + NU) / (4 * math.pi * K); t3 = abs(bump / ex - 1) < 0.03
    print("3. ring kernel, constant expansion, same case: centre rises above the patch edge by %.4f x alpha x P (closed form (1+nu)/(4 pi k) = %.4f) -> %s" % (bump, ex, "PASS" if t3 else "FAIL")); ok &= t3
    lay = np.zeros_like(T); lay[:, :6] = 1.0; u = rise(Kk, lay); ex = 2 * (1 + NU) * (6 * dz - (math.hypot(8 * a, 6 * dz) - 8 * a)); t4 = abs(u[0] / ex - 1) < 0.02
    print("4. ring kernel: a wide, thin layer of uniform strain lifts the surface by 2(1+nu) x strain x thickness (less the edge term for a layer of finite width) - %.5f against %.5f -> %s" % (u[0], ex, "PASS" if t4 else "FAIL")); ok &= t4
    # 5-6: the Fourier solver against the finite-difference one, same case: a 63 mm disc on 50 mm glass, constant and squared strain
    r, z, T, dr, dz = conduct(0.063, 0.30, 0.05, nr=600, nz=25); Kk = kernel(r, z, dr, dz); f1 = rise(Kk, T); f2 = rise(Kk, T * T)
    n = 256; dx = 1.2 / n; X, Y, q = spots(n, dx, 0.0, 0.063, kind="disc", arc=0); zz, dzz, kk, TT = spectral(q, dx, 0.05); s1 = lift(TT, zz, dzz, kk); s2 = lift(TT * TT, zz, dzz, kk); c = n // 2; xr = X[c:, c]
    t5 = abs(TT[0, c, c] / T[0, 0] - 1) < 0.03; print("5. Fourier against finite differences: centre temperature %.4f against %.4f K/W -> %s" % (TT[0, c, c], T[0, 0], "PASS" if t5 else "FAIL")); ok &= t5
    b1 = (s1[c, c] - np.interp(0.047, xr, s1[c:, c]), np.interp(0.0, r, f1) - np.interp(0.047, r, f1)); b2 = (s2[c, c] - np.interp(0.047, xr, s2[c:, c]), np.interp(0.0, r, f2) - np.interp(0.047, r, f2)); t6 = abs(b1[0] / b1[1] - 1) < 0.02 and abs(b2[0] / b2[1] - 1) < 0.02
    print("6. Fourier against finite differences: rise of the centre over a point 47 mm out, for strain = T: %.5f against %.5f; for strain = T squared: %.5f against %.5f -> %s" % (b1[0], b1[1], b2[0], b2[1], "PASS" if t6 else "FAIL")); ok &= t6
    m1 = mirror(0.067, 0.047, 5.9, n=192); m2 = mirror(0.067, 0.047, 5.9, n=288); t7 = abs(m1["mid"]["wf"] / m2["mid"]["wf"] - 1) < 0.1 and abs(m1["tz"] / m2["tz"] - 1) < 0.05
    print("7. grid: first mirror on a grid half again as fine - %.4f against %.4f nm/W, best temperature %.2f against %.2f K -> %s" % (m2["mid"]["wf"], m1["mid"]["wf"], m2["tz"], m1["tz"], "PASS" if t7 else "FAIL")); ok &= t7
    print("ALL PASS" if ok else "VALIDATION FAILED - do not use")
    if not ok: sys.exit(1)
    print("\nMIRROR BY MIRROR, glass 50 mm thick, back cooled, poles matched to 17 nm lines. Loads: H5, time-averaged, mask half covered (low and high end of the bracket).")
    print("The system's heat allowance of %.3f nm of wavefront is shared in proportion to absorbed power. 'Unbalanced heat' = a change in the absorbed power with the same pattern." % HEAT_WAVEFRONT)
    RES = {"mirrors": {}}; rows = table(); worst = None; acc = {0: 0.0, 1: 0.0}; mv = {0: 0.0, 1: 0.0}; mvd = {0: 0.0, 1: 0.0}
    for n_, (name, P0, share, best, off) in enumerate(rows):
        ab, ao = share / best["mid"]["wf"], share / off["mid"]["wf"]; ratio = max(abs(off[tg]["shift"]) / off["mid"]["wf"] for tg in ("mid", "end")); acc[n_ % 2] += (share * ratio) ** 2
        print("  %s %.1f W: hottest point %.1f K above the back; best zero-expansion temperature %.1f K above the back; wavefront moves %.4f nm per W of unbalanced heat at that temperature, %.4f nm/W if the glass is 1 K off; share %.4f nm -> heat steady to %.2f W (%.0f%% of the load), %.2f W (%.0f%%) at 1 K off; 17 nm lines move %.2f nm per nm of this wavefront (%.2f at the arc's end); shape frozen in at full load %.3f nm of wavefront, moving the lines %.3f nm"
              % (name, P0, best["peak"], best["tz"], best["mid"]["wf"], off["mid"]["wf"], share, ab, 100 * ab / P0, ao, 100 * ao / P0, abs(off["mid"]["shift"]) / off["mid"]["wf"], abs(off["end"]["shift"]) / off["end"]["wf"], best["mid"]["hot"], abs(best["mid"]["hot_shift"])))
        RES["mirrors"]["%s_%s" % (name, "low" if n_ % 2 == 0 else "high")] = dict(load=P0, peak_K=round(best["peak"], 1), best_K=round(best["tz"], 1), nm_per_W=round(best["mid"]["wf"], 4), nm_per_W_1K=round(off["mid"]["wf"], 4), share=round(share, 4), steady_W=round(ab, 3), steady_W_1K=round(ao, 3), frozen=round(best["mid"]["hot"], 3))
        d_ = abs(off["end"]["move"] - off["mid"]["move"]); mv[n_ % 2] += (ao * off["mid"]["move"]) ** 2; mvd[n_ % 2] += (ao * d_) ** 2
        print("        whole image: moves %.3f nm per W of unbalanced heat along the scan at mid-strip, %.3f at the arc's end (the two differ by %.3f); with the heat steady as above, %.3f nm and %.3f nm" % (abs(off["mid"]["move"]), abs(off["end"]["move"]), d_, ao * abs(off["mid"]["move"]), ao * d_))
        if worst is None or ao / P0 < worst[0]: worst = (ao / P0, name, P0, ao, ab)
    print("\nWHOLE-IMAGE SHIFT if every mirror's heat wandered by its full allowance: %.2f nm (low loads), %.2f nm (high loads) at mid-strip - an offset the alignment removes only if it is re-measured after the change; %.2f / %.2f nm of it differs between the middle and the end of the strip and is not removed by an offset" % (math.sqrt(mv[0]), math.sqrt(mv[1]), math.sqrt(mvd[0]), math.sqrt(mvd[1])))
    RES.update(tightest=dict(mirror=worst[1], load=worst[2], steady_W=round(worst[3], 3), percent=round(100 * worst[0], 1)), pattern_shift=[round(math.sqrt(acc[0]), 3), round(math.sqrt(acc[1]), 3)], image_shift=[round(math.sqrt(mv[0]), 3), round(math.sqrt(mv[1]), 3)], image_shift_along_strip=[round(math.sqrt(mvd[0]), 3), round(math.sqrt(mvd[1]), 3)])
    print("\nTIGHTEST: %s at %.1f W - the absorbed power must be steady to %.2f W (%.0f%% of the load) if the zero-expansion temperature is right to 1 K, %.2f W if it is exact" % (worst[1], worst[2], worst[3], 100 * worst[0], worst[4]))
    print("PATTERN SHIFT if every mirror used its whole share: %.3f nm (low loads), %.3f nm (high loads), in quadrature over six mirrors" % (math.sqrt(acc[0]), math.sqrt(acc[1])))
    for which, label in ((0, "low loads"), (1, "high loads")):
        hot = [(r[0], r[3]["mid"]["hot"]) for n_, r in enumerate(rows) if n_ % 2 == which]; tot_ = math.sqrt(sum(h[1] ** 2 for h in hot))
        RES["unheated_" + label.split()[0]] = round(tot_, 3)
        print("WITHOUT HEATERS (%s) the load swings from nothing to full and the frozen-in shapes come and go: " % label + "; ".join("%s %.3f" % h for h in hot) + " nm of wavefront; together %.2f nm, %.0f times the system allowance of %.3f" % (tot_, tot_ / HEAT_WAVEFRONT, HEAT_WAVEFRONT))
    print("\nTHICKNESS and LIGHT PATTERN (first mirror, 5.9 W)")
    for t, kind in ((0.025, "poles"), (0.05, "poles"), (0.10, "poles"), (0.05, "disc")):
        b = mirror(0.067, 0.047, 5.9, t, kind); o = mirror(0.067, 0.047, 5.9, t, kind, offset=1.0, tz=b["tz"])
        print("   %3.0f mm, %s: hottest point %.1f K above the back; %.4f nm/W at the best temperature, %.4f at 1 K off; frozen-in %.3f nm" % (t * 1e3, "two poles" if kind == "poles" else "evenly lit", b["peak"], b["mid"]["wf"], o["mid"]["wf"], b["mid"]["hot"]))
    half = (1 + NU) * 1e-9 / (math.pi * K) * 1e9; b = mirror(0.067, 0.047, 5.9)
    print("\nAGAINST THE OLD BOUND: the fifth-pass figure was %.3f nm of surface per W for glass 1 ppb/K off zero expansion everywhere, with nothing refocused." % half)
    print("   The best zero-expansion temperature moves %.2f K per W of load: a first mirror set for 5.9 W and run at 1.5 W is %.1f K off." % (b["tz"] / 5.9, b["tz"] * (1 - 1.5 / 5.9)))
    save("mirror.results.json", RES)
