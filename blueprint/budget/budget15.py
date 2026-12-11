#!/usr/bin/env python3
"""Chapter 2, chain 8 run 4 (ledger E48, H18, G24): THE REST OF THE OVERLAY BUDGET, AND THE BUDGET OF RECORD FOR VERSION 1.5.

After runs 2 and 3 the tables between two layers were small and the budget by cause was carried by three groups nobody had
looked into: exposure heat (0.51 nm, three rows added whole), frame temperature (0.40) and mask seating (0.29), each counted
as the square root of two between two layers. The ninth referee asked (findings 6, 8, 10, 11, 13, 14) whether that counting is
right. This script answers row by row, and it can come out worse as well as better.

THE QUESTION PUT TO EVERY ROW: what does it add to the DIFFERENCE between two layers printed alike, on one machine and one
wafer table, days apart? Four answers are possible, and each row gets the one its physics gives:
   noise      a new value at every exposure, three standard deviations r           -> the layers differ by sqrt(2) r
   bound      a slow state held inside +-r, unrelated in the two layers            -> they can differ by 2 r (the referee's point)
   one-sided  an error of one sign that grows from 0 to r with a state (mask warm) -> they differ by at most r
   repeats    the same in both layers under the rule (same table, layout, mask, dose) -> 0, and counted whole when layers are unlike
Rows that share a cause are added linearly; causes are added in quadrature. A part of a row is taken to repeat ONLY where a
model on file shows the pattern is fixed; allowances with no model stay whole.

WHAT IS COMPUTED HERE, each against an answer it was not built from:
 A. WAFER HEAT (heat/wafer.py, the field after the per-field linear correction, at 0.30 m/s): the pattern left with the plates
    matched; what one percent of mismatch adds; what a 0.5% step of light adds with the plates left as they were (direct run
    against the superposition); what a different clamp stiffness adds. Check: a run 10% short equals matched + 0.1 x (uncooled
    - matched) point by point.
 B. MIRROR HEAT for the heaters the design now has (seven zones a mirror, heat removed 15 mm down; heat/two17.py's functions):
    what zone steadiness leaves along and ACROSS the scan (the cross-scan rows on file were version 1.2's heater, finding 10);
    a 0.5% step of the light the heaters do not follow, with its signs; all heaters wrong together by one fraction (a shared
    reference); the heater pattern displaced on the mirror; the cooled plane off by 10 mK. Check: reproduces two17.py's tightest
    zone; the signed light step is no larger than two17.py's unsigned bound.
 C. WHAT THE THREE HEAT ROWS SHARE: the light level and the coolant, each computed through the three models.
 D. ISOLATION (finding 14): the carrier resonance the vibration row needs over isolator Q 3-10, for the sixth mirror alone and
    for six carriers (budget/layer17.py's sum).
 E. ROWS THAT WERE MISSING (finding 13): errors fixed to one wafer table, the tables' reaction forces, coolant flow in the
    mirrors, the per-wafer reading applied as a correction. Estimates with their assumptions, or allowances named as such.
 F. THE BUDGET: every row typed as above, along and across the scan, for identical layers (against 1.4 nm, U9), for unlike
    layers (the figure the pair on the finished wafer is built on, U10), and for the other wafer table (2.0 nm). A Monte Carlo
    draw of every row from its own distribution checks that the quadrature total is not optimistic.
Changes no booked row: budget/overlay17.py stays as version 1.4's record. Writes budget15.results.json.
BLUEPRINT.md carries the tables between BUDGET15 BEGIN / END and CASES15 BEGIN / END. Run: python3 budget15.py (about a minute)."""
import sys, os, math, json, hashlib, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
for p in ("", "/../light", "/../stage", "/../heat", "/../throughput", "/../imaging"): sys.path.insert(0, HERE + p)
import overlay17 as OV, usecase17 as UC, grouping17 as GP, layer17 as L17, missing17 as MS, require17 as RQ, product17 as PR
import wafer as W, plates17 as PL, mirror as MH, mask17 as MK, flood17 as FL, two17 as TW
def _r(p): return json.load(open(HERE + "/../" + p))
def spare(v, t): return 100.0 * (t - v) / t
R2 = math.sqrt(2)
# ---- inputs that are allowances or requirements already on file
LIGHT = 0.005            # the dose budget (E15): the light an exposure delivers is known to 0.5%
MISMATCH = _r("budget/point17.results.json")["wafer"]["reserve"]["match_for_row_percent"]   # % : heat removal by the cooling plates matched within this at the reserve (E33)
STIFF = 0.20             # the clamp's hold on the wafer may differ by a fifth between two loads (ALLOWANCE, no source)
KNOW = 0.69              # % : each mask's light known zone by zone, six mirrors added linearly (H17)
REF = 0.005              # all heater powers wrong together by this fraction between two layers (ALLOWANCE: a shared power reference)
COOLANT_K = 0.010        # K : coolant supply the same within this between two layers (ALLOWANCE)
MASK_RAW = (0.198, 0.693)  # nm : the mask's uncorrected heating at the reserve (H15, missing17.py)
READ = math.hypot(0.04, 0.02)   # nm : the per-wafer reading of the fine lines' offset (0.04) with the table's share (0.02), BT-28
# rows newly given an allowance in this run (none has a design or a source)
A_WAFER_NOREPEAT, A_HEATER_POS, A_REACTION, A_COOLANT, A_CLAMP_MAP, A_TABLE_MIRROR = 0.03, 0.03, 0.03, 0.03, 0.20, 0.10
# G24: the image is re-zeroed at every wafer. IN_WAFER: the share of a per-lot bound a slow state may cover inside one wafer (ALLOWANCE; pure proportion of time would be 0.04)
IN_WAFER, A_PLATE_MARK, PLATE_MM, PLATE_PPB, PLATE_MK, READ_PLATE_S = 0.20, 0.05, 20.0, 20.0, 10.0, 0.10
# ------------------------------------------------------------------------------------------------ A. wafer heat
class _LA:
    def __init__(s): s.calls = []
    def lstsq(s, A, b, rcond=None): s.calls.append((A.copy(), b.copy())); return np.linalg.lstsq(A, b, rcond=rcond)
class _NP:
    """numpy, with the least-squares calls of wafer.run recorded, so that the field itself (not only its largest value) can be read without changing wafer.py"""
    def __init__(s): s.linalg = _LA()
    def __getattr__(s, k): return getattr(np, k)
def field(**kw):
    keep = W.np; W.np = p = _NP()
    try: r = W.run(**kw)
    finally: W.np = keep
    A, ux = p.linalg.calls[0]; _, uy = p.linalg.calls[1]; res = lambda u: 1e9 * (u - A @ np.linalg.lstsq(A, u, rcond=None)[0])
    return r, res(ux), res(uy)                       # after the per-field linear correction: across the scan, along it (nm)
def wafer_heat():
    b = dict(ks=1e12, dose=200.0, v=0.30, slit=1e-3, lp=2.5e-3, gp=PL.h_gap(400.0)); mx = lambda a: float(np.abs(a).max())
    r1, x1, y1 = field(cool=1.0, **b); r0, x0, y0 = field(cool=0.0, **b); r9, x9, y9 = field(cool=0.9, **b); r95 = W.run(cool=0.95, **b)
    rd, xd, yd = field(cool=1 / (1 + LIGHT), **dict(b, dose=200.0 * (1 + LIGHT))); rk, xk, yk = field(cool=1.0, **dict(b, ks=1e12 * (1 + STIFF)))
    m = MISMATCH / 100.0
    return dict(matched=[mx(y1), mx(x1)], matched_largest=1e9 * r1["lin_max"], short5_largest=1e9 * r95["lin_max"], uncooled=[mx(y0), mx(x0)], per_percent=[mx(y0 - y1) / 100, mx(x0 - x1) / 100],
                superposition_error=max(mx(y9 - (y1 + 0.1 * (y0 - y1))), mx(x9 - (x1 + 0.1 * (x0 - x1)))), light_direct=[mx(yd - y1), mx(xd - x1)], light_predicted=[LIGHT * mx(y0), LIGHT * mx(x0)],
                stiffness=[mx(yk - y1), mx(xk - x1)], one_exposure=[mx(y1 + m * (y0 - y1)), mx(x1 + m * (x0 - x1))], mismatch=[m * mx(y0 - y1), m * mx(x0 - x1)], burl_shear_Pa=float(r1["shear"]))
