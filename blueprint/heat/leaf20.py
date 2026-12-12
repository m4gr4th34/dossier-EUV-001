#!/usr/bin/env python3
"""Chapter 2, chain 10 run 5 (ledger H21): THE MIRROR HEATERS FOR LEAF-SHAPED POLES, and two knock-ons the eleventh referee listed.

Since chain 10 run 1 the fine lines are printed under two LEAF-shaped poles (imaging/poles20.py: every source point from which both
image-forming beams pass the pupil, out to 0.98 of its radius; a fifth of the pupil) and the contacts under four round poles of
radius 0.2236. The heat model (flood17.py, two17.py, budget15.mirrors) draws every heated zone as a ROUND spot and reads the fine
lines' placement between two round spots; light20.py re-ran only the contacts' corner zones. This script changes the SHAPES and
nothing else, and edits no model:

 - a zone's heat map is drawn here for any pupil shape by the construction flood17.unit uses for a disc (the shape laid down at 41
   points of the arc, antialiased, normalised to one watt): a disc, a leaf, or the leaf moved to mid-pupil (where the first orders
   of 34 nm lines land). The leaf is the SOURCE's leaf; the rim of 0.02 of the radius by which a first order's footprint differs
   from it is not followed;
 - mask17.measures is run from its own source text with ONE expression changed - the two regions between which the fine lines'
   placement is read - so that they can be the two leaves;
 - two17.state, budget15.mirrors / mirror_rows and light17.wavefront are then CALLED with those two functions and the zone table
   swapped in, at the ceiling (level 1.48 = 1.924 W at the wafer), heat taken away 15 mm under the surface.
The shares of a bare mirror's light that each zone takes (flood17's envelope, from the rigorous mask solver at the pole's centre)
are unchanged: for the leaf every source point has both beams in the pupil, so the thin count at the centre holds over the pole;
what the mask does for source points far off the repeat direction is not in any model on file (as in poles20.py).

PARTS
 A. the seven-zone state with leaf zones: heat carried, steadiness per zone, how well each mask's zone light must be known, trim,
    how far the heater pattern may move, the heater rows of the wavefront budget and its total.
 B. IN TIME: two17.py sized steadiness on the SETTLED response. Here a step of heat in one zone is followed in time with
    mask17.transient (the eleventh referee, finding 13: steps overshoot), and steadiness is sized on the largest response.
 C. END OF THE MIRRORS' LIFE: each reflection one part in a hundred weaker and the wafer still at the ceiling, so every mirror
    upstream sees more light and absorbs a larger share of it (the lost reflectivity taken as absorbed: the worst case).
 D. the glass off its zero-expansion temperature by up to half a kelvin (two17.state's own sweep): what a temperature drop between
    glass and coolant would cost if it were not set out.

CHECKS (printed; nothing may quote this script unless every line says PASS)
 1 own path, round spots: this script's own heat maps and reading reproduce the figures on file at the ceiling (light17.py: 38.1 W,
   2.4 mW, 0.45%, 54 mK, 23 um, wavefront 0.2368 nm) and with the corner zones enlarged (light20.py);
 2 the disc drawn here is flood17.unit's disc, cell for cell; the patched reading with round regions is mask17.measures';
 3 INDEPENDENT of the spectral solver: the temperature just under the surface at three points of a leaf's heat map (the hottest and
   two beside it) from a direct sum over the heated cells with the slab's Green's function (a point source on an insulated face,
   the far face held cold, by images);
 4 a shape both can represent: the leaf as a sum of 500-odd small discs through flood17.unit itself against the leaf drawn here
   (heat map, temperature, and the fine lines' reading of the lifted surface);
 5 the replication used for part B reproduces two17.state's settled steadiness figure; 40 modes through the thickness against 80 at
   the two shortest times (the modes above the fortieth have died away to nothing by 2 s, so the two agree to the last digit).
Run: python3 leaf20.py (about ten minutes on two cores). Writes leaf20.results.json.
SCOPE: everything in the scope notes of mirror.py, mask17.py, flood17.py and two17.py (loads from H5's bracket, upper end; the
cooled plane an isothermal plane; quadratic expansion 1.6 ppb/K2; zones independent; six mirrors in quadrature for steadiness, added
linearly for knowledge of the mask's light); the lines' zone shares are those at the pole's centre; no heater exists."""
import sys, os, math, json, hashlib, inspect, contextlib, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
for d_ in ("imaging", "budget", "light", "stage", "optics"): sys.path.insert(0, HERE + "/../" + d_)
import mirror as MH, mask17 as MK, flood17 as FL, two17 as TW, budget15 as B15, light17 as L17
def _r(p): return json.load(open(HERE + "/../" + p))
D = MK.LAM / (MK.PITCH * MK.NA); RCUT = 0.98                 # separation of the diffraction orders of 17 nm lines in pupil radii (1.588); the leaf's outer cut (poles20.leaf)
RQ = 0.2236; LEVEL = 1.48; TAUS = (2.0, 5.0, 10.0, 28.0, 60.0, 120.0, 300.0, 690.0)      # corner radius (E59); the ceiling's level (light17.py); s after a step
REFL_LOSS = 0.01; R_FRESH = 0.67                              # one part in a hundred of reflectivity a mirror (U28, read as light20.py reads it); a mirror's reflectivity in the count (G5)
_UNIT0, _MEAS0 = FL.unit, MK.measures; MODE = ["round"]
def cover(U, V, e, shape):
    """Antialiased coverage of a pupil shape. U, V in patch radii from the patch centre (V along the scan, the poles' axis); e = one grid cell in patch radii."""
    if shape[0] == "disc": return np.clip((shape[3] + e / 2 - np.hypot(U - shape[1], V - shape[2])) / e, 0, 1)
    if shape[0] == "leaf": s, ox, oy = shape[1:]; return np.minimum(np.clip((RCUT + e / 2 - np.hypot(U - ox, V - oy)) / e, 0, 1), np.clip((1.0 + e / 2 - np.hypot(U - ox, V - oy - s * D)) / e, 0, 1))
    ox, oy = shape[1:]; return 0.5 * (cover(U, V + D / 2, e, ("leaf", 1, ox, oy)) + cover(U, V - D / 2, e, ("leaf", -1, ox, oy)))      # "mid": both leaves moved to mid-pupil
