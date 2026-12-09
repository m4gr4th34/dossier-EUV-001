#!/usr/bin/env python3
"""Independent checks of flex.py (asked for by the fifth referee pass: three overlay rows rest on it).

1. The same loop, written again a different way: the controller sections realised by scipy's tf2ss, the whole closed
   loop assembled into one state-space system and run by scipy.signal.dlsim, the reference found by fine numerical
   integration. No sensor or force noise. flex.py steps the loop by hand with its own filter code. Same model,
   different code: this checks the implementation, not the model.
2. A check that does not share the model's discretisation: for the rigid table, the phase margin of the
   continuous-time loop Kp C(s) exp(-1.5 T s) / (m s^2) at the crossover, by direct formula.
3. Superposition, which must hold for any linear loop: with no noise, the error is a fixed part plus a part
   proportional to the mass-calibration error. (A first version of this test demanded that halving the calibration
   error halve the peak; it does not, because of the fixed part. The test was wrong, not flex.py.)"""
import math, numpy as np
from scipy import signal, integrate
import flex
def rebuilt(m=20.0, split=0.5, fmode=1000.0, zeta=0.01, fbw=300.0, ff_err=3e-4, fs=20000.0, v=0.25, amax=20.0, tj=0.005, T_end=0.2, adv=1.5, nwidth=0.1):
    T = 1 / fs; wc = 2 * math.pi * fbw; wn = 2 * math.pi * fmode; m1, m2 = m * split, m * (1 - split)
    k = wn ** 2 * m1 * m2 / m; c = 2 * zeta * wn * m1 * m2 / m
    A = np.array([[0, 1, 0, 0], [-k / m1, -c / m1, k / m1, c / m1], [0, 0, 0, 1], [k / m2, c / m2, -k / m2, -c / m2]]); B = np.array([[0], [1 / m1], [0], [0]]); C = np.array([[0, 0, 1, 0.0]])
    Ad, Bd, _, _, _ = signal.cont2discrete((A, B, C, np.zeros((1, 1))), T)
    wi, wd, wt, wl = wc / 10, wc / 3.16, wc * 3.16, wc * 8
    secs = [([1, wi], [1, 0]), ([1 / wd, 1], [1 / wt, 1]), ([wl * wl], [1, 1.4 * wl, wl * wl]), ([1, 2 * zeta * wn, wn * wn], [1, 2 * nwidth * wn, wn * wn])]
    ss = [signal.tf2ss(*signal.bilinear(b, a, fs)) for b, a in secs]
    zc = np.exp(1j * wc * T); P = (C @ np.linalg.solve(zc * np.eye(4) - Ad, Bd)).item() / zc; Cz = 1.0
    for b, a in secs: bz, az = signal.bilinear(b, a, fs); Cz *= np.polyval(bz, zc) / np.polyval(az, zc)
    Kp = 1 / abs(P * Cz)
    # assemble: states = [plant(4), delayed force(1), controller sections...]; inputs = [reference, feedforward force]
    nc = [s_[0].shape[0] for s_ in ss]; N = 5 + sum(nc); Acl = np.zeros((N, N)); Bcl = np.zeros((N, 2))
    Acl[:4, :4] = Ad; Acl[:4, 4] = Bd.ravel()
    # signal through the cascade: u0 = Kp (r - C xp); y_i = Ci x_i + Di u_i; x_i' = Ai x_i + Bi u_i
    gain_x = [np.zeros(N)]; gain_r = [0.0]                         # each stage input as a linear function of (state, r)
    g = np.zeros(N); g[:4] = -Kp * C.ravel(); gx, gr = g, Kp; off = 5
    for (Ai, Bi, Ci, Di), n_ in zip(ss, nc):
        Acl[off:off + n_, off:off + n_] += Ai; Acl[off:off + n_, :] += np.outer(Bi.ravel(), gx); Bcl[off:off + n_, 0] += Bi.ravel() * gr
        g2 = Di.item() * gx; g2 = g2.copy(); g2[off:off + n_] += Ci.ravel(); gx, gr = g2, Di.item() * gr; off += n_
    Acl[4, :] = gx; Bcl[4, 0] = gr; Bcl[4, 1] = 1.0                 # the force computed now is applied one sample later
    acc, t_acc = flex.profile(v, amax, tj); n = int(T_end * fs); t = np.arange(n) * T
    tf = np.arange(n * 20 + 1) * T / 20; af = np.array([acc(x) for x in tf]); vf = integrate.cumulative_trapezoid(af, tf, initial=0); xf = integrate.cumulative_trapezoid(vf, tf, initial=0)
    r = xf[::20][:n]
    def ffv(x):
        h = 2e-5; return m * (1 + ff_err) * acc(x) + m * (acc(x + h) - 2 * acc(x) + acc(x - h)) / h ** 2 / wn ** 2
    f = np.array([ffv(x + adv * T) for x in t])
    Cout = np.zeros((1, N)); Cout[0, :4] = -C.ravel(); Dout = np.array([[1.0, 0.0]])
    _, y, _ = signal.dlsim((Acl, Bcl, Cout, Dout, T), np.stack([r, f], 1))
    return t, y.ravel(), t_acc