# ------------------------------------------------------------------------------------------------ B. mirror heat
LINES = "dipole, 17 nm lines, 50% clear"; KEYS = ("wf", "lines", "lines_corr", "coarse_scan", "cross_shape", "cross_scale", "contacts")
def mirrors(shift=0.01):
    F = _r("heat/flood17.results.json"); dip = F["set"][LINES]; w7 = dict({z: F["useful_envelope"][z] for z in TW.Z3}, **{z: TW.CORNER for z in TW.Z7 if z.startswith("d")}); zs = list(TW.Z7); out = []
    T0 = MK.T_GLASS; MK.T_GLASS = TW.DEPTH
    try:
        for name, a_mm, h_mm, Pl, Ph in MH.MIRRORS:
            hh, aa = h_mm * 1e-3, a_mm * 1e-3; dx = MK.grid(hh, aa)[2]; sol = {z: MK.solve(FL.unit(hh, aa, *TW.Z7[z]), dx) for z in zs}; zz, dz, k = sol[zs[0]][:3]
            lift = lambda S: MH.lift(S, zz, dz, k); P = {z: TW.RES_LEVEL * Ph * w7[z] / 0.5 for z in zs}; Th = sum(P[z] * sol[z][3] for z in zs); a_ = {z: lift(Th * sol[z][3]) for z in zs}; b_ = {z: lift(sol[z][3]) for z in zs}
            ra = [FL.resid(a_[z], hh, aa, (0, 4, 8)) for z in zs]; rb = [FL.resid(b_[z], hh, aa, (0, 4, 8)) for z in zs]; tz = float(sum(x @ y for x, y in zip(ra, rb)) / sum(y @ y for y in rb))
            trim = TW.TZ_ROW / math.sqrt(6) / MK.measures(2e9 * MH.BETA * lift(Th), hh, aa)["wf"]
            def meas(Wm): m = MK.measures(Wm, hh, aa); m.update(TW.contacts(Wm, hh, aa)); return m
            Wz = {z: 2e9 * MH.BETA * (a_[z] - (tz + trim) * b_[z]) for z in zs}; Pe = {z: TW.RES_LEVEL * Ph * dip.get(z, 0.0) / 0.5 for z in zs}; Pheat = {z: P[z] - Pe[z] for z in zs}
            def moved(ox, oy):                                 # the heaters' whole pattern displaced by (ox, oy) patch radii against the light
                dT = sum(Pheat[z] * (MK.solve(FL.unit(hh, aa, TW.Z7[z][0] + ox, TW.Z7[z][1] + oy, TW.Z7[z][2]), dx)[3] - sol[z][3]) for z in zs)
                return meas(2e9 * MH.BETA * (lift(Th * dT) - (tz + trim) * lift(dT)))
            out.append(dict(name=name, a_mm=a_mm, P=P, Pe=Pe, sens={z: meas(Wz[z]) for z in zs}, level=meas(sum(Pe[z] * Wz[z] for z in zs)), heater=meas(sum(Pheat[z] * Wz[z] for z in zs)),
                            per_K=meas(2e9 * MH.BETA * lift(Th)), moved_along=moved(0.0, shift), moved_across=moved(shift, 0.0), shift=shift))
    finally: MK.T_GLASS = T0
    return out
def _um(v): return "no limit" if v >= 20000 else "%d" % v
def mirror_rows(S):
    A = TW.ALLOW; n = len(S[0]["P"]); lim = []
    for m in S:
        for z in m["P"]:
            l, sk = min((A[k] / R2 / math.sqrt(6 * n) / max(m["sens"][z][s], 1e-12), s) for k, s in (("wf", "wf"), ("lines", "lines"), ("cross_shape", "cross_shape"), ("lines", "contacts")))
            lim.append((l, m["name"], z, sk, 100 * l / m["P"][z]))
    tight = min(lim, key=lambda x: x[4]); o = dict(tightest=dict(mW=1e3 * tight[0], percent=tight[4], mirror=tight[1], zone=tight[2], binds=tight[3]), steady={}, level={}, level_quadrature={}, reference={}, per_K={}, position={}, knowledge_across=0.0)
    for key in KEYS:
        i = 0; s2 = 0.0
        for m in S:
            for z in m["P"]: s2 += (lim[i][0] * m["sens"][z][key]) ** 2; i += 1
        o["steady"][key] = math.sqrt(s2); o["level"][key] = LIGHT * sum(m["level"][key] for m in S); o["level_quadrature"][key] = LIGHT * math.sqrt(sum(m["level"][key] ** 2 for m in S))
        o["reference"][key] = REF * sum(m["heater"][key] for m in S); o["per_K"][key] = COOLANT_K * sum(m["per_K"][key] for m in S)
    # each mask's light known to KNOW % zone by zone, the same error on all six mirrors (added linearly), zones in quadrature: across the scan, the shape left when scale is removed
    o["knowledge_across"] = math.sqrt(sum(sum(KNOW / 100 * m["Pe"][z] * m["sens"][z]["cross_shape"] for m in S) ** 2 for z in S[0]["P"]))
    # the heater pattern displaced: how far it may move on each mirror (six mirrors independent) for the allowance, and what binds
    for tag, key, k2 in (("along", "lines", "moved_along"), ("across", "cross_shape", "moved_across")):
        per = [m[k2][key] / m["shift"] for m in S]; mm = [A_HEATER_POS / math.sqrt(6) / max(p_, 1e-12) * m["a_mm"] * 1e3 for p_, m in zip(per, S)]     # micrometres on the mirror
        o["position"][tag] = dict(nm_per_patch_radius=[round(p_, 3) for p_ in per], may_move_um=[int(min(round(x), 99999)) for x in mm], tightest_um=round(min(mm)), wavefront_nm=round(math.sqrt(sum((min(mm) * 1e-3 / m["a_mm"] * m[k2]["wf"] / m["shift"]) ** 2 for m in S)), 4))
    return o
# ------------------------------------------------------------------------------------------------ D, E. isolation and the missing rows
def isolation():
    V = _r("budget/layer17.results.json")["vibration"]; g1 = V["gain_design"]; g6 = V["gains"]["all six tilted independently over 0.3 m"]["gain"]; out = {}
    for tag, g in (("sixth mirror alone", g1), ("six carriers", g6)):
        out[tag] = dict(gain=g, passive={("Q %d" % Q): round(L17.resonance_for(1.5, gain=g, fmin=0.25, Q=float(Q))) for Q in (3, 5, 10)}, active=round(L17.resonance_for(1.5, gain=g, fmin=0.25, active=True)),
                        corner_for_1000Hz_Q10=round(L17.corner_for(1000.0, gain=g, fmin=0.25, Q=10.0) or 0.0, 2))
    return out
