#!/usr/bin/env python3
"""Chapter 2, chain 10 run 5 (ledger E65, G36): THE TWO HAND DESIGNS AS FIRST NUMBERS, THE KNOCK-ONS, THE TWELVE PACKAGES RESTATED.

The eleventh referee pass (finding 6) withdrew 'first design by hand' for the cooling under the first mirror and for the fine
stage: each was one term of a design. This script works out the terms the referee named, by hand formulas, and says for each what
it would take. Nothing here is a design, and no model is edited.

 A. COOLING UNDER THE FIRST MIRROR (16 channels of 5 mm at 10 mm pitch, 15 mm under the surface, 5.8 l/min, as packages17.py has it;
    the channel length under the light, 0.2 m, is ASSUMED, as the referee assumed it):
      - the temperature drop from glass to water: fully developed laminar flow (Nusselt number 3.66 to 4.36) and flow whose thermal
        layer is still growing (Leveque's law; a second correlation as a check), its growth along one channel, and how it moves with flow;
      - the split of flow among parallel channels: the pressure drop of one channel against the dynamic pressure in a header;
      - the Reynolds number at 22 C;
      - print-through: what discrete channels do in place of the isothermal plane the heat model assumes (a strip-contact formula
        for the extra depth; the ripple at the channels' pitch and how much of it reaches the surface);
      - variants with more, narrower channels.
 B. THE FINE STAGE: the motor's force against position for two laws (falling as the square of the distance from centre, or
    linearly); what stiffness between coarse and fine stage the allowance of rows17.py can take; what such a force is worth at the
    stage loop's stiffness (ledger B2).
 C. THE PLATES' GAS LOAD (order of magnitude): hydrogen leaving the 0.1 mm gap under the two cooling plates beside the strip.
 D. THE TABLES OF THE BLOCK BLUEPRINT.md CARRIES: the heater states of heat/leaf20.py, these hand numbers, the knock-ons, and the
    twelve packages, each with what the claim asks now and what a design would take. The counts: 12 of 12 without a design.

CHECKS (printed; every line must say PASS):
 1 the cooling figures on file (packages17.py: 10.8 W, 5.8 l/min, Reynolds number 1527, rise 27 mK) and the eleventh referee's drop
   for developed flow (411 to 489 mK) are reproduced;
 2 two correlations for developing flow (Leveque's law; Shah and London's fit) agree at the channel's end within 5%;
 3 the referee's fine-stage figures (5,000 N/m uses the 100 ppm; 400 ppm for a linear law) and ledger B2's arithmetic (0.02 N at
   22 to 71 N/um is 0.28 to 0.9 nm) are reproduced;
 4 two estimates of hydrogen's mean free path at 400 Pa (hard spheres; from the viscosity) agree within 20%.
The correlations, water's and hydrogen's properties and the strip-contact formula are TEXTBOOK values written from memory, not read
for this dossier. Run: python3 hand20.py (seconds). Writes hand20.results.json; table() is the block."""
import sys, os, math, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
for d_ in ("heat", "imaging", "light", "stage", "optics"): sys.path.insert(0, HERE + "/../" + d_)
def _r(p): return json.load(open(HERE + "/../" + p))
def spare(v, t): return 100.0 * (t - v) / t
# water at 22 C; hydrogen at 295 K (textbook values)
K_W, NU_W, PR_W, RHO_W, RHOC_W = 0.60, 0.955e-6, 6.6, 998.0, 4.186e6
MU_H2, RS_H2, T_GAS, D_H2 = 8.9e-6, 4124.0, 295.0, 2.9e-10
K_GLASS = 1.31                                              # W/mK, heat/mirror.py's
CH_LEN = 0.2                                                # m of channel under the light: ASSUMED (the eleventh referee's value)
SPAN = 0.160                                                # m across the channels: 16 at 10 mm pitch (H15)
DEPTH = 0.015
F_SCAN = 20.0 * 20.0                                        # N: the wafer table's mass times its acceleration (stage/flex.py)
LOOP_STIFF = (22e6, 71e6)                                   # N/m: the stage loop's stiffness (ledger B2)
PLATE_W, PLATE_L, GAP, P_GAP, P_CHAMBER = 0.026, 0.010, 1e-4, 400.0, 5.0     # heat/wafer.py's plates; plates17.py's gap and pressures
def reynolds(q_lmin, n, d, nu=NU_W): return 4 * (q_lmin * 1e-3 / 60 / n) / (math.pi * d * nu)
def nu_leveque(xs): return 1.302 * xs ** (-1.0 / 3)
def nu_shah_london(xs):
    if xs <= 5e-5: return 1.302 * xs ** (-1.0 / 3) - 1.0
    if xs <= 1.5e-3: return 1.302 * xs ** (-1.0 / 3) - 0.5
    return 4.364 + 8.68 * (1e3 * xs) ** -0.506 * math.exp(-41 * xs)
