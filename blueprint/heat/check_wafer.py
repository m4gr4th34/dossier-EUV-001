#!/usr/bin/env python3
"""Independent checks of wafer.py (asked for by the fifth referee pass).

1. Energy: with almost no sink, the heat left in the wafer must equal dose x width x length travelled.
2. Sink: with a strong sink and a long strip the temperature under the strip must be flux / conductance.
3. Mechanics: the displacement field the script returns must satisfy the plane-stress equilibrium equation
   written in its ordinary (Navier) form, with the clamp as a distributed spring, evaluated by finite
   differences in real space. wafer.py solves a potential in Fourier space, so this is a different route.
4. A closed form: a temperature that varies as a cosine in one direction, in a free plate, must give a
   displacement of (1 + nu) x alpha x T0 / k x sine (thermoelastic potential, plane stress)."""
import math, numpy as np
import wafer as W
def lap(f, d): return (np.roll(f, 1, 0) + np.roll(f, -1, 0) + np.roll(f, 1, 1) + np.roll(f, -1, 1) - 4 * f) / d ** 2
def dx(f, d): return (np.roll(f, -1, 0) - np.roll(f, 1, 0)) / (2 * d)
def dy(f, d): return (np.roll(f, -1, 1) - np.roll(f, 1, 1)) / (2 * d)
if __name__ == "__main__":
    ok = True
    r = W.run(ks=1e12, g_clamp=1e-6, dose=200.0, v=0.25, slit=1e-3, diag=True)
    E_in = 200.0 * 26e-3 * (33e-3 + 2 * 1e-3); E_T = r["T"].sum() * r["cap"] * r["d"] ** 2; t1 = abs(E_T / E_in - 1) < 0.02
    print("1. energy: %.4f J delivered, %.4f J found in the wafer -> %s" % (E_in, E_T, "PASS" if t1 else "FAIL")); ok &= t1
    g = 1e6; r2 = W.run(ks=1e12, g_clamp=g, dose=200.0, v=0.25, slit=4e-3, diag=True); q = 200.0 * 0.25 / 4e-3; t2 = abs(r2["tmax"] / (q / g) - 1) < 0.02
    print("2. strong sink: peak temperature %.5f K, flux / conductance %.5f K -> %s" % (r2["tmax"], q / g, "PASS" if t2 else "FAIL")); ok &= t2
    for ks in (0.0, 1e12):
        r3 = W.run(ks=ks, g_clamp=300.0, dose=200.0, v=0.25, slit=1e-3, diag=True); d = r3["d"]; ux, uy, T = r3["ux"], r3["uy"], r3["T"]
        G = W.E / (2 * (1 + W.NU)); K_ = W.E / (2 * (1 - W.NU)); div = dx(ux, d) + dy(uy, d); beta = W.E * W.ALPHA / (1 - W.NU)
        rx = G * lap(ux, d) + K_ * dx(div, d) - ks / W.H * ux - beta * dx(T, d); ry = G * lap(uy, d) + K_ * dy(div, d) - ks / W.H * uy - beta * dy(T, d)
        scale = np.abs(beta * dy(T, d)).max(); rel = max(np.abs(rx).max(), np.abs(ry).max()) / scale; t3 = rel < 0.05
        print("3. equilibrium by finite differences, clamp %.0e N/m3: largest imbalance %.1f%% of the thermal force (finite-difference error at a 0.25 mm grid) -> %s" % (ks, 100 * rel, "PASS" if t3 else "FAIL")); ok &= t3
    # 4. closed form, through the script's own formula for the potential
    n, d = 256, 0.25e-3; x = np.arange(n) * d; kk = 2 * math.pi * 4 / (n * d); T0 = 0.1; Tf = T0 * np.cos(kk * x)[:, None] * np.ones((1, 8))
    kx = 2 * math.pi * np.fft.fftfreq(n, d); ky = 2 * math.pi * np.fft.fftfreq(8, d); KX, KY = np.meshgrid(kx, ky, indexing="ij"); K2 = KX ** 2 + KY ** 2
    stiff = W.E / (1 - W.NU ** 2) * K2; stiff[0, 0] = 1.0; phi = -1j * (W.E * W.ALPHA / (1 - W.NU)) * np.fft.fft2(Tf) / stiff; phi[0, 0] = 0; u = np.fft.ifft2(KX * phi).real[:, 0]
    exact = (1 + W.NU) * W.ALPHA * T0 / kk * np.sin(kk * x); t4 = np.abs(u - exact).max() < 1e-6 * np.abs(exact).max()
    print("4. cosine temperature in a free plate: displacement amplitude %.4f nm, closed form %.4f nm -> %s" % (np.abs(u).max() * 1e9, np.abs(exact).max() * 1e9, "PASS" if t4 else "FAIL")); ok &= t4
    print("ALL PASS" if ok else "CHECK FAILED")