def reaction(fn=1000.0):
    """Order of magnitude: what the tables' reaction forces leave at the image through the isolation. ASSUMED: 1% of each table's force is not taken by its balance mass; a base of 5,000 kg; one isolator and one carrier resonance."""
    F = 0.01 * (20.0 * 20.0 + 10.0 * 80.0); a_base = F / 5000.0; f = 1.0 / (2 * (0.30 / 20.0 + 0.005)); g = _r("budget/layer17.results.json")["vibration"]["gain_design"]; o = {}
    for Q in (3.0, 10.0):
        r = f / 1.5; T = math.sqrt((1 + (r / Q) ** 2) / ((1 - r * r) ** 2 + (r / Q) ** 2)); o["Q %d" % Q] = 1e9 * g * T * a_base / (2 * math.pi * fn) ** 2
    return dict(force_N=F, base_acceleration=a_base, pulse_Hz=f, image_nm=o, carrier_Hz=fn)
def coolant(fn=1000.0, d=5e-3, L=1.0, mass=20.0):
    """Order of magnitude: water shaking the first mirror. Wall-pressure fluctuation of turbulent pipe flow taken as 3 x the wall shear (Blasius friction), incoherent over patches one diameter long. ASSUMED: channel length under the light 1 m, mirror 20 kg."""
    Q = MS_FLOW / 60000.0; nu, rho = 1.0e-6, 1000.0; g = _r("budget/layer17.results.json")["vibration"]["image_per_nm_sideways"]; out = {}
    for n in (1, 2, 4, 8, 16):
        v = Q / (n * math.pi * d * d / 4); Re = v * d / nu
        if Re < 2300: out[str(n)] = dict(speed=round(v, 2), Re=round(Re), turbulent=False, image_nm=0.0); continue
        tau = 0.316 * Re ** -0.25 / 8 * rho * v * v; Fr = 3 * tau * d * d * math.sqrt(n * L / d); x = 1e9 * Fr / (mass * (2 * math.pi * fn) ** 2)
        out[str(n)] = dict(speed=round(v, 2), Re=round(Re), turbulent=True, wall_shear_Pa=round(tau, 1), force_mN=round(1e3 * Fr, 2), image_nm=round(3 * x * max(g), 3), image_nm_first_mirror=round(3 * x * g[0], 4))
    return dict(flow_l_min=MS_FLOW, channels=out, laminar_from=min(int(n) for n, c in out.items() if not c["turbulent"]))
MS_FLOW = _r("budget/missing17.results.json")["cooling"]["flow_Lmin_for_half_trim"]
# ------------------------------------------------------------------------------------------------ F. the budget
HEAT_CAUSES = ("light level", "cooling plates", "wafer pattern", "heater zones", "scale between measurements", "heater reference", "heater position", "mask's light known", "mask model")
FACTOR = {"noise": R2, "bound": 2.0, "one-sided": 1.0, "repeats": 0.0}
SAY = {"noise": "new at every exposure: x 1.41", "bound": "a state held inside a bound, unrelated in the two layers: x 2", "one-sided": "one sign, grows with the mask's warmth: x 1",
       "repeats": "the same in both layers under the rule: 0", "two": "simulated as the difference between two layers"}
def rows(Wh, M, unlike=False, per_wafer=True, share=None):
    """(cause, row, kind, one exposure [along, across], source, basis). kind 'two': the figure is already the difference between two layers."""
    T = _r("budget/tables17.results.json")["group"]; ro = dict((r[0], r[1]) for r in OV.ROWS); cr = dict((r[0], r[1]) for r in OV.CROSS_ROWS); third = 1 / math.sqrt(3)
    md, mdx = ro["mirror drift between calibrations"], cr["mirror drift between calibrations"]; st = M["steady"]
    scale_row = math.hypot(OV.SCALE_SENSOR, st["cross_scale"]); f = (IN_WAFER if share is None else share) if per_wafer else 1.0
    when = ("inside one wafer: %s of the bound it has over a lot" % ("a fifth" if f == IN_WAFER else "%.0f%%" % (100 * f))) if per_wafer else "between calibrations, once a lot"
    L = [("the scan", "the two tables, gain re-identified before each lot, 100 ppm of drift inside it", "two", [T["along_drift"], T["across"]], "SIMULATED", "E46"),
         ("light level", "wafer: a 0.5% step of light with the plates left as they were", "noise", list(Wh["light_direct"]), "COMPUTED", "E48"),
         ("light level", "mask: the same step on the mask's uncorrected heating", "noise", [LIGHT * MASK_RAW[1]] * 2, "COMPUTED", "H15, E48"),
         ("light level", "mirrors: the same step, not followed by the heaters", "noise", [M["level"]["lines"], M["level"]["cross_shape"]], "COMPUTED", "H18"),
         ("cooling plates", "heat removal by the plates off by up to %.1f%%" % MISMATCH, "bound", list(Wh["mismatch"]), "COMPUTED", "E33, E48"),
         ("heater zones", "zone steadiness, each of the 42 zones at its own limit", "noise", [st["lines"], st["cross_shape"]], "COMPUTED", "H17, H18"),
         ("scale between measurements", "scale across the scan between the per-wafer measurements (sensor 0.035 nm; the whole settled response to zone steadiness)", "noise", [0.0, scale_row], "COMPUTED", "H18"),
         ("heater reference", "all heater powers wrong together by %.1f%% (a shared reference)" % (100 * REF), "bound", [M["reference"]["lines"], M["reference"]["cross_shape"]], "COMPUTED", "H18"),
         ("heater position", "the heater pattern displaced on the mirrors", "bound", [A_HEATER_POS] * 2, "ALLOWANCE", "H18"),
         ("per-wafer reading", "the per-wafer reading of the image through the optics, applied as a correction", "noise", [READ, 0.05], "ALLOWANCE", "H17, E43"),
         ("focus", "focus error sliding 17 nm lines", "noise", [ro["focus error sliding 17 nm lines"], 0.0], "COMPUTED", "E13, E14"),
         ("focus", "unequal poles times focus error", "noise", [ro["unequal poles times focus error"], 0.0], "COMPUTED", "E22"),
         ("frame temperature", "mirror mounts moving on the frame (a third of the mirror-drift row), " + when, "bound", [f * md * third, f * mdx * third], "ALLOWANCE", "D8, G8, G24"),
         ("frame temperature", "frame drift, " + when, "bound", [f * 0.10, f * 0.10], "ALLOWANCE", "B3, G6, G24"),
         ("frame temperature", "alignment sensor to image (hand-over), " + when, "bound", [f * 0.10, f * 0.10], "ALLOWANCE", "E35, E40, G24"),
         ("mirror sensors", "the mirrors' position sensors (a third of the mirror-drift row)", "noise", [md * third, mdx * third], "ALLOWANCE", "D8, G8"),
         ("mirror servo", "what the mirrors' servo leaves (a third of the mirror-drift row)", "noise", [md * third, mdx * third], "ALLOWANCE", "D8, G8"),
         ("mask seating", "mask height, 11 nm at the mask", "bound", [ro["mask height, 11 nm at the mask"], cr["mask height, 11 nm at the mask"]], "ALLOWANCE", "G2, E29"),
         ("mask seating", "mask clamping, load to load", "noise", [0.10, 0.10], "ALLOWANCE", "E35"),
         ("wafer alignment", "alignment sensor and mark quality", "noise", [0.20, 0.20], "ALLOWANCE", "G2"),
         ("wafer clamp", "what does not repeat of the wafer's seating on its burls", "noise", [0.20, 0.20], "ALLOWANCE", "E9"),
         ("mask alignment", "the mask alignment sensor", "noise", [0.10, 0.10], "ALLOWANCE", "E9"),
         ("floor", "floor vibration reaching the mirrors and frame", "noise", [0.08, 0.08], "ALLOWANCE", "G10, G17"),
         ("table forces", "the tables' reaction forces reaching the mirror carriers", "noise", [A_REACTION] * 2, "ALLOWANCE", "E48"),
         ("coolant flow", "water flow shaking the mirrors", "noise", [A_COOLANT] * 2, "ALLOWANCE", "E48")]
    if per_wafer:
        L += [("plate reading", "the alignment sensor reading the plate's own mark at every wafer", "noise", [A_PLATE_MARK] * 2, "ALLOWANCE", "G24"),
              ("plate", "the plate between its image gratings and its mark (%.0f mm at %.0f ppb/K, %.0f mK)" % (PLATE_MM, PLATE_PPB, PLATE_MK), "bound", [PLATE_MM * 1e-3 * PLATE_PPB * 1e-9 * PLATE_MK * 1e-3 * 1e9] * 2, "COMPUTED", "G24")]
    if not unlike:
        L += [("wafer pattern", "the heating pattern left with the plates matched", "repeats", list(Wh["matched"]), "SIMULATED", "E5, E20, E48"),
              ("wafer pattern", "what does not repeat of that pattern (the wafer's hold on the burls)", "noise", [A_WAFER_NOREPEAT] * 2, "ALLOWANCE", "E48"),
              ("mask's light known", "each mask's light known zone by zone to %.2f%%" % KNOW, "repeats", [KNOW / 2.0 * _r("heat/two17.results.json")["seven_zones"]["linear"]["know2_lines_corr"], M["knowledge_across"]], "COMPUTED", "H17"),
              ("mask model", "what the mask's temperature model leaves (%d%% of its heating taken out)" % _r("budget/missing17.results.json")["mask"]["reserve"]["correction_needed_percent"], "one-sided", [0.20, 0.20], "ALLOWANCE", "H6, H15")]
    else:                                                # two different masks, two doses: nothing of the heat repeats, and each mask's model error has its own sign
        L += [("wafer pattern", "the heating pattern left with the plates matched (two doses: it does not cancel)", "noise", list(Wh["one_exposure"]), "SIMULATED", "E5, E20, E48"),
              ("mask's light known", "each mask's light known zone by zone to %.2f%% (two masks)" % KNOW, "noise", [KNOW / 2.0 * _r("heat/two17.results.json")["seven_zones"]["linear"]["know2_lines_corr"], M["knowledge_across"]], "COMPUTED", "H17"),
              ("mask model", "what the mask's temperature model leaves (two masks, each with its own error)", "bound", [0.20, 0.20], "ALLOWANCE", "H6, H15")]
    return L