if __name__ == "__main__":
    ok = True
    t, e2, t_acc = rebuilt(); r1 = flex.run(v=0.25, amax=20.0, slit=1e-3, nwidth=0.1, ff_err=3e-4, sens=0.0, fdist=0.0, T_end=0.2); e1 = r1["err"][:len(e2)]
    i0 = int(t_acc * 20000); pk = np.abs(e1).max(); d_all = np.abs(e1 - e2).max(); d_late = np.abs(e1[i0 + 200:] - e2[i0 + 200:]).max()
    t1 = d_all < 0.01 * pk and d_late < 0.005e-9
    print("1. loop rebuilt as one state-space system (no noise, mass to 0.03%%): peak error %.3f nm; largest difference from flex.py %.4f nm over the whole move, %.5f nm from 10 ms after acceleration ends -> %s" % (pk * 1e9, d_all * 1e9, d_late * 1e9, "PASS" if t1 else "FAIL")); ok &= t1
    fs, fbw, m = 20000.0, 300.0, 20.0; T = 1 / fs; wc = 2 * math.pi * fbw; s = 1j * wc
    Cs = (s + wc / 10) / s * (s / (wc / 3.16) + 1) / (s / (wc * 3.16) + 1) * (wc * 8) ** 2 / (s * s + 1.4 * wc * 8 * s + (wc * 8) ** 2)
    L = Cs * np.exp(-1.5 * T * s) / (m * s * s); pm_c = 180 + math.degrees(np.angle(L / abs(L))); pm_c = (pm_c + 180) % 360 - 180
    rr = flex.run(flexible=False, v=0.25, amax=20.0, slit=1e-3, sens=0.0, fdist=0.0, T_end=0.1); t2 = abs(pm_c - rr["pm"]) < 2.0
    print("2. rigid table, phase margin at 300 Hz: %.1f degrees by the continuous-time formula, %.1f in flex.py -> %s" % (pm_c, rr["pm"], "PASS" if t2 else "FAIL")); ok &= t2
    kw = dict(flexible=False, v=0.25, amax=20.0, slit=1e-3, sens=0.0, fdist=0.0, T_end=0.15)
    a, b, c = (flex.run(ff_err=x, **kw)["err"] for x in (1e-3, 5e-4, 0.0))
    lin = np.abs((a - b) - (b - c)).max() / np.abs(a - b).max(); t3 = lin < 1e-6
    print("3. rigid table, no noise: the error is a fixed part plus a part proportional to the mass-calibration error (superposition holds to %.1e; the fixed part is %.0f%% of the error at 0.1%%) -> %s" % (lin, 100 * np.abs(c).max() / np.abs(a).max(), "PASS" if t3 else "FAIL")); ok &= t3
    print("ALL PASS" if ok else "CHECK FAILED")
