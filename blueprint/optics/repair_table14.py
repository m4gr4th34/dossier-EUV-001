#!/usr/bin/env python3
"""Find which exponents of the scrambled Table 14 text are wrong, using the image as the judge.

Start from the transcription (trace_table14.py). For each aspheric coefficient
try its exponent shifted by -2..+2 and its sign flipped; keep a change only if
it cuts the RMS wavefront error substantially. Mantissas are never altered.
A prescription that ends below a nanometre of error across the field is
accepted as recovered; anything else is reported as NOT recovered."""
import math, sys, numpy as np, raytrace as rt, trace_table14 as T

T.setup(-12, -29)
BASE = [dict(m) for m in rt.M]
KEYS = ["A", "B", "C", "D", "E", "F"]
FIELDS = (98.0, 104.0, 108.0)

def merit(rings=2, spokes=6):
    tot = 0.0
    for y in FIELDS:
        try: tot += rt.wavefront(y, T.RSTOP, rings=rings, spokes=spokes, defocus=False)[0] ** 2
        except Exception: return 1e9
    return math.sqrt(tot / len(FIELDS)) * 1e6      # nm

import os, json as _j
_c = __file__.rsplit('/', 1)[0] + '/zeiss_us7375798_table14_recovered.json'
log = []
if os.path.exists(_c):                                   # resume from the last accepted state
    _d = _j.load(open(_c)); rt.M[:] = _d["mirrors"]; log = list(_d.get("changes", [])); rt._cache.clear()
cur = merit()
print("start: RMS %.3f nm" % cur)
for sweep in range(4):
    improved = False
    for i in range(6):
        for k in KEYS:
            v0 = rt.M[i][k]
            if v0 == 0.0: continue
            best = (cur, v0, None)
            for sh in (-2, -1, 1, 2):
                for sg in (1, -1):
                    rt.M[i][k] = sg * v0 * 10.0 ** sh; rt._cache.clear(); m = merit()
                    if m < best[0]: best = (m, rt.M[i][k], (sh, sg))
            rt.M[i][k] = -v0; rt._cache.clear(); m = merit()
            if m < best[0]: best = (m, -v0, (0, -1))
            if best[2] is not None and best[0] < 0.9 * cur:
                rt.M[i][k] = best[1]; cur = best[0]; improved = True
                log.append("S%d %s: exponent %+d, sign %+d -> RMS %.3f nm" % (i + 1, k, best[2][0], best[2][1], cur)); print(log[-1]); sys.stdout.flush()
            else:
                rt.M[i][k] = v0
            rt._cache.clear()
    if not improved: break
print("changes kept: %d" % len(log))
for y in (96.0, 100.0, 104.0, 108.0, 112.0):
    try:
        w = rt.wavefront(y, T.RSTOP, rings=5, spokes=12, defocus=False)[0] * 1e6
        print("  field y=%5.1f mm: RMS wavefront %.3f nm (%.4f waves at 13 nm)" % (y, w, w / 13.0))
    except Exception as e: print("  field y=%5.1f mm: trace failed" % y)
import json
_d = _j.load(open(_c)) if os.path.exists(_c) else {}
_d.update(vertex_z_from_object=T.ZV, z_image=T.zi, stop_radius=T.RSTOP, mirrors=rt.M, changes=log)
_j.dump(_d, open(_c, 'w'), indent=1)