def two_layers(r, i): return r[3][i] if r[2] == "two" else FACTOR[r[2]] * r[3][i]
def causes(L, i):
    c = {}
    for r in L: c[r[0]] = c.get(r[0], 0.0) + two_layers(r, i)        # rows of one cause add linearly
    return c
def total(L, i, swap=None):
    c = causes(L, i)
    if swap: c.update(swap)
    return math.sqrt(sum(v * v for v in c.values()))
def monte_carlo(L, i, n=1000000, seed=5, dist="uniform", each_alone=False):
    """Every row drawn from its own distribution for two layers; rows of one cause share one draw per layer (they move together).
    noise: Gaussian, three standard deviations = the row. bound: a state inside +-row, spread evenly ('uniform'), cycling between its
    limits ('arcsine') or sitting at a limit ('two-point'). one-sided: one sign for both layers, size from 0 to the row.
    Returns the size that 99.73% of the differences between the two layers stay inside."""
    from scipy.special import ndtr
    rng = np.random.default_rng(seed); d = np.zeros(n); drv = {}
    def spread(z):                                    # a standard normal draw turned into a state between -1 and 1
        u = 2 * ndtr(z) - 1
        return u if dist == "uniform" else (np.sin(0.5 * math.pi * u) if dist == "arcsine" else np.sign(z))
    for k, r in enumerate(L):
        key = (r[0] + str(k)) if each_alone else r[0]
        if key not in drv: drv[key] = (rng.standard_normal(n), rng.standard_normal(n), rng.choice([-1.0, 1.0], n))
        za, zb, sg = drv[key]; kind = "noise" if each_alone else r[2]
        if kind == "noise": d += r[3][i] * (za - zb) / 3
        elif kind == "bound": d += r[3][i] * (spread(za) - spread(zb))
        elif kind == "one-sided": d += r[3][i] * sg * 0.5 * (spread(za) - spread(zb))
        elif kind == "two": d += r[3][i] * za / 3
    return float(np.percentile(np.abs(d), 99.73))
PROP = 3600 / 130.0 / (60 * _r("budget/frame17.results.json")["lot_min"])       # one wafer's time over a lot's: 0.04
def booked(i):
    """The earlier convention with the run-2 tables: every row whole, five groups by cause added linearly, sqrt(2) between layers."""
    T = _r("budget/tables17.results.json")["changing"]; return T["along_drift"] if i == 0 else T["across"]
def variant(L, name, lin=None, Wh=None):
    """The row list with one judgement refused."""
    hc = HEAT_CAUSES; keep = [r for r in L if r[0] not in hc]; md, mdx = L_MD
    if name == "heat_rows_whole_and_added": return keep + [("heat, as booked", "the three heat rows whole and added", "noise", list(lin), "", "")]
    if name == "heat_rows_whole_independent": return keep + [("wafer heat whole", "", "noise", [0.20, 0.07], "", ""), ("mirror heat whole", "", "noise", [0.11, math.hypot(0.21, 0.09)], "", ""), ("mask heat whole", "", "noise", [0.20, 0.20], "", "")]
    if name == "wafer_pattern_not_cancelled": return [(r[0] + (" fixed" if r[2] == "repeats" else ""), r[1], "noise", r[3], r[4], r[5]) if (r[0] == "wafer pattern" and r[2] == "repeats") else r for r in L]
    if name == "mask_model_error_two_sided": return [(r[0], r[1], "bound", r[3], r[4], r[5]) if r[0] == "mask model" else r for r in L]
    if name == "sensors_and_servo_as_bounds": return [(r[0], r[1], "bound", r[3], r[4], r[5]) if r[0] in ("mirror sensors", "mirror servo") else r for r in L]
    if name == "bounds_counted_as_noise": return [(r[0], r[1], "noise", r[3], r[4], r[5]) if (r[0] in ("frame temperature", "mask seating") and r[2] == "bound") else r for r in L]
    raise KeyError(name)
L_MD = (dict((r[0], r[1]) for r in OV.ROWS)["mirror drift between calibrations"], dict((r[0], r[1]) for r in OV.CROSS_ROWS)["mirror drift between calibrations"])
def budget_table(RES):
    """The row-by-row table, built from the results file alone (consistency.py builds it the same way)."""
    out = ["| Cause | Row | Basis | One exposure, nm (along / across) | Between two identical layers | nm (along / across) | Ledger |", "|---|---|---|---|---|---|---|"]; L = RES["rows"]; order = []
    for r in L:
        if r["cause"] not in order: order.append(r["cause"])
    for c in order:
        mine = [r for r in L if r["cause"] == c]
        for r in mine: out.append("| %s | %s | %s | %.3f / %.3f | %s | %.3f / %.3f | %s |" % (c, r["row"], r["source"], r["one"][0], r["one"][1], SAY[r["kind"]], r["two"][0], r["two"][1], r["ledger"]))
        if len(mine) > 1: out.append("| %s | **the cause, its rows added** | | | | **%.3f / %.3f** | |" % (c, RES["causes"][c][0], RES["causes"][c][1]))
    out.append("| | all causes in quadrature, each bound at twice its size (optimistic: see the drafting catch) | | | | %.3f / %.3f | |" % tuple(RES["record"]["quadrature"]))
    out.append("| | **what 99.73%% of drawn differences between two layers stay inside: THE FIGURE CARRIED** | | | | **%.3f / %.3f** | |" % (RES["record"]["along"], RES["record"]["across"]))
    return "\n".join(out)