def unit(hh, aa, ox, oy, r):
    """flood17.unit's construction for any shape: 1 W landing in the shape, for all field points of the arc. r is a radius (a disc at (ox, oy)) or the word 'leaf' (the leaf whose nominal place is (ox, oy), displaced with it)."""
    X, Y, dx = MK.grid(hh, aa); q = np.zeros((MK.N, MK.N)); e = dx / aa
    if isinstance(r, str): s = 1 if oy > 0.4 else (-1 if oy < -0.4 else 0); shape = ("leaf", s, ox, oy - s * MK.POLE) if s else ("mid", ox, oy)
    else: shape = ("disc", ox, oy, r)
    for p in np.radians(np.linspace(-25.7, 25.7, 41)):
        cx, cy = hh * math.sin(p), hh * math.cos(p); q += cover((X - cx) / aa, (Y - cy) / aa, e, shape)
    return q / (q.sum() * dx * dx)
def polemask(U, V, a_s, s):
    """The region of one beam patch over which a pole's light is averaged when the fine lines' placement is read: mask17's round spot, or the leaf."""
    if MODE[0] == "round": return np.hypot(U, V - s * MK.POLE * a_s) < a_s * MK.SPOT
    return (np.hypot(U, V) <= RCUT * a_s) & (np.hypot(U, V - s * D * a_s) <= a_s)
_src = inspect.getsource(MK.measures); _old = "mp = np.hypot(X - cx, Y - cy - POLE * a_s) < b; mm = np.hypot(X - cx, Y - cy + POLE * a_s) < b"
assert _src.count(_old) == 1, "mask17.measures has changed: the one expression this script replaces was not found once"
_ns = dict(vars(MK)); _ns["_POLEMASK"] = polemask; exec(_src.replace(_old, "mp = _POLEMASK(X - cx, Y - cy, a_s, 1); mm = _POLEMASK(X - cx, Y - cy, a_s, -1)").replace("def measures(", "def measures_shaped("), _ns); measures = _ns["measures_shaped"]
def zones(leaf, rq):
    z3 = {"y+": (0.0, MK.POLE, "leaf"), "y-": (0.0, -MK.POLE, "leaf"), "c": (0.0, 0.0, "leaf")} if leaf else dict(TW.Z3)
    return z3, dict(z3, **{z: (TW.Z7[z][0], TW.Z7[z][1], rq) for z in TW.Z7 if z.startswith("d")})
