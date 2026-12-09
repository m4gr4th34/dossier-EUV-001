#!/usr/bin/env python3
"""Stage 4, second pass (revised after the referee pass: the steady error is now read
from the last 100 ms of a longer run, not from just after the settling threshold, and
the 1 kHz mode is also run with a narrow notch and snap feedforward at 300 Hz).

Stage 4, second pass: the scan of servo.py with a flexible body and with the mask stage.

Two masses joined by a spring and damper: the motor pushes the first, the
position is read on the second (the worst case, 'non-collocated'). Their
resonance is the stage's first flexible mode. Controller as in servo.py (PID,
lead, low-pass; crossover a free choice) with an optional notch on the mode.
Feedforward: mass x acceleration, optionally plus the jerk and snap terms that
make the measured point (not the motor) follow the plan. Motion: acceleration
ramps shaped as sin^2 so that jerk and snap stay finite. Exact zero-order-hold
discretisation at the sample rate, one sample of actuation delay.

Errors are reported at wafer level: a mask-stage error counts one quarter
(4x reduction optics). Scope: one axis, one mode, no cable or motor-ripple
forces, mode frequency and damping are choices, not sourced values."""
import math
import numpy as np
from scipy import signal

def profile(v, amax, tj):
    """sin^2 acceleration ramps of length tj; returns a(t) and time to reach speed v."""
    ta = v / amax - tj
    def acc(t):
        if t < 0: return 0.0
        if t < tj: return amax * math.sin(0.5 * math.pi * t / tj) ** 2
        if t < tj + ta: return amax
        if t < 2 * tj + ta: return amax * math.cos(0.5 * math.pi * (t - tj - ta) / tj) ** 2
        return 0.0
    return acc, 2 * tj + ta

def run(m=20.0, split=0.5, fmode=1000.0, zeta=0.01, flexible=True, fbw=300.0, notch=True, notch_err=0.0,
        snapff=True, ff_err=1e-3, mode_err=0.0, fs=20000.0, v=0.3, amax=15.0, tj=0.005, slit=2e-3, demag=1.0,
        sens=60e-12, fdist=5e-3, seed=1, T_end=0.45, adv=1.5, nwidth=0.35):
    T = 1 / fs; wc = 2 * math.pi * fbw; wn = 2 * math.pi * fmode
    m1, m2 = m * split, m * (1 - split)
    k = wn ** 2 * m1 * m2 / m; c = 2 * zeta * wn * m1 * m2 / m
    if flexible:
        A = np.array([[0, 1, 0, 0], [-k / m1, -c / m1, k / m1, c / m1], [0, 0, 0, 1], [k / m2, c / m2, -k / m2, -c / m2]], float)
        B = np.array([[0], [1 / m1], [0], [0]], float); Cp = np.array([[0, 0, 1, 0]], float)
    else:
        A = np.array([[0, 1], [0, 0]], float); B = np.array([[0], [1 / m]], float); Cp = np.array([[1, 0]], float)
    Ad, Bd, _, _, _ = signal.cont2discrete((A, B, Cp, np.zeros((1, 1))), T, method='zoh')
    wi, wd, wt, wl, z = wc / 10, wc / 3.16, wc * 3.16, wc * 8, 0.7
    secs = [([1, wi], [1, 0]), ([1 / wd, 1], [1 / wt, 1]), ([wl * wl], [1, 2 * z * wl, wl * wl])]
    if flexible and notch:
        wz = wn * (1 + notch_err)
        secs.append(([1, 2 * zeta * wz, wz * wz], [1, 2 * nwidth * wz, wz * wz]))
    dsec = [signal.bilinear(bn, an, fs) for bn, an in secs]      # each section discretised on its own (well conditioned)
    # open loop on the unit circle: discrete plant x one-sample delay x discrete controller
    w = np.logspace(1, math.log10(0.999 * math.pi * fs), 8000); zz = np.exp(1j * w * T)
    P = np.array([(Cp @ np.linalg.solve(zi * np.eye(A.shape[0]) - Ad, Bd)).item() for zi in zz]) / zz
    Cz = np.ones_like(zz)
    for bn, an in dsec: Cz = Cz * np.polyval(bn, zz) / np.polyval(an, zz)
    Kp = 1 / abs(np.interp(wc, w, np.abs(P * Cz)))
    L = Kp * P * Cz; mag = np.abs(L)
    cross = np.where((mag[:-1] - 1) * (mag[1:] - 1) <= 0)[0]
    pm = min(abs(180 - (-math.degrees(np.angle(L[i]))) % 360) for i in cross)   # distance of the phase from -180, at every unity-gain crossing
    ms = (1 / np.abs(1 + L)).max()                                # sensitivity peak; above about 2 (6 dB) robustness is poor
    acc, t_acc = profile(v, amax, tj)
    wn_ff = wn * (1 + mode_err)
    def ff(t):
        f = m * (1 + ff_err) * acc(t)
        if flexible and snapff:                                     # F = m (a + 2 zeta/wn da/dt + 1/wn^2 d2a/dt2), valid for small zeta
            h = 2e-5; d1 = (acc(t + h) - acc(t - h)) / (2 * h); d2 = (acc(t + h) - 2 * acc(t) + acc(t - h)) / h ** 2
            f += m * (d2 / wn_ff ** 2)
        return f
    n = int(T_end * fs); rng = np.random.default_rng(seed)
    xp = np.zeros(A.shape[0]); st = [np.zeros(max(len(bn), len(an)) - 1) for bn, an in dsec]
    F_prev = 0.0; xr = vr = 0.0; err = np.zeros(n)
    for i in range(n):
        t = i * T; a = acc(t)
        e_true = xr - (Cp @ xp).item(); err[i] = e_true
        if abs(e_true) > 1e-3: return dict(stable=False, pm=pm, ms=ms)
        u = Kp * (e_true + sens * rng.standard_normal())
        for q, (bn, an) in enumerate(dsec):                       # direct form II transposed, one section after another
            bn = np.concatenate([bn, np.zeros(len(an) - len(bn))]); y = bn[0] * u + st[q][0]
            for r_ in range(len(st[q]) - 1): st[q][r_] = bn[r_ + 1] * u - an[r_ + 1] * y + st[q][r_ + 1]
            st[q][-1] = bn[-1] * u - an[-1] * y; u = y
        F = u + ff(t + adv * T)
        Fa = F_prev + fdist * rng.standard_normal(); F_prev = F
        xp = Ad @ xp + Bd.ravel() * Fa
        a_mid = acc(t + 0.5 * T); a_end = acc(t + T)              # reference: the true smooth trajectory, not a sampled one
        xr += vr * T + T * T * (a + 2 * a_mid) / 6; vr += T * (a + 4 * a_mid + a_end) / 6
    err = err / demag
    w_n = max(1, int(round(slit / v * fs)))
    cs = np.cumsum(np.insert(err, 0, 0.0)); c2 = np.cumsum(np.insert(err ** 2, 0, 0.0))
    ma = (cs[w_n:] - cs[:-w_n]) / w_n; msd = np.sqrt(np.maximum((c2[w_n:] - c2[:-w_n]) / w_n - ma ** 2, 0))
    i0 = int(t_acc * fs); share = 0.9e-9 / math.sqrt(10)
    late = np.where(np.abs(ma[i0:]) > share)[0]
    settle = (late.max() + 1) / fs if len(late) else 0.0
    j = min(i0 + int((settle + 0.002) * fs), len(ma) - 10)
    jf = len(ma) - int(0.1 * fs)                               # the last 100 ms: the floor once every transient has died
    return dict(stable=True, pm=pm, ms=ms, t_acc=t_acc, peak=np.abs(err[:i0 + 1]).max(), settle=settle,
                ma_max=np.abs(ma[j:]).max(), msd_max=msd[j:].max(), ma_floor=np.abs(ma[jf:]).max(), msd_floor=msd[jf:].max(),
                ma=ma, msd=msd, i0=i0, err=err, fs=fs)          # the series, so that a caller can read the error at a booked time

