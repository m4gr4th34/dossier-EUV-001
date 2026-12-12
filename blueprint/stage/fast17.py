#!/usr/bin/env python3
"""Chapter 2, chain 10 run 3: a fast path through stage/flex.py's run(), for statistics over many noise seeds.

flex.py is NOT edited and nothing of the model is re-derived here. This module takes the SOURCE of flex.run and
 - keeps its set-up (plant, controller sections, loop gain, margins) word for word, and remembers the result for a given set of
   parameters instead of recomputing it at every call;
 - keeps everything after the sample loop word for word (the slit averages, the settling time, the returned record);
 - replaces the sample loop by fastk.c, which does the same arithmetic in the same order on series that are computed here by
   flex.py's own profile function (the reference accelerations and the feedforward force) and on the same noise draws
   (numpy's generator gives the same stream whether it is asked for 2n numbers at once or one at a time).
Force that varies with position is the one line budget/rows17.py adds (RIP['r'] = 0 gives flex.py's own line).
selftest() compares the result with flex.run, and with rows17.py's changed function, at every sample (they agree to rounding,
about a hundred-thousandth of a nanometre; the figures built on them are printed to a thousandth).
The profile is read from flex.profile at call time, as tables17.run needs for the sideways step."""
import os, sys, math, inspect, ctypes, subprocess, tempfile, hashlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import flex
RIP = dict(r=0.0, pitch=0.025)                     # the size and pitch of force that varies with position (set by the caller)
_SETUP, _SERIES = {}, {}
def _lib():
    src = open(HERE + "/fastk.c", "rb").read(); so = os.path.join(tempfile.gettempdir(), "fastk_%s.so" % hashlib.sha256(src).hexdigest()[:16])
    if not os.path.exists(so): subprocess.check_call(["gcc", "-O2", "-ffp-contract=off", "-shared", "-fPIC", HERE + "/fastk.c", "-o", so, "-lm"])
    L = ctypes.CDLL(so); D = ctypes.POINTER(ctypes.c_double); I = ctypes.POINTER(ctypes.c_int)
    L.stage_run.argtypes = [ctypes.c_int, ctypes.c_int, D, D, D, ctypes.c_double, ctypes.c_int, D, D, I, D, D, D, D, D, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, D]
    L.stage_run.restype = ctypes.c_int; return L
_L = _lib(); _D = ctypes.POINTER(ctypes.c_double)
def _p(x): return x.ctypes.data_as(_D)
def _series(v, amax, tj, n, T, adv):
    """The reference accelerations and the two parts of the feedforward, by flex.profile, at the instants flex.run uses."""
    key = (getattr(flex.profile, "__name__", "?") == "profile", v if getattr(flex.profile, "__name__", "?") == "profile" else None, amax, tj, n, T, adv)
    if key not in _SERIES:
        acc, t_acc = flex.profile(v, amax, tj); h = 2e-5
        a = np.array([acc(i * T) for i in range(n)]); am = np.array([acc(i * T + 0.5 * T) for i in range(n)]); ae = np.array([acc(i * T + T) for i in range(n)])
        af = np.array([acc(i * T + adv * T) for i in range(n)]); d2 = np.array([(acc(i * T + adv * T + h) - 2 * acc(i * T + adv * T) + acc(i * T + adv * T - h)) / h ** 2 for i in range(n)])
        _SERIES[key] = (a, am, ae, af, d2, t_acc)
    return _SERIES[key]
def _kernel(n, Ad, Bd, Cp, Kp, dsec, a, am, ae, Fff, z, sens, fdist, T, seed):
    ns = Ad.shape[0]; nsec = len(dsec); bn = np.zeros((nsec, 3)); an = np.zeros((nsec, 3)); od = np.zeros(nsec, dtype=np.int32)
    for q, (b_, a_) in enumerate(dsec):
        b_ = np.concatenate([b_, np.zeros(len(a_) - len(b_))]); od[q] = max(len(b_), len(a_)) - 1; bn[q, :len(b_)] = b_; an[q, :len(a_)] = a_
    err = np.zeros(n); Adc = np.ascontiguousarray(Ad, dtype=float); Bdc = np.ascontiguousarray(Bd.ravel(), dtype=float); Cpc = np.ascontiguousarray(Cp.ravel(), dtype=float); Fc = np.ascontiguousarray(Fff, dtype=float)
    ok = _L.stage_run(n, ns, _p(Adc), _p(Bdc), _p(Cpc), float(Kp), nsec, _p(bn), _p(an), od.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), _p(a), _p(am), _p(ae), _p(Fc), _p(z), float(sens), float(fdist), float(T),
                      float(RIP["r"]), float(RIP["pitch"]), float((seed * 0.6180339887) % 1.0), _p(err))
    return err, bool(ok)