def cooling(watts, q_lmin, n, d, length=CH_LEN):
    """Hand numbers for n channels of bore d sharing q_lmin of water and watts of heat."""
    p_ch = watts / n; re = reynolds(q_lmin, n, d); flux = p_ch / (math.pi * d * length); xs = length / (d * re * PR_W); nu_end = nu_leveque(xs); pitch = SPAN / n
    dev = [p_ch / (nu * K_W * math.pi * length) for nu in (4.36, 3.66)]; end = flux * d / (nu_end * K_W); q_ch = q_lmin * 1e-3 / 60 / n
    return dict(channels=n, bore_mm=1e3 * d, pitch_mm=round(1e3 * pitch, 1), reynolds=round(re), watts_per_channel=round(p_ch, 3), drop_developed_mK=[round(1e3 * x) for x in dev], drop_at_end_mK=round(1e3 * end), drop_mean_mK=round(1e3 * 0.75 * end),
                nusselt_end=[round(nu_end, 2), round(nu_shah_london(xs), 2)], thermal_entry_m=round(0.05 * re * PR_W * d, 2), per_percent_of_flow_mK=round(1e3 * 0.75 * end / 3 / 100, 2), channel_drop_Pa=round(128 * RHO_W * NU_W * length * q_ch / (math.pi * d ** 4), 1),
                extra_depth_mm=round(1e3 * pitch / math.pi * math.log(1 / math.sin(math.pi * d / (2 * pitch))), 2), ripple_reaching_surface=float("%.2g" % math.exp(-2 * math.pi * DEPTH / pitch)), rise_mK=round(1e3 * watts / (RHOC_W * q_lmin * 1e-3 / 60), 1))