@contextlib.contextmanager
def shaped(leaf, rq, level=LEVEL, loads=None):
    """Swap this script's heat maps, reading and zone table into the models for the length of a call; everything is put back afterwards."""
    keep = (FL.unit, MK.measures, TW.Z3, TW.Z7, TW.DR, TW.RES_LEVEL, MODE[0], list(MH.MIRRORS)); z3, z7 = zones(leaf, rq)
    FL.unit, MK.measures, TW.Z3, TW.Z7, TW.DR, TW.RES_LEVEL, MODE[0] = unit, measures, z3, z7, rq, level, ("leaf" if leaf else "round")
    if loads: MH.MIRRORS[:] = [(n, a, h, Pl * f, Ph * f) for (n, a, h, Pl, Ph), f in zip(keep[7], loads)]
    try: yield z3, z7
    finally: FL.unit, MK.measures, TW.Z3, TW.Z7, TW.DR, TW.RES_LEVEL, MODE[0] = keep[:7]; MH.MIRRORS[:] = keep[7]
def cases_and_weights(z3, z7):
    F = _r("heat/flood17.results.json"); dip = {k: v for k, v in F["set"].items() if k.startswith("dipole") and "75%" not in k}; w3 = {z: F["useful_envelope"][z] for z in z3}
    con = {"four diagonal poles, contacts at 54 nm pitch, dense": {z: TW.CORNER for z in z7 if z.startswith("d")}, "four diagonal poles, contacts a quarter as dense": {z: TW.CORNER / 4 for z in z7 if z.startswith("d")}}
    return dict(w3, **{z: TW.CORNER for z in z7 if z.startswith("d")}), dict(dip, **con)
def figures(leaf, rq, level=LEVEL, loads=None):
    """The state as light17.mirrors_at computes it (two17.state, budget15.mirrors, mirror_rows), with the shapes swapped in."""
    with shaped(leaf, rq, level, loads):
        S, M = L17.mirrors_at(level); wf = L17.wavefront(M)
    return dict(carried_W=S["carried_W"], hottest_K=S["hottest_K"], trim_mK=S["trim_mK_min"], zone_mW=S["tightest_mW"], zone_percent=S["tightest_percent"], binds=S["binds"], tightest_mirror=S["tightest_mirror"], tightest_zone=S["tightest_zone"],
                know_linear_percent=S["linear"]["knowledge_percent"], know_quadrature_percent=S["quadrature"]["knowledge_percent"], know2=dict(wavefront=S["linear"]["know2_wf"], lines=S["linear"]["know2_lines_corr"], contacts=S["linear"]["know2_contacts_corr"]),
                heater_may_move_um=[M["position"]["across"]["tightest_um"], M["position"]["along"]["tightest_um"]], reference_wf=round(M["reference"]["wf"], 4), reference_lines=round(M["reference"]["lines"], 4), level_lines=round(M["level"]["lines"], 4),
                position_wf=round(math.hypot(M["position"]["along"]["wavefront_nm"], M["position"]["across"]["wavefront_nm"]), 4), steady=dict(wavefront=round(M["steady"]["wf"], 4), lines=round(M["steady"]["lines"], 4), cross_shape=round(M["steady"]["cross_shape"], 4)),
                wavefront=round(wf, 4), wavefront_spare=round(L17.spare(wf, L17.BU.WAVEFRONT_TARGET), 1), wavefront_room_nm=round(0.8 * L17.BU.WAVEFRONT_TARGET - wf, 4))
