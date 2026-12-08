#!/usr/bin/env python3
"""Stage 4: time-domain simulation of one scan of a fine positioning stage.

Rigid 20 kg mass, force actuator, position sampled 20,000 times a second with
60 pm of sensor noise, one sample of delay. Controller: PID with lead and a
second-order low-pass, tuned for a 300 Hz crossover (the worked example of
Heertjes et al. 2020), plus acceleration feedforward whose mass estimate is
wrong by a stated fraction. Motion: jerk-limited acceleration to scan speed,
then constant speed. Reports the moving average (MA, an overlay error) and the
moving standard deviation (MSD, an image blur) of the position error over the
time a point spends in the slit. Scope: no flexible modes, no cable forces,
one axis."""
import math, sys
import numpy as np
from scipy import signal

def run(ff_err=1e-3, fbw=300.0, m=20.0, fs=20000.0, v=0.3, amax=15.0, jerk=3000.0, slit=2e-3,
        sens=60e-12, fdist=5e-3, seed=1, T_end=0.20, adv=0.0):
    T = 1 / fs; wc = 2 * math.pi * fbw; s = signal.lti
    # controller C(s) = Kp (1 + wi/s) (1 + s/wd)/(1 + s/wt) * LP2
    wi, wd, wt, wl, z = wc / 10, wc / 3.16, wc * 3.16, wc * 8, 0.7
    num = np.polymul(np.polymul([1, wi], [1 / wd, 1]), [wl * wl]); den = np.polymul(np.polymul([1, 0], [1 / wt, 1]), [1, 2 * z * wl, wl * wl])
    _, H = signal.freqs(num, den, [wc]); Kp = m * wc * wc / abs(H[0])
    A, Bm, C, D = signal.tf2ss(Kp * num, den)
    Ad, Bd, Cd, Dd, _ = signal.cont2discrete((A, Bm, C, D), T, method='bilinear')
    # phase margin (with one sample of delay and zero-order hold)
    w = np.logspace(1, 4.5, 4000) * 2 * math.pi
    _, Hc = signal.freqs(Kp * num, den, w); L = Hc / (m * (1j * w) ** 2) * np.exp(-1j * w * 1.5 * T)
    k = np.argmin(abs(abs(L) - 1)); pm = 180 + math.degrees(np.angle(L[k]))
    # jerk-limited acceleration profile to speed v
    tj = amax / jerk; ta = v / amax - tj
    def acc(t):
        if t < tj: return jerk * t
        if t < tj + ta: return amax
        if t < 2 * tj + ta: return amax - jerk * (t - tj - ta)
        return 0.0
    t_acc = 2 * tj + ta
    n = int(T_end * fs); rng = np.random.default_rng(seed)
    x = vv = 0.0; xr = vr = 0.0; xc = np.zeros(A.shape[0]); F_prev = 0.0; err = np.zeros(n)
    for i in range(n):
        t = i * T; a = acc(t)
        e_true = xr - x; err[i] = e_true
        e_meas = e_true + sens * rng.standard_normal()
        u = float((Cd @ xc).item() + Dd.item() * e_meas); xc = Ad @ xc + Bd.ravel() * e_meas
        F = u + m * (1 + ff_err) * acc(t + adv * T)   # adv: feedforward sent early to cancel the actuation delay
        Fa = F_prev + fdist * rng.standard_normal(); F_prev = F          # one-sample delay, plus force noise
        x += vv * T + 0.5 * Fa / m * T * T; vv += Fa / m * T
        xr += vr * T + 0.5 * a * T * T; vr += a * T
    w_n = max(1, int(round(slit / v * fs)))
    c = np.cumsum(np.insert(err, 0, 0.0)); c2 = np.cumsum(np.insert(err ** 2, 0, 0.0))
    ma = (c[w_n:] - c[:-w_n]) / w_n; msd = np.sqrt(np.maximum((c2[w_n:] - c2[:-w_n]) / w_n - ma ** 2, 0))
    i0 = int(t_acc * fs)                                         # window start index = end of acceleration
    share = 0.9e-9 / math.sqrt(10)
    late = np.where(np.abs(ma[i0:]) > share)[0]
    settle = (late.max() + 1) / fs if len(late) else 0.0
    j = i0 + int((settle + 0.002) * fs)
    return dict(pm=pm, t_acc=t_acc, peak=abs(err[:i0 + 1]).max(), settle=settle,
                ma_rms=ma[j:].std(), ma_max=abs(ma[j:]).max(), msd_max=msd[j:].max(), kp=Kp, slit_ms=1e3 * slit / v)

if __name__ == "__main__":
    r = run()
    print("loop: 300 Hz crossover, phase margin %.0f deg, static stiffness gain %.0f N/um; slit time %.1f ms" % (r["pm"], r["kp"] / 1e6, r["slit_ms"]))
    print("case                               peak error in accel (nm)  settle to 0.28 nm MA (ms)  MA max (nm)  MSD max (nm)")
    for name, kw in [("baseline (ff 0.1% wrong)", {}), ("+ feedforward sent 1 sample early", dict(adv=1.0)), ("+ early, and ff 0.01% wrong", dict(adv=1.0, ff_err=1e-4)), ("feedforward 1% wrong", dict(ff_err=1e-2)), ("no feedforward", dict(ff_err=-1.0)),
                     ("sensor noise 10x (600 pm)", dict(sens=600e-12)), ("force noise 10x (50 mN)", dict(fdist=5e-2)),
                     ("sampling 5 kHz", dict(fs=5000.0)), ("crossover 100 Hz", dict(fbw=100.0))]:
        r = run(**kw)
        print("%-34s %18.2f %24.2f %16.3f %12.3f" % (name, r["peak"] * 1e9, r["settle"] * 1e3, r["ma_max"] * 1e9, r["msd_max"] * 1e9))