def header(q_lmin, bore): v = (q_lmin * 1e-3 / 60) / (math.pi * bore ** 2 / 4); return 0.5 * RHO_W * v * v
def build():
    R = {}; ok = True; PK = _r("budget/packages17.results.json"); LF = _r("heat/leaf20.results.json"); L20 = _r("budget/light20.results.json"); NR = _r("budget/noread17.results.json"); P20 = _r("budget/pair20.results.json"); LT = _r("budget/light17.results.json")
    c = PK["cooling"]; watts, flow = c["first_mirror_W"], c["flow_l_min"]
    # ------------------------------------------------------------------ A. cooling
    A = cooling(watts, flow, 16, 5e-3); re_file = reynolds(watts / (RHOC_W * 0.5 * c["trim_mK"] * 1e-3) * 60e3, 16, 5e-3, nu=1.0e-6)
    t = abs(re_file / c["reynolds"]["16 channels"] - 1) < 0.01 and abs(A["rise_mK"] - c["rise_mK"]) < 0.5 and A["drop_developed_mK"] == [411, 489]; ok &= t
    print("check 1: the figures on file are reproduced (Reynolds number %.0f at the viscosity packages17.py uses, against %d; rise %.1f mK against %d) and so is the referee's drop for developed flow (%d to %d mK against 411 to 489) -> %s" % (re_file, c["reynolds"]["16 channels"], A["rise_mK"], c["rise_mK"], *A["drop_developed_mK"], "PASS" if t else "FAIL"))
    t = abs(A["nusselt_end"][0] / A["nusselt_end"][1] - 1) < 0.05; ok &= t
    print("check 2: Nusselt number at the channel's end by Leveque's law %.2f, by Shah and London's fit %.2f -> %s" % (*A["nusselt_end"], "PASS" if t else "FAIL"))
    trim = LF["leaf"]["trim_mK"]; trim_end = LF["end_of_life"]["state"]["trim_mK"]; eol = LF["end_of_life"]["load_factors"][0]; hd10 = header(flow, 0.010); bore_ok = math.sqrt((flow * 1e-3 / 60) / (math.pi / 4) / math.sqrt(2 * 0.1 * A["channel_drop_Pa"] / RHO_W))
    var = {"16 x 5 mm (on file)": A, "26 x 5 mm": cooling(watts, flow, 26, 5e-3), "40 x 2 mm": cooling(watts, flow, 40, 2e-3), "64 x 2 mm": cooling(watts, flow, 64, 2e-3)}
    flux_mean = watts / (_r("heat/flood17.results.json")["mirrors"]["M1"]["area_cm2"] * 1e-4); ripple_K = flux_mean * A["pitch_mm"] * 1e-3 / (math.pi * K_GLASS) * math.log(1 / math.sin(math.pi * 5e-3 / (2 * A["pitch_mm"] * 1e-3)))
    R["cooling"] = dict(first_mirror_W=watts, first_mirror_W_end_of_life=round(watts * eol, 1), flow_l_min=flow, channel_length_m=CH_LEN, trim_mK=trim, trim_mK_end_of_life=trim_end, on_file=A, variants=var,
                        times_the_trim=[round(A["drop_mean_mK"] / trim, 1), round(A["drop_developed_mK"][1] / trim, 1)], along_channel_times_trim=round(A["drop_at_end_mK"] / trim, 1), static_nm_per_K=LF["offset"]["static_nm_per_K"],
                        static_if_not_set_out_nm=[round(LF["offset"]["static_nm_per_K"] * A["drop_mean_mK"] * 1e-3, 3), round(LF["offset"]["static_nm_per_K"] * A["drop_developed_mK"][1] * 1e-3, 3)], zone_mW_off=LF["offset"]["zone_mW"], zone_mW_at_trim=LF["offset"]["at_trim_mW"],
                        sensor_mK=round(trim / 3), header_10mm_Pa=round(hd10), header_over_channel=round(hd10 / A["channel_drop_Pa"], 1), header_bore_for_a_tenth_mm=round(1e3 * bore_ok), reynolds_22C=A["reynolds"], channels_times_bore_for_Re_1000_mm=round(1e3 * 4 * (flow * 1e-3 / 60) / (math.pi * NU_W * 1000)),
                        mean_flux_W_m2=round(flux_mean), ripple_at_channels_K=[round(ripple_K, 2), round(ripple_K * LF["leaf"]["hottest_K"] * K_GLASS / DEPTH / flux_mean, 2)], ripple_at_surface_mK=[round(1e3 * ripple_K * A["ripple_reaching_surface"], 3), round(1e3 * ripple_K * LF["leaf"]["hottest_K"] * K_GLASS / DEPTH / flux_mean * A["ripple_reaching_surface"], 3)],
                        pressure_print_nm=_r("budget/missing17.results.json")["cooling"]["print"])
    # ------------------------------------------------------------------ B. fine stage
    f = PK["fine_stage"]; follow = f["follow_um"] * 1e-6; allowed = f["allowed_ppm"] * 1e-6; lin_ppm = 1e6 * f["drop_at_end"] / (f["stroke_mm"] * 1e-3) * follow; k_all = allowed * F_SCAN / follow
    left_lin = allowed - f["total_ppm"] * 1e-6; left_quad = math.sqrt(allowed ** 2 - (f["total_ppm"] * 1e-6) ** 2); force = allowed * F_SCAN; b2 = [1e9 * 0.02 / s for s in LOOP_STIFF]
    t = abs(k_all - 5000) < 1 and abs(lin_ppm - 400) < 1 and abs(b2[1] - 0.28) < 0.005 and abs(b2[0] - 0.9) < 0.02; ok &= t
    print("check 3: %.0f N/m between coarse and fine stage uses the whole %.0f ppm at %.0f um of following (the referee: 5,000); a linear law gives %.0f ppm (400); 0.02 N at the loop's stiffness is %.2f to %.2f nm (ledger B2: 0.28 to 0.9) -> %s" % (k_all, 1e6 * allowed, 1e6 * follow, lin_ppm, b2[1], b2[0], "PASS" if t else "FAIL"))
    R["fine_stage"] = dict(scan_force_N=F_SCAN, allowed_ppm=1e6 * allowed, allowed_N=round(force, 3), follow_um=1e6 * follow, quadratic_law_ppm=f["total_ppm"], linear_law_ppm=round(lin_ppm), follow_for_linear_law_um=round(1e6 * allowed / (f["drop_at_end"] / (f["stroke_mm"] * 1e-3)), 1),
                           stiffness_for_all_N_m=round(k_all), stiffness_left_linear_N_m=round(left_lin * F_SCAN / follow), stiffness_left_quadrature_N_m=round(left_quad * F_SCAN / follow), as_a_step_nm=[round(1e9 * force / s, 2) for s in reversed(LOOP_STIFF)], magnet_K=f["magnet_K_ndfeb"])
    # ------------------------------------------------------------------ C. the plates' gas load
    w = 2 * PLATE_W; ell = PLATE_L / 2; vbar = math.sqrt(8 * RS_H2 * T_GAS / math.pi); kB = 1.380649e-23; mfp_hs = kB * T_GAS / (math.sqrt(2) * math.pi * D_H2 ** 2 * P_GAP); mfp_visc = MU_H2 / P_GAP * math.sqrt(math.pi * RS_H2 * T_GAS / 2)
    t = abs(mfp_hs / mfp_visc - 1) < 0.2; ok &= t; print("check 4: hydrogen's mean free path at %d Pa: %.0f um (hard spheres), %.0f um (from the viscosity) -> %s" % (P_GAP, 1e6 * mfp_hs, 1e6 * mfp_visc, "PASS" if t else "FAIL"))
    q_visc = w * GAP ** 3 * (P_GAP ** 2 - P_CHAMBER ** 2) / (24 * MU_H2 * ell); alpha = GAP / ell * (math.log(ell / GAP) + 0.5); q_mol = vbar / 4 * w * GAP * alpha * (P_GAP - P_CHAMBER); q2 = 2 * (q_visc + q_mol)
    R["gas"] = dict(plates=2, plate_mm=[1e3 * PLATE_W, 1e3 * PLATE_L], gap_mm=1e3 * GAP, pressures_Pa=[P_GAP, P_CHAMBER], mean_free_path_um=[round(1e6 * mfp_hs), round(1e6 * mfp_visc)], knudsen=round(mfp_visc / GAP, 2), viscous_Pa_m3_s=round(2 * q_visc, 3), molecular_Pa_m3_s=round(2 * q_mol, 3),
                    total_Pa_m3_s=[round(2 * q_visc, 2), round(q2, 2)], sccm=[round(2 * q_visc / 1.689e-3), round(q2 / 1.689e-3)], pumping_l_s_at_5Pa=[round(1e3 * 2 * q_visc / P_CHAMBER), round(1e3 * q2 / P_CHAMBER)], force_on_wafer_N=round(2 * PLATE_W * PLATE_L * P_GAP, 2),
                    plate_K=[LT["wafer"]["new"]["plate_K"], LT["wafer"]["new"]["plate_K_half"]], flux_W_m2=LT["wafer"]["new"]["flux_each"])
    # ------------------------------------------------------------------ dose, as it stands
    d = PK["dose"]; R["dose"] = dict(pulses=d["pulses"], source_may_be_percent=d["source_may_be"], window_ms=d["slit_ms"], reported_percent=d["reported"], read_this_run="under 0.2% (3 sigma) at 49 to 87 W under closed-loop dose control, with 30 to 55% of the power held back; how the error is defined is not stated (Gigaphoton, 2015)", open=True)
    # ------------------------------------------------------------------ counts
    R["counts"] = dict(packages=12, with_a_design=0, without_a_design=12)
    R["inputs"] = dict(heaters=dict(fresh=LF["leaf"], end=LF["end_of_life"]["state"], round=LF["round_v16"], in_time=LF["in_time"], end_factors=LF["end_of_life"]["load_factors"], mask=LF["end_of_life"]["mask"], illum=[LF["end_of_life"]["first_illuminator_light_factor"], LF["end_of_life"]["first_illuminator_mirror_factor"]], round_enlarged=LF["round_corners_enlarged"]),
                       illuminator=L20["floor"], isolation=PK["isolation"]["carriers_now"], reading=dict(one_reading_nm=NR["for_a_fifth"]["one_reading_nm"], gap=NR["for_a_fifth"]["gap"], published_nm=NR["chosen"]["noise_nm"], wafers=NR["chosen"]["N"], frame_factor=NR["for_a_fifth"]["frame_factor"]),
                       writer=dict(limit_nm=P20["masks"]["writer_limit_nm"], on_file_nm=PK["writer"]["now_nm"]), sem=P20["sem"], changing_factor=P20["for_a_fifth"]["whole_factor"])
    R["validation_ok"] = bool(ok); return R
