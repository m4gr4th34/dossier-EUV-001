#!/usr/bin/env python3
"""Chapter 2, chain 5 run 6 (ledger E31): the drafter's reruns of the seventh referee pass, findings 1, 2 and 3.
1. The source reserve as light margin: what a fifth more absorbed power does to sharpness, from the per-watt figures heat/mask17.py
   wrote, and the scan speed the larger figure needs.
2. The image scale is to be measured through the optics at every wafer (the cross-scan claim), and the throughput claim has no time
   for it: how much time per wafer the speed claim can spare.
3. The one-machine overlay claim outside its narrow case: unlike patterns WITH shared causes; the two tables grouped; how large one
   omitted row may be; the unlike-pattern figure a tenth higher.
(Finding 5, the heaters, is rerun in heat/heater17.py.)  Run: python3 seventh17.py. Writes seventh17.results.json. No new modelling:
arithmetic on the rows and results the design already has."""
import sys, os, math, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, HERE + '/../light')
import overlay17 as OV, budgets17 as BU, budget as LB
RES = {}
MK = json.load(open(HERE + '/../heat/mask17.results.json'))
print("1. THE RESERVE AS MARGIN")
step = {m: 0.2 * MK["per_watt"][m + "_high"]["load"] * MK["per_watt"][m + "_high"]["peak"]["wf"] for m in ("M1", "M2", "M3", "M4", "M5", "M6")}
steady = math.sqrt(sum((0.2 * MK["per_watt"][m + "_high"]["load"] * MK["per_watt"][m + "_high"]["steady"]["wf"]) ** 2 for m in step))
q = math.sqrt(sum(v * v for v in step.values())); base = BU.rss(BU.WAVEFRONT)
others = math.sqrt(base ** 2 - 0.035 ** 2); tot_peak, tot_steady = math.hypot(others, q), math.hypot(others, steady)
w0, v0 = LB.wph(1.30, 200.0); w1, v1 = LB.wph(1.30 * 1.2, 200.0)
print("   a fifth more load on each mirror at the upper loads changes the wavefront by " + ", ".join("%.3f" % step[m] for m in step) + " nm at its largest: %.3f nm in quadrature (%.3f settled), against a heat row of 0.035" % (q, steady))
print("   the wavefront budget then reads %.3f nm (%.3f settled) of %.2f, where it read %.3f" % (tot_peak, tot_steady, BU.WAVEFRONT_TARGET, base))
print("   and the %.1f wafers/hour of the reserve needs a table speed of %.3f m/s; the tables were simulated at %.3f" % (w1, v1, v0))
print("   NOTE: this is the case where the reserve reaches the WAFER. If it only makes up a loss upstream of the mask the projection mirrors carry their design loads, the wafer gets 1.30 W and no extra wafers are printed: cover, not margin.")
RES["reserve"] = dict(step_nm={m: round(v, 3) for m, v in step.items()}, quadrature=round(q, 3), settled=round(steady, 3), wavefront_total=round(tot_peak, 3), wavefront_total_settled=round(tot_steady, 3), wavefront_was=round(base, 3), speed_with_reserve=round(v1, 3), speed_design=round(v0, 3), wph_with_reserve=round(w1, 1))
print("\n2. TIME FOR THE SCALE MEASUREMENT")
T = 3600.0 / w0; slack = T - 3600.0 / 130.0; pf = LB.per_field(v0)
print("   one wafer takes %.3f s (96 fields of %.2f ms and a 4 s exchange); 130 wafers/hour allows %.3f s: %.3f s to spare per wafer, %.2f ms per field" % (T, 1e3 * pf, 3600 / 130.0, -slack, -1e3 * slack / 96))
more = {dt: 3600.0 / (T + dt) for dt in (0.1, 0.5, 1.0, 2.0)}
print("   if the measurement adds time to each wafer: " + "; ".join("%.1f s -> %.1f wafers/hour" % (dt, w) for dt, w in more.items()))
print("   the budget gives it no time: it must fit inside the 4 s exchange, and nothing here shows that it does. Without it the cross-scan figure is 0.96 nm (8%).")
RES["scale_time"] = dict(seconds_per_wafer=round(T, 3), spare_s=round(-slack, 3), spare_ms_per_field=round(-1e3 * slack / 96, 2), wph_with_extra={str(k): round(v, 1) for k, v in more.items()})
print("\n3. ONE-MACHINE OVERLAY OUTSIDE THE NARROW CASE (target %.3f nm)" % OV.TARGET_ONE)
one = OV.same_machine(); g = OV.grouped(OV.ROWS); un = OV.UNLIKE["17 nm lines over a coarse feature"]
combo = [math.hypot(g, f) for f in un]; pc = lambda x: 100 * (x / OV.TARGET_ONE - 1)
print("   17 nm lines over a coarse feature WITH shared causes added linearly: %.2f-%.2f nm, %.0f-%.0f%% OVER the target" % (combo[0], combo[1], pc(combo[0]), pc(combo[1])))
G2 = dict(OV.GROUPS); G2["tables (both driven by the same scan)"] = ("wafer table", "mask table"); gt = OV.grouped(OV.ROWS, G2)
print("   shared causes with the two tables grouped as well: %.2f nm (%.0f%% over); the design keeps the tables independent by argument, not by a model" % (gt, pc(gt)))
room = math.sqrt((0.8 * OV.TARGET_ONE) ** 2 / 2 - OV.one_exposure() ** 2)
print("   the 20%% is kept only while no omitted independent row exceeds %.3f nm per exposure (rows now: %.4f nm; two layers %.4f)" % (room, OV.one_exposure(), one))
up = [math.hypot(one, 1.1 * f) for f in un]
print("   the unlike-pattern figure is from the 36-shape model, which read about a tenth low against the direct method; a tenth more gives %.2f-%.3f nm (target %.3f)" % (up[0], up[1], OV.TARGET_ONE))
RES["overlay"] = dict(unlike_with_groups=[round(x, 2) for x in combo], over_percent=[round(pc(x)) for x in combo], tables_grouped=round(gt, 2), room_for_one_row=round(room, 3), unlike_a_tenth_more=[round(x, 3) for x in up], grouped=round(g, 3), target=round(OV.TARGET_ONE, 3))
RES["script_sha256"] = hashlib.sha256(open(__file__, 'rb').read()).hexdigest(); json.dump(RES, open(HERE + '/seventh17.results.json', 'w'), indent=1, sort_keys=True)