# ---------------------------------------------------------------------------------------------- B. in time
def _one_mirror(args):
    """A step of heat in each zone of one mirror, followed in time (leaf zones, the ceiling). Mirrors two17.state's arithmetic for one mirror; checked against it in main()."""
    idx, leaf, rq, level, modes, taus = args; name, a_mm, h_mm, Pl, Ph = MH.MIRRORS[idx]
    with shaped(leaf, rq, level) as (z3, z7):
        w, _ = cases_and_weights(z3, z7); zs = list(z7); T0 = MK.T_GLASS; MK.T_GLASS = TW.DEPTH
        try:
            hh, aa = h_mm * 1e-3, a_mm * 1e-3; dx = MK.grid(hh, aa)[2]; U = {z: unit(hh, aa, *z7[z]) for z in zs}; sol = {z: MK.solve(U[z], dx) for z in zs}; zz, dz, k = sol[zs[0]][:3]
            lift = lambda S: MH.lift(S, zz, dz, k); P = {z: level * Ph * w[z] / 0.5 for z in zs}; Th = sum(P[z] * sol[z][3] for z in zs); a_ = {z: lift(Th * sol[z][3]) for z in zs}; b_ = {z: lift(sol[z][3]) for z in zs}
            ra = [FL.resid(a_[z], hh, aa, (0, 4, 8)) for z in zs]; rb = [FL.resid(b_[z], hh, aa, (0, 4, 8)) for z in zs]; tz = float(sum(x @ y for x, y in zip(ra, rb)) / sum(y @ y for y in rb))
            trim = TW.TZ_ROW / math.sqrt(6) / measures(2e9 * MH.BETA * lift(Th), hh, aa)["wf"]; KEYS = (("wf", "wf"), ("lines", "lines"), ("cross_shape", "cross_shape"), ("lines", "contacts")); share = lambda key: TW.ALLOW[key] / math.sqrt(2) / math.sqrt(6 * len(zs))
            def sens(Tz): Wz = 2e9 * MH.BETA * (lift(Th * Tz) - (tz + trim) * lift(Tz)); m = measures(Wz, hh, aa); m.update(TW.contacts(Wz, hh, aa)); return {sk: m[sk] for _, sk in KEYS}
            out = {}
            for z in zs:
                st = sens(sol[z][3]); hist = {tau: sens(MK.transient(U[z], dx, tau, modes=modes)[4]) for tau in taus}; peak = {sk: max([st[sk]] + [hist[t][sk] for t in taus]) for sk in st}
                lim_s, bind_s = min((share(key) / max(st[sk], 1e-12), sk) for key, sk in KEYS); lim_p, bind_p = min((share(key) / max(peak[sk], 1e-12), sk) for key, sk in KEYS)
                out[z] = dict(P=P[z], settled_W=lim_s, binds_settled=bind_s, largest_W=lim_p, binds_largest=bind_p, overshoot={sk: (peak[sk] / st[sk] if st[sk] > 1e-9 else 1.0) for sk in st}, at={("%g" % t): hist[t][bind_s] / max(st[bind_s], 1e-12) for t in taus})
        finally: MK.T_GLASS = T0
    return name, out
def in_time(leaf=True, rq=RQ, level=LEVEL, modes=40, taus=TAUS, only=None):
    import multiprocessing as mp
    jobs = [(i, leaf, rq, level, modes, taus) for i in range(len(MH.MIRRORS)) if only is None or i in only]
    with mp.get_context("fork").Pool(2) as pool: res = dict(pool.map(_one_mirror, jobs, chunksize=1))
    return res
def tightest(res, key):
    best = (1e9, "", "", 0.0, "")
    for name, zs in res.items():
        for z, v in zs.items():
            pc = 100 * v[key] / v["P"]
            if pc < best[0]: best = (pc, name, z, v[key], v["binds_" + ("settled" if key == "settled_W" else "largest")])
    return dict(percent=round(best[0], 3), mirror=best[1], zone=best[2], mW=round(1e3 * best[3], 2), binds=best[4])