ORD = {"M1": "first", "M2": "second", "M3": "third", "M4": "fourth", "M5": "fifth", "M6": "sixth"}
def table(R):
    I = R["inputs"]; H = I["heaters"]; c = R["cooling"]; A = c["on_file"]; f = R["fine_stage"]; g = R["gas"]; d = R["dose"]; it = H["in_time"]
    def hrow(name, s): return "| %s | %.1f | %.1f | %.1f (%.2f%%; %s mirror) | %.2f%% | %d | %d / %d | %.4f / %.4f | %.4f | %.4f |" % (name, s["carried_W"], s["hottest_K"], s["zone_mW"], s["zone_percent"], ORD[s["tightest_mirror"]], s["know_linear_percent"], s["trim_mK"], *s["heater_may_move_um"], s["reference_wf"], s["position_wf"], s["wavefront"], s["wavefront_room_nm"])
    L = ["**The heater zones at the ceiling (1.924 W at the wafer), heat removed 15 mm under the surface.**", "",
         "| Zones | Heat carried by 42 zones, W | Hottest surface above the cooled plane, K | Each zone steady to, mW (share of its heat; where it binds) | Each mask's zone light known to | Zero-expansion temperature trimmed to, mK | Heater pattern placed to, um (across / along the scan) | Heater rows of the wavefront budget, nm (shared reference / position) | Wavefront total of 0.30 nm, nm | Inside the fifth (0.240 nm) by, nm |", "|---|---|---|---|---|---|---|---|---|---|",
         hrow("Round spots, as version 1.6 has them (through heat/leaf20.py's own path)", H["round"]), hrow("Round spots, the contacts' corner zones enlarged (chain 10 run 1)", H["round_enlarged"]), hrow("LEAF-SHAPED zones for the lines' poles and at mid-pupil, corners enlarged: fresh mirrors", H["fresh"]),
         hrow("The same at the end of the mirrors' life (loads up %.1f%% on the first mirror to %.1f%% on the sixth)" % (100 * (H["end_factors"][0] - 1), 100 * (H["end_factors"][5] - 1)), H["end"]), "",
         "**The two hand designs, term by term (first numbers; none is a design).**", "", "| Subject | Term | First number | Against | What it would take |", "|---|---|---|---|---|",
         "| Cooling under the first mirror | Temperature drop from glass to water | %d mK on average and %d mK at a channel's end if the thermal layer is still growing (it is: it would need %.1f m to develop); %d to %d mK if developed | a trim of %d mK: %.1f to %.1f times it | It is steady (1%% of flow moves it %.1f mK), so it can be set out: a thermometer in the glass at the cooled plane good to about %d mK, and the supply servoed on it. Left unset it would freeze in %.2f to %.2f nm of wavefront, and with the glass half a kelvin off its best temperature the zones would have to be steady to %.1f to %.1f mW in place of %.1f |" % (A["drop_mean_mK"], A["drop_at_end_mK"], A["thermal_entry_m"], *A["drop_developed_mK"], c["trim_mK"], *c["times_the_trim"], A["per_percent_of_flow_mK"], c["sensor_mK"], *c["static_if_not_set_out_nm"], min(c["zone_mW_off"].values()), max(c["zone_mW_off"].values()), c["zone_mW_at_trim"]),
         "| Cooling under the first mirror | Its growth along one channel | from nothing at the inlet to %d mK at the outlet | %.1f times the trim, as a fixed pattern across the cooled plane | Not in the heat model (its cooled plane is at one temperature). Neighbouring channels in counterflow, or a three-dimensional model that shows it can be polished in with the mirror hot |" % (A["drop_at_end_mK"], c["along_channel_times_trim"]),
         "| Cooling under the first mirror | Split of flow among 16 channels | one channel drops %.0f Pa; the dynamic pressure in a 10 mm header carrying the flow is %d Pa, %.0f times that | the split is set by the header, not by the channels | A header of about %d mm bore, or restrictors, or narrower channels (40 of 2 mm: %.0f Pa a channel) |" % (A["channel_drop_Pa"], c["header_10mm_Pa"], c["header_over_channel"], c["header_bore_for_a_tenth_mm"], c["variants"]["40 x 2 mm"]["channel_drop_Pa"]),
         "| Cooling under the first mirror | Reynolds number at 22 C | %d | bends and inlets trip flow below 2,000 | For 1,000: channels times bore of %d mm or more (26 channels of 5 mm give %d; 64 of 2 mm give %d) |" % (A["reynolds"], c["channels_times_bore_for_Re_1000_mm"], c["variants"]["26 x 5 mm"]["reynolds"], c["variants"]["64 x 2 mm"]["reynolds"]),
         "| Cooling under the first mirror | Print-through of discrete channels | they act like a plane %.1f mm deeper (a strip-contact formula); the ripple at their pitch is %.1f to %.1f K at the channels and %.2g of it reaches the surface: %.2f to %.2f mK | a model plane at 15 mm | Channel centres about 14 mm down; the coolant's pressure prints %s to %s nm (on file), polished out with the coolant at pressure |" % (A["extra_depth_mm"], *c["ripple_at_channels_K"], A["ripple_reaching_surface"], *c["ripple_at_surface_mK"], "%g" % c["pressure_print_nm"]["5 mm channels at 10 mm"]["halfspace_nm"], "%g" % c["pressure_print_nm"]["5 mm channels at 10 mm"]["plate_nm"]),
         "| Fine stage | The motor's force against position | %.0f ppm at %.0f um of following if the force falls as the square of the distance from centre; %d ppm if it falls linearly | %.0f ppm allowed (%.2f N of %.0f N) | A measured force map of the motor; with a linear law the coarse stage must follow to %.1f um |" % (f["quadratic_law_ppm"], f["follow_um"], f["linear_law_ppm"], f["allowed_ppm"], f["allowed_N"], f["scan_force_N"], f["follow_for_linear_law_um"]),
         "| Fine stage | Stiffness between coarse and fine stage (cables, hoses, a gravity compensator) | %d N/m uses the whole allowance; beside the motor's term %d N/m is left (%d if the two add in quadrature) | no figure on file for any cable or hose | A stiffness budget with a measured cable slab, or following to a few micrometres. As a step inside an exposure %.2f N would move the table %.2f to %.2f nm before the loop removes it; how much it removes depends on how fast the coarse stage's error changes, which nothing on file gives. NOT simulated: an added force is not the gain ripple the tables' model carries |" % (f["stiffness_for_all_N_m"], f["stiffness_left_linear_N_m"], f["stiffness_left_quadrature_N_m"], f["allowed_N"], *f["as_a_step_nm"]),
         "| Fine stage | Magnets beside coils that carry the scan's force | %.2f K for 100 ppm of drift (neodymium; on file) | no motor constant on file, so the coils' heat cannot be computed | A motor constant and a thermal path for the coils |" % f["magnet_K"], "",
         "**The knock-ons the eleventh referee listed as not recomputed.**", "", "| Knock-on | Recomputed here | Result |", "|---|---|---|",
         "| Mirror heat in time (a step of heat in one zone) | yes: mask17.transient on the leaf zones at the ceiling, 15 mm | Sized on the largest response in time, %d of %d zones are tightened; the tightest stays %.1f mW. Some reading overshoots by up to %.1f times its settled value, but never the one that binds. The binding reading has reached %.0f%% to %.0f%% of its settled value after one wafer (28 s) and %.0f%% to %.0f%% after two minutes |" % (it["zones_tightened"], it["zones"], it["largest"]["mW"], it["largest_overshoot"], 100 * it["reached"]["28"][0], 100 * it["reached"]["28"][1], 100 * it["reached"]["120"][0], 100 * it["reached"]["120"][1]),
         "| Heat on the six projection mirrors at the end of their life | yes: the same state with each mirror's load raised | %.1f W carried (%.1f fresh); zones steady to %.1f mW (%.1f); zone light known to %.2f%% (%.2f%%); trim %d mK (%d); pattern to %d um (%d); wavefront %.4f nm. THE HEATERS MUST BE SIZED FOR THIS STATE FROM THE FIRST DAY |" % (H["end"]["carried_W"], H["fresh"]["carried_W"], H["end"]["zone_mW"], H["fresh"]["zone_mW"], H["end"]["know_linear_percent"], H["fresh"]["know_linear_percent"], H["end"]["trim_mK"], H["fresh"]["trim_mK"], H["end"]["heater_may_move_um"][0], H["fresh"]["heater_may_move_um"][0], H["end"]["wavefront"]),
         "| Heat on the illuminator's mirrors at the end of life | NO: no heat model of the illuminator is on file | the first of them sees %.0f%% more light and absorbs %.0f%% more; open |" % (100 * (H["illum"][0] - 1), 100 * (H["illum"][1] - 1)),
         "| The mask at the ceiling and at the end of the mirrors' life | scaled only (missing17.py's estimate) | %.2f to %.2f nm uncorrected at the wafer (%.2f to %.2f fresh); a model that does not exist must remove %.0f%% (%.0f%%) |" % (*H["mask"]["raw_nm"], *H["mask"]["fresh"]["new_nm"], H["mask"]["correction_percent"], H["mask"]["fresh"]["correction_new_percent"]),
         "| Gas from the cooling plates | a first hand number, not a model | two plates of %d x %d mm at %d Pa over a %.1f mm gap leak %.2f to %.2f Pa m3/s of hydrogen (%d to %d standard cm3 a minute; the lower figure is viscous flow alone), which %d to %d l/s of pumping at %d Pa carries away; the gas presses on the wafer with %.2f N. The pressure cannot be 400 Pa out to the plates' edges, so the plates would sit colder than the %.1f to %.1f K on file: open |" % (*g["plate_mm"], g["pressures_Pa"][0], g["gap_mm"], *g["total_Pa_m3_s"], *g["sccm"], *g["pumping_l_s_at_5Pa"], g["pressures_Pa"][1], g["force_on_wafer_N"], *g["plate_K"]), "",
         "**The twelve work packages as they stand: %d of %d without a design.**" % (R["counts"]["without_a_design"], R["counts"]["packages"]), "", "| Package | What the claim asks now | What exists | What a design would take |", "|---|---|---|---|",
         "| Mirror heaters | seven zones a mirror, three of them leaf-shaped; %.1f W carried at the end of life; each zone steady to %.1f mW (%.2f%%); the pattern placed to %d um | patents and a review describe infrared heating by zones; no power, steadiness or accuracy | an infrared source and optics that paint a leaf to %d um; a power reference; a reading of each zone; a bound on stray infrared |" % (H["end"]["carried_W"], H["end"]["zone_mW"], H["end"]["zone_percent"], H["end"]["heater_may_move_um"][0], H["end"]["heater_may_move_um"][0]),
         "| Knowing each mask's light, zone by zone | to %.2f%% (%.2f%% fresh) | makers describe a heating model fed by the mask's diffraction pattern; no accuracy | a sensor of the light each zone receives from each mask, or temperature feedback zone by zone in its place |" % (H["end"]["know_linear_percent"], H["fresh"]["know_linear_percent"]),
         "| Cooling under the mirror surfaces | heat removed 15 mm down in laminar flow; the glass held to %d mK of its zero-expansion temperature | the hand numbers above | a thermometer in the glass; a header; a channel layout modelled in three dimensions; flow shaking measured |" % H["end"]["trim_mK"],
         "| Vibration isolation | image motion from the floor 0.08 nm or less | air mounts of 0.5 Hz are reported practice; the model then asks mirror carriers at %d to %d Hz | a frame layout and a measured floor |" % (I["isolation"]["Q 3"], I["isolation"]["Q 10"]),
         "| Illuminator | steers into a leaf dipole and into four poles, each a fifth of the pupil, without loss, and passes %.0f%% (%.1f%% for a fifth to spare; %.1f%% bare need) | the makers report no loss down to a fifth of the pupil; no transmission figure | a facet layout, traced; whether facet images can fill a leaf |" % (I["illuminator"]["allocation_percent"], I["illuminator"]["for_a_fifth_percent"], I["illuminator"]["bare_need_percent"]),
         "| The fine stage's force, and the tables' gain inside a lot | no more than %.0f ppm of force varying with position; gain drifting no more than 100 ppm in a lot | the hand numbers above | a motor force map; a cable-slab stiffness; a thermal design of the motor |" % f["allowed_ppm"],
         "| An instrument for device patterns | unlike printed patterns read to %.1f-%.1f nm at 17 places, both directions | electron-microscope overlay after etch, under 0.4 nm in one abstract | its accuracy between unlike patterns shown on these patterns |" % tuple(I["sem"]),
         "| Mask writing, and a corrector after it | both masks of a pair within %.2f nm at the mask, with a deliberate profile at 17 places written into one | a 2025 writer: %.2f nm (3 sigma) | a writer shown to place a deliberate profile; a registration tool to check it |" % (I["writer"]["limit_nm"], I["writer"]["on_file_nm"]),
         "| The image read through the optics | a running average of the last %d wafers at the published %.2f nm; a fifth to spare needs one reading good to %.2f nm (%.1f times finer) or frame drift %.2f of its bounds | one published figure, for another kind of machine | an image sensor, or a frame whose states take four lots or more to swing |" % (I["reading"]["wafers"], I["reading"]["published_nm"], I["reading"]["one_reading_nm"], I["reading"]["gap"], I["reading"]["frame_factor"]),
         "| Contamination | one part in a hundred of reflectivity a mirror over 30,000 hours; no more than 1 particle of 52 nm added to the mask per 10,000 wafers; no pellicle | the maker's reported figures, taken as requirements | a vacuum and purge design; the hydrogen flows, the plates' leak among them |",
         "| Changing the pole setting; lots | two settings, changed between lots; the light must return to its heater zones within %d um on the first mirror, about a thousandth of the pupil's radius | the maker's illuminator changes setting by tilting facets; no time or repeatability | a facet actuator with that repeatability; the time a change takes |" % H["end"]["heater_may_move_um"][0],
         "| Dose | %.2f%% (3 sigma) over the %.1f ms a point spends in the strip (%d pulses), from the source's own control loop | the maker: 0.2%% at 40 W (2013), 'capable of' under 0.5%% (2017), fields 'meeting dose spec' at 250 W with the value not stated; another maker: %s | the source maker's figure at 370 to 415 W over that window; or a higher pulse rate; or a slower scan |" % (d["source_may_be_percent"], d["window_ms"], d["pulses"], d["read_this_run"])]
    return "\n".join(L)
if __name__ == "__main__":
    R = build(); R["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest(); json.dump(R, open(HERE + '/hand20.results.json', 'w'), indent=1, sort_keys=True)
    print(table(R)); print("\nvalidation: %s" % ("ALL PASS" if R["validation_ok"] else "FAIL")); sys.exit(0 if R["validation_ok"] else 1)