def cases15(RES):
    """Every case of the version 1.5 budget against the requirement (U9) and, for unlike layers, against the on-product need (U10)."""
    a, x = RES["record"]["along"], RES["record"]["across"]; ot = RES["other_table"]; UCr = _r("budget/usecase17.results.json"); two_lin, two_bow = UCr["fixed"]["17 nm lines"]["two_lin"], UCr["fixed"]["17 nm lines"]["two_bow"]; h = math.hypot
    C = [("one", "identical layers, one machine, the same wafer table: what changes between two exposures (E48)", [a, a], x, RQ.REQUIREMENT_ONE),
         ("one", "the same on the earlier convention (every row whole, heat rows added, x 1.41), for comparison (E46)", [RES["readings"]["booked"][0]] * 2, RES["readings"]["booked"][1], RQ.REQUIREMENT_ONE),
         ("two", "identical layers, the other wafer table, with the errors fixed to a table (E48)", [ot["along"], ot["along"]], ot["across"], RQ.REQUIREMENT_TWO),
         ("two", "two machines, identical layers, offset and rotation corrected per layer (E27, E35, E48)", [h(ot["along"], two_lin[0]), h(ot["along"], two_lin[1])], None, RQ.REQUIREMENT_TWO),
         ("two", "two machines, identical layers, a bow corrected as well (its cost across the scan is not budgeted)", [h(ot["along"], two_bow[0]), h(ot["along"], two_bow[1])], None, RQ.REQUIREMENT_TWO)]
    out = []
    for scope, label, al, ax, req in C:
        worst = max(al + ([ax] if ax is not None else [])); out.append(dict(scope=scope, label=label, along=[round(al[0], 3), round(al[1], 3)], across=None if ax is None else round(ax, 3), against=req,
                                                                            spare=[round(spare(al[1], req), 1), round(spare(al[0], req), 1)], spare_across=None if ax is None else round(spare(ax, req), 1), verdict=RQ.verdict(spare(worst, req))))
    pc, basis, _, _ = PR.cases(RES["unlike"]["along"], RES["unlike"]["across"]); pc = [dict(c, ledger=c["ledger"].replace("E46", "E48")) for c in pc if not c["label"].startswith("identical layers")]
    return out, pc, basis
def cases_table(RES):
    mc, pc = RES["cases"], RES["pair_cases"]
    out = ["**The machine, layers printed alike** (U9: 1.4 nm on one machine and one wafer table, 2.0 nm when the table or the machine differs)", "", "| Case (expected figures) | Along the scan, nm | Across, nm | Against | To spare | Reading |", "|---|---|---|---|---|---|"]
    for c in mc:
        out.append("| %s | %s | %s | %.1f nm | %s%s | %s |" % (c["label"], PR._rng(c["along"]), "-" if c["across"] is None else "%.3f" % c["across"], c["against"], PR._pc(c["spare"]), "" if c["spare_across"] is None else "; across %+.1f%%" % c["spare_across"], c["verdict"]))
    return "\n".join(out) + "\n\n" + PR.table(pc)