def show(name, **kw):
    r = run(**kw)
    if not r["stable"]:
        print("%-46s UNSTABLE (sensitivity peak %.1f)" % (name, r["ms"])); return r
    print("%-46s pm %3.0f deg  Ms %4.1f  peak %8.2f nm  settle %5.1f ms  floor: MA %6.3f nm  MSD %6.3f nm" % (
        name, r["pm"], r["ms"], r["peak"] * 1e9, r["settle"] * 1e3, r["ma_floor"] * 1e9, r["msd_floor"] * 1e9))
    return r

if __name__ == "__main__":
    print("WAFER STAGE: 20 kg, 0.3 m/s, 15 m/s^2, slit 2 mm; errors at wafer level; pm = phase margin, Ms = sensitivity peak")
    show("rigid, 300 Hz, feedforward 1 sample early", flexible=False, adv=1.0)
    show("rigid, 300 Hz, feedforward 1.5 samples early", flexible=False)
    show("rigid, 300 Hz, 1.5 early, mass to 0.01%", flexible=False, ff_err=1e-4)
    show("mode 1 kHz, 300 Hz loop, no notch", notch=False, snapff=False)
    show("mode 1 kHz, 300 Hz loop, wide notch", snapff=False)
    show("mode 1 kHz, 300 Hz loop, narrow notch", snapff=False, nwidth=0.1)
    show("mode 1 kHz, 300 Hz, narrow notch + snap", nwidth=0.1)
    show("mode 1 kHz, 300 Hz, narrow notch + snap, 0.01%", nwidth=0.1, ff_err=1e-4)
    show("  ... same, notch 3% off the mode", nwidth=0.1, notch_err=0.03)
    show("  ... same, notch 3% low", nwidth=0.1, notch_err=-0.03)
    show("mode 1 kHz, 200 Hz loop, wide notch", fbw=200.0, snapff=False)
    show("mode 1 kHz, 200 Hz, notch + snap feedforward", fbw=200.0)
    show("  ... notch 3% off the mode", fbw=200.0, notch_err=0.03)
    show("  ... snap term 10% off (mode 5% off)", fbw=200.0, mode_err=0.05)
    show("  ... mass known to 0.01%", fbw=200.0, ff_err=1e-4)
    show("mode 2 kHz, 300 Hz, notch + snap", fmode=2000.0)
    show("mode 2 kHz, 300 Hz, notch + snap, mass 0.01%", fmode=2000.0, ff_err=1e-4)
    show("mode 500 Hz, 100 Hz, notch + snap, mass 0.01%", fmode=500.0, fbw=100.0, ff_err=1e-4)
    print("MASK STAGE: 10 kg, 1.2 m/s, 60 m/s^2, slit 8 mm; errors divided by 4")
    mk = dict(m=10.0, v=1.2, amax=60.0, slit=8e-3, demag=4.0)
    show("rigid, 300 Hz", flexible=False, **mk)
    show("mode 1 kHz, 200 Hz, notch + snap", fbw=200.0, **mk)
    show("mode 1 kHz, 200 Hz, notch + snap, mass 0.01%", fbw=200.0, ff_err=1e-4, **mk)
    show("mode 2 kHz, 300 Hz, notch + snap, mass 0.01%", fmode=2000.0, ff_err=1e-4, **mk)
