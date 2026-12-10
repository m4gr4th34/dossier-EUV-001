#!/usr/bin/env python3
"""Chapter 2, chain 6 run 8 (ledger E36): THE DRAFTER'S RERUNS OF THE EIGHTH REFEREE PASS'S MAJOR FINDINGS THAT ARE ARITHMETIC.

Finding 2: how far the margin of the claimed pair (17 nm lines over contacts at a pitch of 54 nm) under the PROPOSED useful target
           depends on which rows are taken to share a cause, on the target chosen, and on how the fixed term is added.
Finding 3: the totals for 17 nm lines over a coarse feature when the feature is placed by its printed edges (imaging/edge17.py)
           instead of by the local slope of the wavefront (imaging/pair17.py).
Finding 4: what the illuminator may fall to before 130 wafers/hour is lost, with the whole source reserve spent.
Finding 6: figures of v1.2's machine still standing in the generated build tests (counted in the text, nothing changed).
Nothing here changes a budget row or a target. Writes eighth17.results.json."""
import sys, os, math, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import overlay17 as OV, usecase17 as UC
def spare(total, target): return 100 * (1 - total / target)
def main():
    RES = {}; ok = True
    P = json.load(open(HERE + "/../imaging/pair17.results.json")); E = json.load(open(HERE + "/../imaging/edge17.results.json")); U = json.load(open(HERE + "/usecase17.results.json")); PT = json.load(open(HERE + "/point17.results.json"))
    full = list(OV.ROWS) + UC.NEW; S1, U1 = OV.TARGET_ONE, OV.TARGET_USEFUL_ONE
    fx = sorted(3 * P[k]["under_17nm_lines"]["contacts at 54 nm pitch"]["lin"] for k in ("f2", "f3"))
    G = dict(OV.GROUPS); Gt = dict(G); Gt.update(UC.TABLES)
    Gh = dict(G); Gh["frame temperature (mirror drift and frame)"] = ("mirror drift", "frame drift", "alignment sensor to image")
    Gm = dict(Gh); Gm["mask height and clamping"] = ("mask height", "mask clamping")
    Ga = dict(Gm); Ga.update(UC.TABLES)
    print("VALIDATION"); base = OV.grouped(full, G); t1 = abs(base - 1.079) < 0.001 and abs(math.hypot(base, fx[0]) - U["totals"]["one_contacts_lin"]["nm"][0]) < 0.001 and abs(math.hypot(base, fx[1]) - U["totals"]["one_contacts_lin"]["nm"][1]) < 0.001; ok &= t1
    print("1. the changing part (%.3f nm) and the claimed pair's totals (%.3f-%.3f nm) on file are reproduced -> %s" % (base, math.hypot(base, fx[0]), math.hypot(base, fx[1]), "PASS" if t1 else "FAIL"))
    print("\nFINDING 2. 17 nm lines over contacts at 54 nm pitch, one machine, along the scan (nm; to spare against 1.5 nm / against the strict 1.046)"); RES["finding2"] = {}
    def case(key, label, ch, target=U1, linear=False):
        a, b = ((ch + fx[0], ch + fx[1]) if linear else (math.hypot(ch, fx[0]), math.hypot(ch, fx[1]))); r = dict(changing=round(ch, 3), nm=[round(a, 3), round(b, 3)], spare=[round(spare(b, target), 1), round(spare(a, target), 1)], strict=[round(spare(b, S1), 1), round(spare(a, S1), 1)], target=target); RES["finding2"][key] = r
        print("   %-86s changing %.3f -> %.3f-%.3f; %+.1f%% to %+.1f%% against %.1f; %+.1f%% to %+.1f%% strict" % (label, ch, a, b, r["spare"][0], r["spare"][1], target, r["strict"][0], r["strict"][1]))
    case("as_claimed", "as claimed (three groups)", base)
    case("tables", "the two tables grouped as well", OV.grouped(full, Gt))
    case("handover", "hand-over grouped with mirror drift and frame (one temperature)", OV.grouped(full, Gh))
    case("handover_clamp", "... and mask clamping grouped with mask height", OV.grouped(full, Gm))
    case("all", "... and the two tables grouped as well", OV.grouped(full, Ga))
    case("target_1p4", "as claimed, against 1.4 nm (the NXE:3400B's reported figure, U2)", base, target=1.4)
    case("linear", "as claimed, the fixed term added linearly instead of in quadrature", base, linear=True)
    worst = min(r["spare"][0] for r in RES["finding2"].values()); best = RES["finding2"]["as_claimed"]["spare"]
    print("   -> the 21-24%% holds only for the grouping chosen; over these readings the margin runs from %+.1f%% to %+.1f%%" % (worst, best[1]))
    print("\nFINDING 3. 17 nm lines over a coarse feature, one machine (fixed term 3 sigma after an offset and a rotation per layer; nm)"); RES["finding3"] = {}
    for key, label in (("coarse, by slope", "by the local slope (pair17.py's model; the first machines)"), ("coarse, by edges (675 nm slot)", "by the printed edges of a 675 nm slot"), ("coarse, by edges (135 nm slot)", "by the printed edges of a 135 nm slot")):
        f = sorted(3 * E[k]["under 17 nm lines: " + key]["lin"] for k in ("f2", "f3")); fb = sorted(3 * E[k]["under 17 nm lines: " + key]["bow"] for k in ("f2", "f3")); a, b = math.hypot(base, f[0]), math.hypot(base, f[1])
        RES["finding3"][key] = dict(fixed=[round(f[0], 3), round(f[1], 3)], fixed_bow=[round(fb[0], 3), round(fb[1], 3)], nm=[round(a, 3), round(b, 3)], strict=[round(spare(b, S1), 1), round(spare(a, S1), 1)], useful=[round(spare(b, U1), 1), round(spare(a, U1), 1)])
        print("   %-62s fixed %.2f-%.2f (%.2f-%.2f with a bow) -> %.3f-%.3f; %+.1f%% to %+.1f%% strict; %+.1f%% to %+.1f%% against 1.5" % (label + ":", f[0], f[1], fb[0], fb[1], a, b, spare(b, S1), spare(a, S1), spare(b, U1), spare(a, U1)))
    onfile = U["totals"]["one_coarse_lin"]["nm"]; e = RES["finding3"]["coarse, by edges (675 nm slot)"]
    print("   on file (the claim): %.3f-%.3f nm, 'outside both'. By the edges: %.3f-%.3f nm - over the strict target, INSIDE the proposed useful one with %.0f-%.0f%% to spare, under a fifth at the upper end" % (onfile[0], onfile[1], e["nm"][0], e["nm"][1], e["useful"][0], e["useful"][1]))
    RES["finding3"]["on_file"] = onfile; RES["finding3"]["per_nm"] = E["per_nm"]; RES["finding3"]["ratio"] = [E[k]["edges over slope, coarse, by edges (675 nm slot)"]["ratio_rms"] for k in ("f2", "f3")]
    print("\nFINDING 4. Light, with the whole reserve spent (1.56 W at the wafer)")
    m = PT["measure"]["reserve"]; fl = [66.15 / (1 + m["margin_W_best"] / 100), 66.15 / (1 + m["margin_W_worst"] / 100)]; RES["finding4"] = dict(margin_W=[m["margin_W_worst"], m["margin_W_best"]], illuminator_floor_percent=[round(fl[0], 1), round(fl[1], 1)], design_wph=[PT["measure"]["design"]["wph_worst"], PT["measure"]["design"]["wph_best"]])
    print("   to spare in watts %.1f-%.1f%% (under a fifth); the illuminator may pass %.1f-%.1f%% instead of its 66%% allocation before 130 wafers/hour is lost, and then nothing is left; at the design level %.1f-%.1f wafers/hour" % (m["margin_W_worst"], m["margin_W_best"], fl[0], fl[1], PT["measure"]["design"]["wph_worst"], PT["measure"]["design"]["wph_best"]))
    print("\nFINDING 6. The generated build tests, searched for v1.2's machine"); T = open(HERE + "/../BUILD_TESTS.md", encoding="utf-8").read(); RES["finding6"] = {}
    for key, needle in (("0.25 m/s", "0.25 m/s"), ("200 pulses", "200 pulses"), ("246 ms", "246 ms"), ("50 mm of glass or two spots", "two spots"), ("mark of 1.05 nm in BT-21", "1.05 nm"), ("0.30 m/s", "0.30 m/s"), ("167 pulses", "167 pulses"), ("18 mW", "18 mW"), ("1.5 Hz", "1.5 Hz"), ("69 mK", "69 mK")):
        RES["finding6"][key] = T.count(needle); print("   '%s' appears %d times" % (needle, T.count(needle)))
    RES["validation_ok"] = bool(ok); RES["script_sha256"] = hashlib.sha256(open(__file__, "rb").read()).hexdigest(); json.dump(RES, open(HERE + "/eighth17.results.json", "w"), indent=1, sort_keys=True)
    print("\nvalidation: %s" % ("ALL PASS" if ok else "FAIL")); return ok
if __name__ == "__main__": sys.exit(0 if main() else 1)