# ---------------------------------------------------------------------------------------------- checks 3 and 4
def green_check(idx=0):
    """Temperature just under the surface of a leaf's heat map on one mirror: the spectral solver against a direct sum with the slab's Green's function."""
    name, a_mm, h_mm, Pl, Ph = MH.MIRRORS[idx]; hh, aa = h_mm * 1e-3, a_mm * 1e-3; T0 = MK.T_GLASS; MK.T_GLASS = TW.DEPTH
    try:
        X, Y, dx = MK.grid(hh, aa); q = unit(hh, aa, 0.0, MK.POLE, "leaf"); z, dz, k, T = MK.solve(q, dx); z0 = z[0]; t = TW.DEPTH; out = []
        i0, j0 = np.unravel_index(np.argmax(T[0]), T[0].shape); pts = [(i0, j0), (i0 + int(round(0.45 * aa / dx)), j0), (i0, j0 + int(round(0.25 * aa / dx)))]; ns = np.arange(-400, 401)
        for (i, j) in pts:
            rho2 = (X - X[i, j]) ** 2 + (Y - Y[i, j]) ** 2; g = np.zeros_like(rho2)
            for n in ns: g += (-1.0) ** abs(n) / np.sqrt(rho2 + (z0 - 2 * n * t) ** 2 + 1e-300)
            # the cell that holds the point: the n = 0 term integrated over the square cell at depth z0 in place of its mid-point value (the others are smooth there)
            sub = (np.arange(40) + 0.5) / 40 * dx - dx / 2; SX, SY = np.meshgrid(sub, sub); g[i, j] += float(np.mean(1.0 / np.sqrt(SX ** 2 + SY ** 2 + z0 ** 2))) - 1.0 / z0
            out.append((float(T[0][i, j]), float((q * g).sum() * dx * dx / (2 * math.pi * MH.K))))
    finally: MK.T_GLASS = T0
    return out
def discs_check(idx=0):
    """The leaf as a sum of small discs laid down by flood17.unit itself at the leaf's source points (poles20's 81-point grid), against the leaf drawn here."""
    import poles20 as P20
    name, a_mm, h_mm, Pl, Ph = MH.MIRRORS[idx]; hh, aa = h_mm * 1e-3, a_mm * 1e-3; sx, sy, fill = P20.leaf(); sel = sx > 0; cell = 2.0 / (P20.N - 1); rd = cell / math.sqrt(math.pi); T0 = MK.T_GLASS; MK.T_GLASS = TW.DEPTH; keep = MODE[0]; MODE[0] = "leaf"
    try:
        X, Y, dx = MK.grid(hh, aa); q1 = unit(hh, aa, 0.0, MK.POLE, "leaf"); q2 = np.zeros_like(q1)
        for x_, y_ in zip(sx[sel], sy[sel]): q2 += _UNIT0(hh, aa, float(y_), float(x_), rd)                 # poles20's x is the poles' axis: the scan direction here
        q2 /= sel.sum(); s1 = MK.solve(q1, dx); s2 = MK.solve(q2, dx); l1 = MH.lift(s1[3], *s1[:3]); l2 = MH.lift(s2[3], *s2[:3]); m1, m2 = measures(1e9 * l1, hh, aa), measures(1e9 * l2, hh, aa)
        return dict(points=int(sel.sum()), fill_percent=round(100 * fill, 1), map_difference=float(np.abs(q1 - q2).sum() / np.abs(q1).sum()), hottest=[float(s1[3][0].max()), float(s2[3][0].max())], lines=[m1["lines"], m2["lines"]], wf=[m1["wf"], m2["wf"]])
    finally: MK.T_GLASS = T0; MODE[0] = keep
# ---------------------------------------------------------------------------------------------- C. end of life
def end_of_life():
    """Load factors, first to sixth mirror, with the wafer held at the ceiling: more light upstream of each weakened reflection, and a larger share absorbed."""
    r1 = R_FRESH * (1 - REFL_LOSS); n = len(MH.MIRRORS); return [(R_FRESH / r1) ** (n - i) * (1 - r1) / (1 - R_FRESH) for i in range(n)]
