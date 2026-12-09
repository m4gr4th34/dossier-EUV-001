#!/usr/bin/env python3
"""Stage 5, second pass: a wafer field heated by the scanning slit, held by a clamp.

Thin silicon plate, temperature uniform through its 775 um. Heat: in-plane
diffusion, a sink to the clamp below, the moving slit as a source, and
optionally two cooled plates travelling either side of the slit. Mechanics:
quasi-static plane stress with thermal strain, the wafer tied to a rigid clamp
by a distributed in-plane shear stiffness (the burls). Both problems are
linear with constant coefficients, so they are solved exactly in Fourier space
on a periodic patch much larger than the field.

Output: the in-plane displacement of each point of the field averaged over the
time it sits in the slit - what overlay sees - before and after removing what
a scanner corrects per field with six linear terms.

Scope: one isolated field on a cold wafer; all of the dose absorbed; no
infrared; no through-thickness gradient or bending; clamp stiffness and
conductances are assumed ranges, not sourced values; no slip at the burls."""
import math
import numpy as np

RHO_C, K_SI, ALPHA, E, NU, H = 2329 * 713.0, 148.0, 2.6e-6, 130e9, 0.28, 775e-6

def run(ks=1e12, g_clamp=300.0, cool=0.0, dose=300.0, v=0.3, slit=2e-3, fw=26e-3, fl=33e-3,
        gp=1800.0, lp=10e-3, Lx=0.104, Ly=0.160, d=0.25e-3, order=1, diag=False):
    nx, ny = int(round(Lx / d)), int(round(Ly / d))
    x = (np.arange(nx) - nx // 2) * d; y = (np.arange(ny) - ny // 2) * d
    X, Y = np.meshgrid(x, y, indexing="ij")
    kx = 2 * math.pi * np.fft.fftfreq(nx, d); ky = 2 * math.pi * np.fft.fftfreq(ny, d)
    KX, KY = np.meshgrid(kx, ky, indexing="ij"); K2 = KX ** 2 + KY ** 2
    cap = RHO_C * H                                           # J/m2K
    lam = K_SI / RHO_C * K2 + g_clamp / cap
    dt = 0.125e-3 / v; decay = np.exp(-lam * dt); gain = (1 - decay) / lam / cap
    stiff = E / (1 - NU ** 2) * K2 + ks / H; stiff[0, 0] = 1.0
    beta = E * ALPHA / (1 - NU)
    flux = dose * v / slit                                    # W/m2 inside the slit
    tp = -cool * flux * slit / (2 * lp) / gp                  # plate temperature (K below the wafer) that removes `cool` x the dose
    inx = np.abs(X) <= fw / 2
    y0 = -fl / 2 - slit; nsteps = int(round((fl + 2 * slit) / (v * dt)))
    That = np.zeros((nx, ny), complex); T = np.zeros((nx, ny))
    ax = np.zeros((nx, ny)); ay = np.zeros((nx, ny)); cnt = np.zeros((nx, ny)); tmax = 0.0; umax_any = 0.0; shear = 0.0
    for n in range(nsteps):
        ys = y0 + v * dt * n
        # the share of each cell that the strip covers, so that the dose delivered is exact whatever the grid
        # (before the fifth referee pass this was an all-or-nothing test per cell and delivered about 3% too little)
        q = flux * np.clip((slit / 2 + d / 2 - np.abs(Y - ys)) / d, 0.0, 1.0) * np.clip((fw / 2 + d / 2 - np.abs(X)) / d, 0.0, 1.0)
        if cool:
            plates = inx & (np.abs(Y - ys) > slit / 2) & (np.abs(Y - ys) <= slit / 2 + lp)
            q = q - np.where(plates, gp * (T - tp), 0.0)
        That = decay * That + gain * np.fft.fft2(q); T = np.fft.ifft2(That).real
        phi = -1j * beta * That / stiff; phi[0, 0] = 0
        ux = np.fft.ifft2(KX * phi).real; uy = np.fft.ifft2(KY * phi).real      # u = grad of a potential: u^ = k phi
        ins = inx & (np.abs(Y - ys) <= slit / 2) & (np.abs(Y) <= fl / 2)
        ax[ins] += ux[ins]; ay[ins] += uy[ins]; cnt[ins] += 1
        tmax = max(tmax, T.max()); shear = max(shear, ks * np.hypot(ux, uy).max())
    if diag: return dict(T=T, ux=ux, uy=uy, d=d, cap=cap, ks=ks, tmax=tmax)   # final fields, for check_wafer.py
    m = cnt > 0
    ux, uy = ax[m] / cnt[m], ay[m] / cnt[m]; xs, ys_ = X[m], Y[m]
    raw = np.hypot(ux, uy)
    def resid(order):
        cols = [np.ones_like(xs)]
        for o in range(1, order + 1):
            for i in range(o + 1): cols.append((xs / fw) ** (o - i) * (ys_ / fl) ** i)
        A = np.stack(cols, 1)
        rx = ux - A @ np.linalg.lstsq(A, ux, rcond=None)[0]; ry = uy - A @ np.linalg.lstsq(A, uy, rcond=None)[0]
        comp[order] = (np.abs(rx).max(), np.abs(ry).max())        # the same residual, across the scan (x) and along it (y)
        return np.hypot(rx, ry)
    comp = {}; r1, r3 = resid(1), resid(3)
    return dict(tmax=tmax, raw_max=raw.max(), raw_x=np.abs(ux).max(), raw_y=np.abs(uy).max(), lin_x=comp[1][0], lin_y=comp[1][1],
                lin_max=r1.max(), lin_rms=math.sqrt((r1 ** 2).mean()), cub_max=r3.max(), shear=shear, tp=tp)

def show(name, **kw):
    r = run(**kw)
    print("%-44s Tmax %5.3f K  raw %6.2f nm (x %5.2f, y %5.2f)  after linear %5.2f nm (rms %5.2f)  after cubic %5.2f nm  burl shear %6.0f Pa" % (
        name, r["tmax"], r["raw_max"] * 1e9, r["raw_x"] * 1e9, r["raw_y"] * 1e9, r["lin_max"] * 1e9, r["lin_rms"] * 1e9, r["cub_max"] * 1e9, r["shear"]))
    return r

if __name__ == "__main__":
    print("One 26 x 33 mm field, 30 mJ/cm2, 0.3 m/s, slit 2 mm. Displacement averaged over the time each point is in the slit.")
    show("no clamp stiffness, no cooling", ks=0.0)
    show("clamp 1e11 N/m3, no cooling", ks=1e11)
    show("clamp 1e12 N/m3, no cooling", ks=1e12)
    show("clamp 1e13 N/m3, no cooling", ks=1e13)
    show("clamp 1e12, cooling plates matched 100%", ks=1e12, cool=1.0)
    show("clamp 1e12, cooling plates matched 90%", ks=1e12, cool=0.9)
    show("clamp 1e13, cooling plates matched 90%", ks=1e13, cool=0.9)
    show("no clamp stiffness, plates matched 90%", ks=0.0, cool=0.9)
    show("clamp 1e12, no cooling, 20 mJ/cm2", ks=1e12, dose=200.0)
    show("clamp 1e12, no cooling, patch twice as large", ks=1e12, Lx=0.208, Ly=0.320)
    print("Cooling plates of different length (same heat removed, so a shorter plate is colder):")
    for lp in (10e-3, 5e-3, 2.5e-3):
        r = show("clamp 1e12, plates %.1f mm long, %.1f K colder" % (lp * 1e3, 0), ks=1e12, cool=1.0, lp=lp)
        print("    plate temperature %.1f K below the wafer" % (-r["tp"]))