def _build():
    src = inspect.getsource(flex.run).split("\n"); i_def = next(i for i, l in enumerate(src) if l.startswith("def run(")); i_body = next(i for i, l in enumerate(src) if l.strip().startswith("T = 1 / fs"))
    i_prof = next(i for i, l in enumerate(src) if l.strip() == "acc, t_acc = profile(v, amax, tj)"); i_post = next(i for i, l in enumerate(src) if l.strip() == "err = err / demag")
    assert i_def < i_body < i_prof < i_post and sum(1 for l in src if "rng.standard_normal()" in l) == 2
    head = "\n".join(src[i_def:i_body]).replace("def run(", "def run_fast(", 1)
    setup = "\n".join("    " + l for l in src[i_body:i_prof])
    mid = '''
    _key = (m, split, fmode, zeta, flexible, fbw, notch, notch_err, fs, nwidth)
    if _key not in _SETUP:
%s
        _SETUP[_key] = (T, wn, A, Ad, Bd, Cp, dsec, Kp, pm, ms)
    T, wn, A, Ad, Bd, Cp, dsec, Kp, pm, ms = _SETUP[_key]
    n = int(T_end * fs); a_, am_, ae_, af_, d2_, t_acc = _series(v, amax, tj, n, T, adv); wn_ff = wn * (1 + mode_err)
    Fff = m * (1 + ff_err) * af_
    if flexible and snapff: Fff = Fff + m * (d2_ / wn_ff ** 2)
    z_ = np.random.default_rng(seed).standard_normal(2 * n)
    err, ok_ = _kernel(n, Ad, Bd, Cp, Kp, dsec, a_, am_, ae_, Fff, z_, sens, fdist, T, seed)
    if not ok_: return dict(stable=False, pm=pm, ms=ms)
''' % setup
    ns = dict(vars(flex)); ns.update(_SETUP=_SETUP, _series=_series, _kernel=_kernel)
    exec(compile(head + "\n" + mid + "\n".join(src[i_post:]), "<flex.run with its sample loop in C>", "exec"), ns); return ns["run_fast"]
run = _build()
def selftest(verbose=True):
    """The fast path against flex.run (no ripple) and against rows17.py's changed function (with ripple): the largest difference at any sample, in nm."""
    sys.path.insert(0, HERE + "/../budget"); import rows17 as RW, tables17 as T17
    worst = 0.0; keep_r = dict(RIP)
    try:
        RIP["r"] = 0.0
        for kw in (dict(seed=3, v=0.37, amax=20.0, ff_err=1e-4), dict(seed=11, ff_err=-2e-4, notch_err=0.0, **dict(T17.DS.WAFER, v=0.37, amax=T17.A)), dict(seed=5, ff_err=3e-4, notch_err=0.0, **dict(T17.DS.MASK, v=4 * 0.37, amax=4 * T17.A)), dict(seed=7, sens=0.0, fdist=0.0, ff_err=1e-3, **dict(T17.DS.WAFER, v=0.37, amax=T17.A))):
            p, f = flex.run(**kw), run(**kw); worst = max(worst, 1e9 * float(np.abs(p["err"] - f["err"]).max()), 1e9 * float(np.abs(p["ma"] - f["ma"]).max())); assert p["i0"] == f["i0"] and abs(p["pm"] - f["pm"]) < 1e-12
        keep_p = flex.profile; flex.profile = lambda v, amax, tj: T17.L17.step_profile(T17.STEP, amax, tj)
        try:
            kw = dict(seed=9, ff_err=1e-4, notch_err=0.0, T_end=0.45, **dict(T17.DS.WAFER, v=0.37, amax=T17.A)); p, f = flex.run(**kw), run(**kw); worst = max(worst, 1e9 * float(np.abs(p["err"] - f["err"]).max()))
        finally: flex.profile = keep_p
        run_r, cfg = RW.make_ripple_run(); worst_r = 0.0
        for r_, seed in ((1e-4, 3), (1e-4, 17), (0.011, 5)):
            cfg["r"] = r_; RIP["r"] = r_; RIP["pitch"] = cfg["pitch"]; kw = dict(seed=seed, ff_err=1e-4, notch_err=0.0, **dict(T17.DS.WAFER, v=0.37, amax=T17.A)); p, f = run_r(**kw), run(**kw)
            worst_r = max(worst_r, 1e9 * float(np.abs(p["err"] - f["err"]).max()))
    finally: RIP.update(keep_r)
    if verbose: print("fast path against flex.run, five cases (wafer, mask, noise off, the sideways step): largest difference at any sample %.1e nm; against rows17.py's function with position-dependent force, three cases: %.1e nm (rounding carried through the loop: numpy's matrix product and the plain sum in C round differently)" % (worst, worst_r))
    return worst, worst_r
if __name__ == "__main__":
    w, wr = selftest(); sys.exit(0 if max(w, wr) < 1e-4 else 1)