def build():
    t0 = time.time(); R = {}; ok = True; LT = _r("budget/light17.results.json")["mirrors"]["new"]; L20 = _r("budget/light20.results.json")["heat"]["corners_enlarged"]
    # check 2
    hh, aa = MH.MIRRORS[0][2] * 1e-3, MH.MIRRORS[0][1] * 1e-3; d1 = max(float(np.abs(unit(hh, aa, *a) - _UNIT0(hh, aa, *a)).max() / _UNIT0(hh, aa, *a).max()) for a in ((0.0, MK.POLE, MK.SPOT), (0.5, -0.5, 0.18), (0.01, 0.0, MK.SPOT)))
    X, Y, dx = MK.grid(hh, aa); rng = np.random.default_rng(3); Wt = 1e-3 * X + 2e-3 * (Y - hh) + 40.0 * (X ** 2 - 0.5 * (Y - hh) ** 2) + 3e3 * X * (Y - hh) ** 2; ma, mb = measures(Wt, hh, aa), _MEAS0(Wt, hh, aa); d2 = max(abs(ma[k_] - mb[k_]) for k_ in mb)
    t = d1 < 1e-9 and d2 < 1e-12; ok &= t; R["check_same_construction"] = dict(disc=d1, reading=d2)
    print("check 2: the disc drawn here is flood17.unit's (largest difference %.1e of the peak) and the patched reading with round regions is mask17.measures' (%.1e) -> %s" % (d1, d2, "PASS" if t else "FAIL"), flush=True)
    # check 1 and part A
    A0 = figures(False, 0.18); t = A0["carried_W"] == LT["carried_W"] and A0["zone_mW"] == LT["zone_mW"] and A0["know_linear_percent"] == LT["know_linear_percent"] and A0["trim_mK"] == LT["trim_mK"] and A0["heater_may_move_um"] == LT["heater_may_move_um"] and abs(A0["wavefront"] - LT["wavefront"]) < 5e-5; ok &= t
    print("check 1a: own path, round spots at the ceiling: %.1f W carried, zones steady to %.1f mW, zone light known to %.2f%%, trim %.0f mK, heater pattern %d um, wavefront %.4f nm (on file: %.1f, %.1f, %.2f, %.0f, %d, %.4f) -> %s   (%.0f s)"
          % (A0["carried_W"], A0["zone_mW"], A0["know_linear_percent"], A0["trim_mK"], A0["heater_may_move_um"][0], A0["wavefront"], LT["carried_W"], LT["zone_mW"], LT["know_linear_percent"], LT["trim_mK"], LT["heater_may_move_um"][0], LT["wavefront"], "PASS" if t else "FAIL", time.time() - t0), flush=True)
    A1 = figures(False, RQ); t = A1["carried_W"] == L20["carried_W"] and A1["zone_mW"] == L20["zone_mW"] and A1["know_linear_percent"] == L20["know_linear_percent"] and A1["hottest_K"] == L20["hottest_K"] and A1["know2"]["contacts"] == L20["contacts_moved_by_2_percent"]; ok &= t
    print("check 1b: with the corner zones enlarged: %.1f W, %.1f mW, %.2f%%, hottest surface %.1f K (light20.py: %.1f, %.1f, %.2f, %.1f) -> %s   (%.0f s)" % (A1["carried_W"], A1["zone_mW"], A1["know_linear_percent"], A1["hottest_K"], L20["carried_W"], L20["zone_mW"], L20["know_linear_percent"], L20["hottest_K"], "PASS" if t else "FAIL", time.time() - t0), flush=True)
    A2 = figures(True, RQ); R["round_v16"] = A0; R["round_corners_enlarged"] = A1; R["leaf"] = A2
    print("A. LEAF ZONES at the ceiling: %s   (%.0f s)" % (json.dumps(A2), time.time() - t0), flush=True)
    # check 3
    g = green_check(); worst = max(abs(a / b - 1) for a, b in g); t = worst < 0.02; ok &= t; R["green_check"] = dict(pairs=[[round(1e3 * a, 4), round(1e3 * b, 4)] for a, b in g], worst_percent=round(100 * worst, 2))
    print("check 3: temperature under a leaf on the first mirror, K per watt x 1000, spectral solver / direct sum with the slab's Green's function: %s; largest difference %.2f%% (allowed 2%%) -> %s" % ("; ".join("%.3f / %.3f" % (1e3 * a, 1e3 * b) for a, b in g), 100 * worst, "PASS" if t else "FAIL"), flush=True)
    # check 4
    dc = discs_check(); t = dc["map_difference"] < 0.08 and abs(dc["hottest"][0] / dc["hottest"][1] - 1) < 0.01 and abs(dc["lines"][0] / dc["lines"][1] - 1) < 0.01 and abs(dc["wf"][0] / dc["wf"][1] - 1) < 0.02; ok &= t; R["discs_check"] = {k_: ([float("%.6g" % x) for x in v] if isinstance(v, list) else (float("%.4g" % v) if isinstance(v, float) else v)) for k_, v in dc.items()}
    print("check 4: the leaf as %d small discs through flood17.unit against the leaf drawn here, first mirror: heat maps differ by %.1f%% of the heat (edge cells), hottest point %.4g / %.4g K per watt, fine lines' reading of the lifted surface %.4g / %.4g, sharpness %.4g / %.4g -> %s   (%.0f s)"
          % (dc["points"], 100 * dc["map_difference"], *dc["hottest"], *dc["lines"], *dc["wf"], "PASS" if t else "FAIL", time.time() - t0), flush=True)
    # part B
    tr = in_time(); st = tightest(tr, "settled_W"); pk = tightest(tr, "largest_W"); t = abs(st["mW"] / A2["zone_mW"] - 1) < 0.03 and st["mirror"] == A2["tightest_mirror"] and st["zone"] == A2["tightest_zone"]; ok &= t
    print("check 5a: the replication's settled steadiness figure is two17.state's (%.2f mW on %s, zone %s, against %.1f mW on %s, zone %s) -> %s   (%.0f s)" % (st["mW"], st["mirror"], st["zone"], A2["zone_mW"], A2["tightest_mirror"], A2["tightest_zone"], "PASS" if t else "FAIL", time.time() - t0), flush=True)
    i_t = [m[0] for m in MH.MIRRORS].index(pk["mirror"]); t80 = in_time(modes=80, taus=TAUS[:2], only=[i_t]); t40 = in_time(modes=40, taus=TAUS[:2], only=[i_t]); dm = max(abs(t80[pk["mirror"]][z]["at"][k_] / t40[pk["mirror"]][z]["at"][k_] - 1) for z in t80[pk["mirror"]] for k_ in t80[pk["mirror"]][z]["at"] if abs(t40[pk["mirror"]][z]["at"][k_]) > 1e-6); t = dm < 0.01; ok &= t
    print("check 5b: 80 modes through the thickness against 40, at 2 s and 5 s after the step, mirror %s: largest difference %.2e (allowed 1%%) -> %s   (%.0f s)" % (pk["mirror"], dm, "PASS" if t else "FAIL", time.time() - t0), flush=True)
    over = {}; names = [m[0] for m in MH.MIRRORS]
    for name in names:
        v = tr[name]; zt = min(v, key=lambda z: v[z]["largest_W"] / v[z]["P"]); over[name] = dict(zone=zt, settled_mW=round(1e3 * v[zt]["settled_W"], 2), largest_mW=round(1e3 * v[zt]["largest_W"], 2), percent=round(100 * v[zt]["largest_W"] / v[zt]["P"], 3), binds=v[zt]["binds_largest"],
                                                                                                      ratio=round(v[zt]["settled_W"] / v[zt]["largest_W"], 3), history={k_: round(x, 3) for k_, x in v[zt]["at"].items()})
    R["in_time"] = dict(settled=st, largest=pk, ratio=round(st["mW"] / pk["mW"], 3), by_mirror=over, largest_overshoot=round(max(max(z["overshoot"].values()) for v in tr.values() for z in v.values()), 3), zones=sum(len(v) for v in tr.values()), zones_tightened=sum(1 for v in tr.values() for z in v.values() if z["settled_W"] / z["largest_W"] > 1.005), largest_tightening=round(max(z["settled_W"] / z["largest_W"] for v in tr.values() for z in v.values()), 3),
                        reached={k_: [round(min(v[over[n]["zone"]]["at"][k_] for n, v in tr.items() if over[n]["binds"] == "lines"), 3), round(max(v[over[n]["zone"]]["at"][k_] for n, v in tr.items() if over[n]["binds"] == "lines"), 3)] for k_ in ("28", "120", "300")}, taus=list(TAUS), modes=40, mode_check=float("%.3g" % dm),
                        slowest_time_constant_s=round(4 * TW.DEPTH ** 2 / (math.pi ** 2 * MK.KAPPA)))
    print("B. IN TIME: settled %.2f mW (%s, %s; %s) -> sized on the largest response %.2f mW (%s, %s; %s): %.2f times tighter" % (st["mW"], st["mirror"], st["zone"], st["binds"], pk["mW"], pk["mirror"], pk["zone"], pk["binds"], st["mW"] / pk["mW"]), flush=True)
    print("   %d of %d zones are tightened when sized on the largest response (by %.2f times at most); the largest overshoot of any reading in any zone is %.2f times its settled value; share of the settled response reached after 28 / 120 / 300 s, tightest zones bound by fine lines: %s" % (R["in_time"]["zones_tightened"], R["in_time"]["zones"], R["in_time"]["largest_tightening"], R["in_time"]["largest_overshoot"], " / ".join("%.2f-%.2f" % tuple(R["in_time"]["reached"][k_]) for k_ in ("28", "120", "300"))), flush=True)
    # part C
    f = end_of_life(); E = figures(True, RQ, loads=f); R["end_of_life"] = dict(load_factors=[round(x, 4) for x in f], state=E, mask_factor=round((1 / (1 - REFL_LOSS)) ** len(MH.MIRRORS), 4), first_illuminator_mirror_factor=round((1 / (1 - REFL_LOSS)) ** 11 * (1 - R_FRESH * (1 - REFL_LOSS)) / (1 - R_FRESH), 3), first_illuminator_light_factor=round((1 / (1 - REFL_LOSS)) ** 11, 3))
    raw = [x * LEVEL / 1.2 * R["end_of_life"]["mask_factor"] for x in B15.MASK_RAW]; R["end_of_life"]["mask"] = dict(raw_nm=[round(x, 3) for x in raw], correction_percent=round(100 * (1 - 0.20 / raw[1]), 1), fresh=_r("budget/light17.results.json")["mask"])
    print("C. END OF LIFE: load factors %s; state %s; mask %s   (%.0f s)" % (R["end_of_life"]["load_factors"], json.dumps(E), R["end_of_life"]["mask"], time.time() - t0), flush=True)
    # part D: the glass off its zero-expansion temperature (what a film drop that is not set out would do)
    with shaped(True, RQ) as (z3, z7):
        w, cs = cases_and_weights(z3, z7); OFFS = (-0.5, -0.2, 0.0, 0.2, 0.5); S = TW.state(z7, w, cs, OFFS)
    R["offset"] = dict(static_nm_per_K=S["tz_nm_per_K"], zone_mW={("%+.1f" % d): S["sweep"]["%+.1f" % d]["tightest_mW"] for d in OFFS}, at_trim_mW=S["tightest_mW"], trim_mK=S["trim_mK_min"])
    print("D. THE GLASS OFF ITS ZERO-EXPANSION TEMPERATURE: %.3f nm of wavefront per kelvin (six mirrors, a fixed shape); zones steady to %s mW with the glass %s K off" % (S["tz_nm_per_K"], " / ".join("%.1f" % R["offset"]["zone_mW"]["%+.1f" % d] for d in OFFS), " / ".join("%+.1f" % d for d in OFFS)), flush=True)
    R["geometry"] = dict(order_separation=round(D, 4), outer_cut=RCUT, corner_radius=RQ, level=LEVEL, depth_mm=1e3 * TW.DEPTH); R["validation_ok"] = bool(ok); return R
if __name__ == "__main__":
    R = build(); R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest(); json.dump(R, open(HERE + '/leaf20.results.json', 'w'), indent=1, sort_keys=True)
    print("\nvalidation: %s" % ("ALL PASS" if R["validation_ok"] else "FAIL")); sys.exit(0 if R["validation_ok"] else 1)
