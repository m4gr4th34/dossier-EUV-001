#!/usr/bin/env python3
"""Chapter 2, chain 5 run 6 (ledger E31): the drafter's rerun of the seventh referee pass, finding 5.
BLUEPRINT.md said heaters with a FIXED two-spot pattern 'cover' a 25%-clear mask of 17 nm lines and a 25%-clear mask of coarse
features. heat/mask17.py reached that by topping the heat map up POINT BY POINT to the reference map (np.maximum), which is a
heater that can lay down any amount anywhere. Here the same masks are given three heaters:
  pointwise   - mask17.py's model (should give zero where the mask puts no more light anywhere than the reference);
  one channel - ONE heater whose pattern is the reference's two spots in the reference's proportions, driven to restore the total
                absorbed power (and, as a best case, driven to whatever level gives the least error in fine-line placement);
  two channels- each pole's spot driven on its own to restore that spot's power.
The one-channel best case is scanned over 41 drive levels. Figures per mirror at the upper reference loads, then the six mirrors in quadrature: sharpness (nm RMS), 17 nm lines along the scan
(nm, offset and rotation removed), coarse feature across the scan (nm, offset and scale removed).
Run: python3 heater17.py (a minute). Writes heater17.results.json. Scope: everything of mask17.py's (loads of H5, steady state)."""
import sys, os, math, json, hashlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import mirror as MH, mask17 as MK
KEYS = ("wf", "lines", "lines_corr", "cross_shape")
def main():
    RES = {}
    ref_sp, ref_F = MK.mask_case("17 nm lines", 0.5); GREF = ref_F / 0.5
    print("reference mask: spots", [(round(o, 2), round(w, 4)) for o, w in ref_sp], "pole ratio %.2f : 1" % (min(w for _, w in ref_sp if w) / max(w for _, w in ref_sp)))
    for kind, f in (("17 nm lines", 0.25), ("coarse features", 0.25)):
        sp, F = MK.mask_case(kind, f); g = F / 0.5; ws = [w for _, w in sp if w]
        print("\n%s, %d%% clear: %.0f%% of the reference power; pole ratio %.2f : 1" % (kind, 100 * f, 100 * g / GREF, min(ws) / max(ws)))
        tot = {m: {k: 0.0 for k in KEYS} for m in ("pointwise", "one channel, total power restored", "one channel, best case for fine lines", "two channels")}; per = {}
        for name, a_mm, h_mm, Pl, Ph in MH.MIRRORS:
            hh, aa = h_mm * 1e-3, a_mm * 1e-3; X, Y, dx = MK.grid(hh, aa); Pref, Px = Ph * GREF, Ph * g; tz = MH.mirror(hh, aa, Pref)["tz"]
            qr = MK.pattern(hh, aa, ref_sp); qx = MK.pattern(hh, aa, sp); Wref = MK.shape(qr, dx, Pref, tz)
            def fig(mapW):          # mapW: absorbed W/m2
                Pt = float(mapW.sum() * dx * dx); d = MK.measures(MK.shape(mapW / Pt, dx, Pt, tz) - Wref, hh, aa); return {k: d[k] for k in KEYS}
            out = {}
            out["pointwise"] = fig(np.maximum(Pref * qr, Px * qx))
            out["one channel, total power restored"] = fig(Px * qx + (Pref - Px) * qr)
            best = None
            for c in np.linspace(0.0, 1.0, 41):
                d = fig(Px * qx + c * Pref * qr)
                if best is None or d["lines_corr"] < best[1]["lines_corr"]: best = (c, d)
            out["one channel, best case for fine lines"] = best[1]
            # two channels: each pole's spot restored to its reference power (the spots have the same shape for these masks)
            wr = dict(ref_sp); wx = dict(sp); add = np.zeros_like(qr)
            for off in wr:
                need = Pref * wr[off] / sum(wr.values()) - Px * wx.get(off, 0.0) / sum(wx.values())
                if need > 0: add += need * MK.pattern(hh, aa, [(off, 1.0)])
            out["two channels"] = fig(Px * qx + add)
            per[name] = {m: {k: round(v, 4) for k, v in d.items()} for m, d in out.items()}
            for m, d in out.items():
                for k in KEYS: tot[m][k] += d[k] ** 2
            if name == "M2": print("   second mirror alone: " + "; ".join("%s: sharpness %.3f, fine lines %.3f (%.3f before an offset and rotation), sideways %.3f" % (m, d["wf"], d["lines_corr"], d["lines"], d["cross_shape"]) for m, d in out.items()))
        for m in tot:
            t = {k: math.sqrt(v) for k, v in tot[m].items()}
            print("   six mirrors, %-38s sharpness %.3f nm (allowed 0.035), fine lines %.3f nm (row 0.11; %.3f before an offset and rotation), sideways shape %.3f nm (row 0.21)" % (m + ":", t["wf"], t["lines_corr"], t["lines"], t["cross_shape"]))
            tot[m] = {k: round(v, 3) for k, v in t.items()}
        RES["%s %d%%" % (kind, round(100 * f))] = dict(pole_ratio=round(min(ws) / max(ws), 3), six=tot, per_mirror=per)
    RES["reference_pole_ratio"] = round(min(w for _, w in ref_sp if w) / max(w for _, w in ref_sp), 3)
    RES["script_sha256"] = hashlib.sha256(open(__file__, 'rb').read()).hexdigest(); json.dump(RES, open(HERE + '/heater17.results.json', 'w'), indent=1, sort_keys=True)
if __name__ == "__main__": main()