def main():
    t0 = time.time(); ok = True; RES = {}; T17 = _r("budget/tables17.results.json"); T2 = _r("heat/two17.results.json"); PT = _r("budget/point17.results.json"); N9 = _r("budget/ninth17.results.json")
    Wh = wafer_heat(); S = mirrors(); M = mirror_rows(S); print("models run (%.0f s)" % (time.time() - t0), flush=True)
    print("VALIDATION")
    t = Wh["superposition_error"] < 0.002; ok &= t; print("1. wafer: a run 10%% short of heat removal equals the matched run + 0.1 x (uncooled - matched), point by point, to %.4f nm -> %s" % (Wh["superposition_error"], "PASS" if t else "FAIL"))
    t = all(abs(a / b - 1) < 0.03 for a, b in zip(Wh["light_direct"], Wh["light_predicted"])); ok &= t; print("2. wafer: a direct run with 0.5%% more light and the plates unchanged moves the field %.4f / %.4f nm; 0.5%% of the uncooled field is %.4f / %.4f -> %s" % (*Wh["light_direct"], *Wh["light_predicted"], "PASS" if t else "FAIL"))
    pw = PT["wafer"]["reserve"]; t = abs(Wh["matched_largest"] - pw["400_1.0_100"]["left_nm"]) < 0.002 and abs(Wh["short5_largest"] - pw["400_1.0_95"]["left_nm"]) < 0.002; ok &= t
    print("3. wafer: the matched run and the run 5%% short reproduce point17.py: %.3f and %.3f nm (on file %.3f, %.3f) -> %s" % (Wh["matched_largest"], Wh["short5_largest"], pw["400_1.0_100"]["left_nm"], pw["400_1.0_95"]["left_nm"], "PASS" if t else "FAIL"))
    tt = M["tightest"]; f7 = T2["seven_zones"]; t = abs(tt["mW"] - f7["tightest_mW"]) < 0.06 and tt["mirror"] == f7["tightest_mirror"] and tt["binds"] == f7["binds"]; ok &= t
    print("4. mirrors: the tightest zone is %.2f mW (%.2f%%) on %s, bound by %s; two17.py: %.1f mW on %s, %s -> %s" % (tt["mW"], tt["percent"], tt["mirror"], tt["binds"], f7["tightest_mW"], f7["tightest_mirror"], f7["binds"], "PASS" if t else "FAIL"))
    bound = LIGHT / 0.02 * f7["linear"]["know2_lines_corr"]; t = M["level"]["lines_corr"] <= bound and M["level"]["lines"] <= 1.2 * bound; ok &= t
    print("5. mirrors: a 0.5%% step of light with its signs moves fine lines %.4f nm (%.4f after offset and rotation); two17.py's unsigned bound for the same step is %.4f -> %s" % (M["level"]["lines"], M["level"]["lines_corr"], bound, "PASS" if t else "FAIL"))
    L = rows(Wh, M); Lu = rows(Wh, M, unlike=True); T_ = total
    # 6: the earlier convention is reproduced from the same row values
    ro = list(OV.ROWS) + UC.NEW; cro = list(OV.CROSS_ROWS) + UC.NEW; ch, cx = OV.grouped(ro, GP.FIVE), OV.grouped(cro, GP.FIVE); crd = dict((r[0], r[1]) for r in OV.CROSS_ROWS); bx = crd["wafer table, after the sideways step"] + crd["mask table, standing error"]
    b0 = math.sqrt(ch ** 2 - 2 * 0.38 ** 2 + T17["group"]["along_drift"] ** 2); b1 = math.sqrt(cx ** 2 - 2 * bx ** 2 + T17["group"]["across"] ** 2); t = abs(b0 - booked(0)) < 6e-4 and abs(b1 - booked(1)) < 6e-4; ok &= t
    print("6. the earlier convention, rebuilt from the rows: %.3f nm along, %.3f across (tables17.py: %.3f, %.3f) -> %s" % (b0, b1, booked(0), booked(1), "PASS" if t else "FAIL"))
    twice = math.sqrt(N9["finding1"]["moved"]["p90"]["changing"] ** 2 + 2 * (0.40 ** 2 + 0.29 ** 2)); t = abs(twice - N9["moderate"]["groups_counted_twice"]["frame_and_mask_seating"]) < 0.002; ok &= t
    print("7. the referee's case (frame temperature and mask seating at twice their size, on the ninth pass's basis): %.3f nm (ninth17.py: %.3f) -> %s" % (twice, N9["moderate"]["groups_counted_twice"]["frame_and_mask_seating"], "PASS" if t else "FAIL"))
    qa = [math.sqrt(sum((R2 * r[3][i]) ** 2 for r in L)) for i in (0, 1)]; ma = [monte_carlo(L, i, each_alone=True) for i in (0, 1)]; t = all(abs(m / q - 1) < 0.01 for m, q in zip(ma, qa)); ok &= t
    print("8. the drawing itself: with every row drawn as independent noise, 99.73%% of a million differences lie inside %.3f / %.3f nm; quadrature gives %.3f / %.3f -> %s" % (*ma, *qa, "PASS" if t else "FAIL"))
    mc = [monte_carlo(L, i) for i in (0, 1)]; mcu = [monte_carlo(Lu, i) for i in (0, 1)]
    print("9. DRAFTING CATCH, not a pass or fail: adding the causes in quadrature with each bound counted at twice its size gives %.3f / %.3f nm; drawing every row from its own distribution gives %.3f / %.3f. The quadrature is %.1f%% / %.1f%% optimistic (two states spread evenly inside a bound differ with a wider spread than a third of the bound). THE DRAWN FIGURE IS CARRIED." % (T_(L, 0), T_(L, 1), *mc, 100 * (mc[0] / T_(L, 0) - 1), 100 * (mc[1] / T_(L, 1) - 1)))
    # ---------------------------------------------------------------- A
    print("\nA. WAFER HEAT, the field after its per-field linear correction, 20 mJ/cm2 at 0.30 m/s (nm, along the scan / across it)")
    print("   left with the plates matched: %.3f / %.3f - a FIXED pattern: the same in every field exposed the same way, so it is absent from the difference between two layers printed alike" % tuple(Wh["matched"]))
    print("   each 1%% of mismatch between heat and its removal adds %.4f / %.4f; the allowance of %.1f%%: %.3f / %.3f; one exposure with that mismatch %.3f / %.3f (the row on file: 0.20 / 0.07)" % (*Wh["per_percent"], MISMATCH, *Wh["mismatch"], *Wh["one_exposure"]))
    print("   a 0.5%% step of light: %.4f / %.4f; the clamp holding a fifth harder: %.4f / %.4f; shear on the burls %.0f Pa (the pattern repeats only while the wafer does not slip: holding pressure x friction must exceed this several times)" % (*Wh["light_direct"], *Wh["stiffness"], Wh["burl_shear_Pa"]))
    RES["wafer"] = {k: ([round(x, 4) for x in v] if isinstance(v, list) else round(v, 4)) for k, v in Wh.items()}
    # ---------------------------------------------------------------- B
    st, lv, rf, pk = M["steady"], M["level"], M["reference"], M["per_K"]
    print("\nB. MIRROR HEAT with seven driven zones a mirror, heat removed 15 mm down (fine lines along the scan / shape across it left when scale is removed / scale across; nm)")
    print("   zone steadiness, 42 zones each at its own limit (tightest %.1f mW): %.3f / %.3f / %.3f; wavefront %.4f; contacts %.3f. On file for version 1.2's heater: 0.11 / 0.21 / 0.09" % (tt["mW"], st["lines"], st["cross_shape"], st["cross_scale"], st["wf"], st["contacts"]))
    print("   a 0.5%% step of light the heaters do not follow: %.4f / %.4f / %.3f; wavefront %.4f (six mirrors added; in quadrature %.4f / %.4f / %.3f)" % (lv["lines"], lv["cross_shape"], lv["cross_scale"], lv["wf"], M["level_quadrature"]["lines"], M["level_quadrature"]["cross_shape"], M["level_quadrature"]["cross_scale"]))
    print("   all heater powers wrong together by %.1f%%: %.4f / %.4f / %.3f; wavefront %.4f - small, because the two pole zones pull fine lines opposite ways" % (100 * REF, rf["lines"], rf["cross_shape"], rf["cross_scale"], rf["wf"]))
    print("   the cooled plane 10 mK off: %.4f / %.4f / %.4f; wavefront %.4f" % (pk["lines"], pk["cross_shape"], pk["cross_scale"], pk["wf"]))
    pa, px = M["position"]["along"], M["position"]["across"]
    print("   the heater pattern displaced: for %.2f nm the pattern may move on the six mirrors by %s um along the scan (tightest %d um) and %s um across (tightest %d um); it then adds %.4f / %.4f nm of wavefront" % (A_HEATER_POS, " / ".join(_um(v) for v in pa["may_move_um"]), pa["tightest_um"], " / ".join(_um(v) for v in px["may_move_um"]), px["tightest_um"], pa["wavefront_nm"], px["wavefront_nm"]))
    print("   each mask's light known to %.2f%%: %.3f along (two17.py), %.3f across - a fixed error for a given mask" % (KNOW, KNOW / 2.0 * f7["linear"]["know2_lines_corr"], M["knowledge_across"]))
    print("   FINDING 11 (heater channels). 3.0 mW is right for zones whose errors are unrelated. Causes that move many zones together were computed with their signs: a shared reference (above) and a displaced pattern (above). They get rows of their own; the unsigned sums the referee gave (1.22 and 0.46 mW) are bounds for errors with no common mechanism named, and are not carried.")
    RES["mirrors"] = dict(tightest={k: (round(v, 2) if isinstance(v, float) else v) for k, v in tt.items()}, steady={k: round(v, 4) for k, v in st.items()}, level={k: round(v, 4) for k, v in lv.items()}, level_quadrature={k: round(v, 4) for k, v in M["level_quadrature"].items()},
                          reference={k: round(v, 4) for k, v in rf.items()}, per_10mK={k: round(v, 4) for k, v in pk.items()}, position=M["position"], knowledge=[round(KNOW / 2.0 * f7["linear"]["know2_lines_corr"], 3), round(M["knowledge_across"], 3)], on_file_v12=[0.11, 0.21, 0.09])
    # ---------------------------------------------------------------- C
    sh = [Wh["light_direct"][0] + LIGHT * MASK_RAW[1] + lv["lines"], Wh["light_direct"][1] + LIGHT * MASK_RAW[1] + lv["cross_shape"]]
    cool = [COOLANT_K / PT["wafer"]["reserve"]["400_1.0_100"]["plate_K"] * 100 * Wh["per_percent"][0] + pk["lines"] + 0.065 * COOLANT_K, COOLANT_K / PT["wafer"]["reserve"]["400_1.0_100"]["plate_K"] * 100 * Wh["per_percent"][1] + pk["cross_shape"] + 0.065 * COOLANT_K]
    lin = [0.20 + 0.11 + 0.20, 0.07 + 0.21 + 0.09 + 0.20]; own = [monte_carlo([r for r in L if r[0] in HEAT_CAUSES], i) for i in (0, 1)]
    RES["heat"] = dict(shared_light=[round(v, 4) for v in sh], shared_coolant_10mK=[round(v, 4) for v in cool], booked_linear_one_exposure=[round(v, 2) for v in lin], booked_two_layers=[round(R2 * v, 3) for v in lin], two_layers_now=[round(v, 3) for v in own])
    print("\nC. WHAT THE THREE HEAT ROWS SHARE. One light heats wafer, mask and mirrors, so its level moves all three together: %.4f / %.4f nm for 0.5%% (added linearly). One coolant supply 10 mK off: %.4f / %.4f nm." % (*sh, *cool))
    print("   Everything else in the rows is each correction's own: the plates' conductance, the heater zones, the mask's temperature model - three separate mechanisms. The rows were booked as %.2f / %.2f nm added whole (%.3f / %.3f between two layers); typed row by row the heat causes come to %.3f / %.3f nm between two identical layers." % (*lin, R2 * lin[0], R2 * lin[1], *own))
    # ---------------------------------------------------------------- D
    iso = isolation(); RES["isolation"] = iso
    print("\nD. ISOLATION (finding 14). Carrier resonance the 0.08 nm vibration row needs with a 1.5 Hz corner, floor from 0.25 Hz:")
    for tag, v in iso.items(): print("   %-20s (image moves %.2f x the bending): isolator Q 3 / 5 / 10 -> %d / %d / %d Hz; damped against inertial space %d Hz; with carriers at 1,000 Hz and Q 10 the corner must be %.2f Hz" % (tag, v["gain"], v["passive"]["Q 3"], v["passive"]["Q 5"], v["passive"]["Q 10"], v["active"], v["corner_for_1000Hz_Q10"]))
    need_fn = max(max(v["passive"].values()) for v in iso.values()); RES["isolation"]["requirement_Hz"] = need_fn
    print("   REQUIREMENT carried: every mirror carrier resonant at %d Hz or above with the corner at 1.5 Hz (or damping against inertial space and %d Hz). No design." % (need_fn, max(v["active"] for k, v in iso.items() if isinstance(v, dict))))
    # ---------------------------------------------------------------- E
    rc = reaction(); co = coolant(); RES["reaction"] = dict(force_N=rc["force_N"], pulse_Hz=round(rc["pulse_Hz"], 1), image_nm={k: round(v, 4) for k, v in rc["image_nm"].items()}, allowance=A_REACTION); RES["coolant_flow"] = dict(co, allowance=A_COOLANT)
    print("\nE. ROWS THAT WERE MISSING (finding 13)")
    print("   table reaction forces (ORDER OF MAGNITUDE; 1%% unbalanced, 5,000 kg base, carriers at 1,000 Hz - all ASSUMED): %.0f N in pulses near %.0f Hz -> %.4f-%.4f nm at the image; allowance %.2f nm" % (rc["force_N"], rc["pulse_Hz"], rc["image_nm"]["Q 3"], rc["image_nm"]["Q 10"], A_REACTION))
    c1 = co["channels"]["1"]; print("   coolant in the first mirror, %.1f l/min (H15), 5 mm channels (ORDER OF MAGNITUDE): one channel runs at %.1f m/s, Reynolds number %d, turbulent - about %.0f mN of shaking, %.3f nm at the image through the first mirror's own sensitivity and %.2f nm if the same shaking acted on the sixth; from %d parallel channels the flow is laminar. RULE: laminar flow in every mirror; allowance %.2f nm for what the pump adds" % (co["flow_l_min"], c1["speed"], c1["Re"], c1["force_mN"], c1["image_nm_first_mirror"], c1["image_nm"], co["laminar_from"], A_COOLANT))
    fixed = [R2 * math.hypot(A_CLAMP_MAP, A_TABLE_MIRROR)] * 2; RES["fixed_to_table"] = dict(clamp_map=A_CLAMP_MAP, table_mirror=A_TABLE_MIRROR, two_tables=round(fixed[0], 3))
    print("   errors fixed to one wafer table (they matter only when the table differs): each table's clamp pattern calibrated to %.2f nm (the size of the wafer-clamp row: 2.6 nm of burl mismatch over 5 mm, E9) and its mirror map to %.2f nm - ALLOWANCES; two tables differ by %.3f nm" % (A_CLAMP_MAP, A_TABLE_MIRROR, fixed[0]))
    print("   the per-wafer reading of the fine lines' offset is applied as a correction, so its error is an overlay error: %.3f nm (0.04 with the table's 0.02; the instrument is a metrology wall)" % READ)
    # ---------------------------------------------------------------- G24
    LYw = _r("budget/layer17.results.json"); 
    print("\nG24. THE IMAGE RE-ZEROED AT EVERY WAFER, NOT ONCE A LOT (a design position). The design already reads the image through the optics at every wafer, at three places of the arc (the fine lines' offset along the scan, the scale across it; time counted since E43). Used as the machine's reference, with the alignment sensor reading a mark on the same plate at every wafer, that reading takes out what the frame's temperature has moved since the last one: offset, rotation and bow along the scan, scale across.")
    print("   What is left of the three frame-temperature rows is what they move INSIDE one wafer (%.0f s of a %.1f-minute lot: %.0f%% by time). Carried: a fifth of each per-lot bound (ALLOWANCE: the frame's temperatures settle with time constants of minutes, not seconds); plus the plate reading (%.2f nm, ALLOWANCE) and the plate itself (%.4f nm). Cost: one more reading of the alignment sensor at every wafer, taken as %.2f s (ASSUMED): about %.1f%% of the wafers per hour." % (3600 / 130.0, _r("budget/frame17.results.json")["lot_min"], 100 * PROP, A_PLATE_MARK, PLATE_MM * 1e-3 * PLATE_PPB * 1e-9 * PLATE_MK * 1e-3 * 1e9, READ_PLATE_S, 100 * READ_PLATE_S / (3600 / 130.0)))
    RES["per_wafer"] = dict(share_carried=IN_WAFER, share_by_time=round(PROP, 3), plate_mark=A_PLATE_MARK, plate_nm=round(PLATE_MM * 1e-3 * PLATE_PPB * 1e-9 * PLATE_MK * 1e-3 * 1e9, 4), extra_read_s=READ_PLATE_S, wph_cost_percent=round(100 * READ_PLATE_S / (3600 / 130.0), 2))
    # ---------------------------------------------------------------- F
    print("\nF. THE BUDGET, ROW BY ROW (identical layers, one machine, one wafer table)")
    a, x = mc; ua, ux = mcu; R1, R2_ = RQ.REQUIREMENT_ONE, RQ.REQUIREMENT_TWO; ca, cxx = causes(L, 0), causes(L, 1)
    a, x = round(a, 3), round(x, 3); RES["record"] = dict(along=a, across=x, spare_along=round(spare(a, R1), 1), spare_across=round(spare(x, R1), 1), quadrature=[round(T_(L, 0), 3), round(T_(L, 1), 3)]); RES["unlike"] = dict(along=round(ua, 3), across=round(ux, 3), quadrature=[round(T_(Lu, 0), 3), round(T_(Lu, 1), 3)])
    Lo = L + [("clamp pattern of each table", "", "noise", [A_CLAMP_MAP] * 2, "", ""), ("mirror map of each table", "", "noise", [A_TABLE_MIRROR] * 2, "", "")]; o = [monte_carlo(Lo, i) for i in (0, 1)]
    RES["other_table"] = dict(along=round(o[0], 3), across=round(o[1], 3), spare_along=round(spare(o[0], R2_), 1), spare_across=round(spare(o[1], R2_), 1))
    RES["causes"] = {k: [round(ca[k], 3), round(cxx[k], 3)] for k in ca}
    print("\n   IDENTICAL LAYERS: %.3f nm along the scan (%+.1f%% under %.1f nm), %.3f nm across (%+.1f%%). On the earlier convention: %.3f / %.3f (%+.1f%% / %+.1f%%)." % (a, spare(a, R1), R1, x, spare(x, R1), booked(0), booked(1), spare(booked(0), R1), spare(booked(1), R1)))
    big = sorted(ca.items(), key=lambda kv: -kv[1]); print("   the causes in order of size along the scan (the most each can differ between two layers): " + ", ".join("%s %.2f" % kv for kv in big[:7]))
    # how the slow states sit inside their bounds
    DI = {d: [round(monte_carlo(L, i, dist=d), 3) for i in (0, 1)] for d in ("uniform", "arcsine", "two-point")}; RES["bound_states"] = DI; RES["bound_states_spare"] = {k: [round(spare(v[0], R1), 1), round(spare(v[1], R1), 1)] for k, v in DI.items()}
    print("\n   HOW THE SLOW STATES SIT INSIDE THEIR BOUNDS (mask height, frame temperature, plates, heater reference and position):")
    for d, label in (("uniform", "spread evenly inside the bound (THE FIGURE CARRIED)"), ("arcsine", "cycling between the limits, as a temperature under an on-off control does"), ("two-point", "sitting at one limit or the other (the worst a bound allows)")):
        print("      %-78s %.3f / %.3f nm   %+.1f%% / %+.1f%%" % (label + ":", *DI[d], *RES["bound_states_spare"][d]))
    # readings: what the figure becomes if a judgement made above is refused
    lin = [0.20 + 0.11 + 0.20, 0.07 + 0.21 + 0.09 + 0.20]; RD = dict(booked=[round(booked(0), 3), round(booked(1), 3)])
    NAMES = (("heat_rows_whole_and_added", "the three heat rows whole, added linearly, x 1.41 (the earlier convention for heat only)"), ("heat_rows_whole_independent", "the heat rows whole but independent (nothing repeats, nothing shared)"), ("wafer_pattern_not_cancelled", "the wafer's fixed heating pattern does not cancel"),
             ("mask_model_error_two_sided", "the mask's model error may change sign between the layers"), ("sensors_and_servo_as_bounds", "mirror sensors and servo are bounds, not noise"), ("bounds_counted_as_noise", "mask seating and frame temperature counted as noise, x 1.41, as before (NOT adopted)"))
    for k, _ in NAMES: RD[k] = [round(monte_carlo(variant(L, k, lin=lin), i), 3) for i in (0, 1)]
    Llot = rows(Wh, M, per_wafer=False); Lprop = rows(Wh, M, share=PROP); RD["frame_once_a_lot"] = [round(monte_carlo(Llot, i), 3) for i in (0, 1)]; RD["frame_once_a_lot_arcsine"] = [round(monte_carlo(Llot, i, dist="arcsine"), 3) for i in (0, 1)]
    RD["frame_once_a_lot_two_point"] = [round(monte_carlo(Llot, i, dist="two-point"), 3) for i in (0, 1)]; RD["frame_once_a_lot_quadrature"] = [round(T_(Llot, 0), 3), round(T_(Llot, 1), 3)]; RD["in_wafer_share_by_time"] = [round(monte_carlo(Lprop, i), 3) for i in (0, 1)]; RD["in_wafer_share_half"] = [round(monte_carlo(rows(Wh, M, share=0.5), i), 3) for i in (0, 1)]
    RD["heat_as_booked_and_states_at_limits"] = [round(monte_carlo(variant(L, "heat_rows_whole_and_added", lin=lin), i, dist="two-point"), 3) for i in (0, 1)]
    RES["readings"] = RD; RES["readings_spare"] = {k: [round(spare(v[0], R1), 1), round(spare(v[1], R1), 1)] for k, v in RD.items()}
    print("\n   IF A JUDGEMENT ABOVE IS REFUSED (nm along / across; to spare under %.1f nm):" % R1)
    for k, label in NAMES: print("      %-112s %.3f / %.3f   %+.1f%% / %+.1f%%" % (label + ":", *RD[k], *RES["readings_spare"][k]))
    for k, label in (("frame_once_a_lot", "AS THE DESIGN STOOD: the image re-zeroed once a lot, slow states spread evenly"), ("frame_once_a_lot_arcsine", "   ... the same with the slow states cycling between their limits"), ("frame_once_a_lot_two_point", "   ... the same with the slow states at their limits"),
                     ("in_wafer_share_half", "a slow state covers HALF of its per-lot bound inside one wafer (not a fifth)"), ("in_wafer_share_by_time", "a slow state covers only its share by time, %.0f%%" % (100 * PROP))):
        print("      %-112s %.3f / %.3f   %+.1f%% / %+.1f%%" % (label + ":", *RD[k], *RES["readings_spare"][k]))
    k = "heat_as_booked_and_states_at_limits"; print("      %-112s %.3f / %.3f   %+.1f%% / %+.1f%%" % ("TWO refusals at once: the heat rows as booked AND every slow state at a limit:", *RD[k], *RES["readings_spare"][k]))
    wr = T17["rule"]["wph"]; cost = lambda w: 3600.0 / (3600.0 / w + READ_PLATE_S); RES["per_wafer"]["wph"] = {kk: {m: [round(cost(v), 1) for v in wr[kk][m]] for m in ("best", "idle_slot")} for kk in wr}
    print("   WAFERS PER HOUR with the extra reading (on top of run 2's table rule and calibration): design level %.1f-%.1f (best) to %.1f-%.1f (a slot idles); ceiling %.1f-%.1f to %.1f-%.1f" % (*RES["per_wafer"]["wph"]["20/design"]["best"], *RES["per_wafer"]["wph"]["20/design"]["idle_slot"], *RES["per_wafer"]["wph"]["20/reserve"]["best"], *RES["per_wafer"]["wph"]["20/reserve"]["idle_slot"]))
    v0 = sum(v * v for v in ca.values()); RES["shares_of_variance_along"] = {k: round(100 * v * v / v0, 1) for k, v in big}
    print("   along the scan frame temperature carries %.0f%% of the summed squares and mask seating %.0f%%; all the heat causes together %.0f%%" % (100 * ca["frame temperature"] ** 2 / v0, 100 * ca["mask seating"] ** 2 / v0, 100 * sum(ca[k] ** 2 for k in HEAT_CAUSES) / v0))
    print("\n   UNLIKE LAYERS (two masks, two doses; the basis of the pair on the finished wafer): %.3f nm along, %.3f across (run 3 used %.3f / %.3f)" % (ua, ux, T17["changing"]["along_drift"], T17["changing"]["across"]))
    print("   THE OTHER WAFER TABLE: %.3f nm along (%+.1f%% under %.1f nm), %.3f across" % (RES["other_table"]["along"], RES["other_table"]["spare_along"], R2_, RES["other_table"]["across"]))
    mcs, pc, basis = cases15(RES); RES["cases"] = mcs; RES["pair_cases"] = pc; RES["pair_basis"] = basis; RES["rows"] = [dict(cause=r[0], row=r[1], kind=r[2], one=[round(v, 4) for v in r[3]], two=[round(two_layers(r, 0), 4), round(two_layers(r, 1), 4)], source=r[4], ledger=r[5]) for r in L]
    RES["rows_unlike"] = [dict(cause=r[0], row=r[1], kind=r[2], one=[round(v, 4) for v in r[3]], two=[round(two_layers(r, 0), 4), round(two_layers(r, 1), 4)]) for r in Lu]
    RES["kinds"] = {k: sum(r[4] == k for r in L) for k in ("SIMULATED", "COMPUTED", "ALLOWANCE")}; RES["allowances"] = dict(light=LIGHT, mismatch_percent=MISMATCH, stiffness=STIFF, knowledge_percent=KNOW, reference=REF, coolant_K=COOLANT_K, read=round(READ, 4), wafer_norepeat=A_WAFER_NOREPEAT, heater_position=A_HEATER_POS)
    RES["requirement"] = dict(one=R1, two=R2_); tab = budget_table(RES); ct = cases_table(RES); print("\nTHE ROWS\n\n" + tab + "\n\nEVERY CASE OF THE VERSION 1.5 BUDGET\n\n" + ct); RES["table_sha256"] = hashlib.sha256(tab.encode()).hexdigest(); RES["cases_sha256"] = hashlib.sha256(ct.encode()).hexdigest()
    RES["validation_ok"] = bool(ok); RES["script_sha256"] = hashlib.sha256(open(__file__, "rb").read()).hexdigest(); json.dump(RES, open(HERE + "/budget15.results.json", "w"), indent=1, sort_keys=True)
    print("\nvalidation: %s   (%.0f s)" % ("ALL PASS" if ok else "FAIL", time.time() - t0)); return ok
if __name__ == "__main__": sys.exit(0 if main() else 1)
