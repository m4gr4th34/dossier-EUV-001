#!/usr/bin/env python3
"""The TENTH referee's own tamper test of blueprint/consistency.py, kept as the referee wrote it (chain 8 run 6, 2026-12-11) so
that the list of changes is on file. It makes single plausible changes, one at a time, to the CURRENT part of BLUEPRINT.md,
and counts how many consistency.py catches. On v1.5 as refereed: 30 of 60 caught (the drafter's rerun on the referee's copy gave the same).

IT EDITS FILES IN PLACE AND RESTORES THEM, so it runs ONLY on a throw-away copy of the repository:
    cp -r <repo> /tmp/copy && python3 blueprint/referee/tenth_tamper.py /tmp/copy/blueprint
It refuses any path that is not under the system's temporary directory. The only edits made to the referee's text are this header, the path taken
from the command line with that guard, and where the results file is written (beside the copy)."""
import os, sys
if len(sys.argv) != 2: sys.exit(__doc__)
BP = os.path.abspath(sys.argv[1])
import tempfile
if not os.path.realpath(BP).startswith(os.path.realpath(tempfile.gettempdir()) + os.sep): sys.exit("refused: %s is not under the temporary directory; run on a copy made there" % BP)
OUT = os.path.join(BP, "..", "..")
import subprocess, sys, os, json
F = BP + '/BLUEPRINT.md'; G = BP + '/BUILD_TESTS.md'
orig = open(F, encoding='utf-8').read(); origG = open(G, encoding='utf-8').read()
cut = orig.index('\n## History')
cur, hist = orig[:cut], orig[cut:]
C = [  # (kind, where, old, new)
 ("claim figure", "claim block", "expected within 0.870 nm of each other", "expected within 0.780 nm of each other"),
 ("claim figure", "claim block", "+37.9% and +47.1% to spare (E48)", "+39.7% and +47.1% to spare (E48)"),
 ("claim figure", "claim block", "re-zeroed at every wafer, 1.123 nm (+19.8%: not a fifth)", "re-zeroed at every wafer, 1.023 nm (+26.9%)"),
 ("claim figure", "claim block", "125.2-128.2 at the design level", "130.2-133.2 at the design level"),
 ("claim figure", "claim block", "The ceiling is 13.6-19.3% above", "The ceiling is 20.6-24.3% above"),
 ("claim figure", "claim block", "dose 0.413 of 0.5% (+17.4%: not a fifth)", "dose 0.393 of 0.5% (+21.4%)"),
 ("claim rule removed", "claim block", " the same mask, or masks of equal light, at the same dose;", ""),
 ("claim figure", "claim block", "18 of the budget's 31 rows are allowances", "8 of the budget's 31 rows are allowances"),
 ("status figure", "status", "it came to 1.123 nm, +19.8% under 1.4 nm: not a\n  fifth", "it came to 1.103 nm, +21.2% under 1.4 nm: a\n  fifth"),
 ("status figure", "status", "it is expected at 0.870 nm along the scan\n  and 0.740 nm across it", "it is expected at 0.770 nm along the scan\n  and 0.740 nm across it"),
 ("status count", "status", "**Fifteen labels were lowered**", "**Five labels were lowered**"),
 ("status count", "status", "which it caught 52", "which it caught 92"),
 ("status figure", "status", "the dose budget keeps 17.4%.**", "the dose budget keeps 27.4%.**"),
 ("status count", "status", "**Seven things have a requirement and no design**", "**Two things have a requirement and no design**"),
 ("requirement", "requirement table", "the same wafer table (U9) | 1.4 nm |", "the same wafer table (U9) | 1.6 nm |"),
 ("requirement", "requirement table", "the machine differs (U9) | 2.0 nm |", "the machine differs (U9) | 2.4 nm |"),
 ("requirement", "requirement table", "| 2.5 nm of the 3.5 nm needed on the finished wafer |", "| 2.9 nm of the 3.5 nm needed on the finished wafer |"),
 ("requirement", "requirement table", "| To spare in every budget | a fifth |", "| To spare in every budget | a tenth |"),
 ("requirement", "requirement table", "| Wafers per hour, a layer at 20 mJ/cm2 | 130 |", "| Wafers per hour, a layer at 20 mJ/cm2 | 120 |"),
 ("requirement", "requirement table", "| Source | 360 W |", "| Source | 300 W |"),
 ("label", "requirement ledger line", "U9 (OPEN-UNVERIFIED: the overlay requirement)", "U9 (OPEN-CAVEATED: the overlay requirement)"),
 ("requirement", "guard paragraph", "(1.046 and 1.177 nm, kept in every table", "(1.146 and 1.177 nm, kept in every table"),
 ("label", "claim preface", "(OPEN-UNVERIFIED: the claim as a position)", "(OPEN-CAVEATED: the claim as a position)"),
 ("judgement figure", "judgements paragraph", "the figure is 1.008 nm (+28.0% under 1.4 nm)", "the figure is 0.908 nm (+35.1% under 1.4 nm)"),
 ("judgement text", "judgements paragraph", "slow state covers a fifth of its per-lot bound", "slow state covers a tenth of its per-lot bound"),
 ("text", "may-not-be-said table", "the mass condition is withdrawn; the tables", "the mass condition is kept; the tables"),
 ("P-score", "proposal table, drafter v1.5", "| **NOT MET, in the drafter's reading.** Seven things have a requirement and no design:", "| **MET, in the drafter's reading.** Seven things have a requirement and no design:"),
 ("P-score", "proposal table, drafter v1.5", "| **Not claimed.** The claim, the design point, the budgets", "| **MET.** The claim, the design point, the budgets"),
 ("P-score", "proposal table, ninth referee", "| **NOT MET.** Overlay is 7.3% / 6.0% over the recorded", "| **MET.** Overlay is 7.3% / 6.0% over the recorded"),
 ("P-score", "proposal table, ninth referee", "| **MET.** Limits are stated. To add: both layers on the same wafer table", "| **NOT MET.** Limits are stated. To add: both layers on the same wafer table"),
 ("P-table figure", "proposal table, drafter v1.5", "with two judgements refused the overlay keeps 10.2%", "with two judgements refused the overlay keeps 20.2%"),
 ("P-score", "proposal table, drafter v1.5", "| **NOT YET RUN on v1.5.** The tenth pass is the next step", "| **MET.** The tenth pass found no contradiction"),
 ("A-score", "acceptance table", "| FAIL — a count of reflections gives 1.2-1.8%", "| PASS — a count of reflections gives 1.2-1.8%"),
 ("A-table figure", "acceptance table", "0.83 of 1.05 nm on one machine (21%), which the sixth pass", "0.73 of 1.05 nm on one machine (30%), which the sixth pass"),
 ("design-table figure", "design table", "| 0.096 / 0.048 nm at the mean plus three standard deviations |", "| 0.066 / 0.048 nm at the mean plus three standard deviations |"),
 ("design-table figure", "design table", "| every mirror carrier resonant at 1393 Hz or above with the isolators' corner at 1.5 Hz |", "| every mirror carrier resonant at 993 Hz or above with the isolators' corner at 1.5 Hz |"),
 ("design-table figure", "design table", "| seven, heat removed 15 mm down; each steady to 3.0 mW;", "| seven, heat removed 15 mm down; each steady to 30 mW;"),
 ("budget-table figure", "budgets block", "| Wavefront, 10 rows | 0.236 nm | 0.30 nm | +21.2% |", "| Wavefront, 10 rows | 0.226 nm | 0.30 nm | +24.7% |"),
 ("budget-table figure", "wavefront rows", "counted twice | 0.171 |", "counted twice | 0.151 |"),
 ("budget-table figure", "overlay budget of record", "| mask seating | mask height, 11 nm at the mask | ALLOWANCE | 0.190 / 0.080 |", "| mask seating | mask height, 11 nm at the mask | ALLOWANCE | 0.150 / 0.080 |"),
 ("budget-table figure", "cases table", "| 1.490-1.498 | - | 2.0 nm | +25.1% to +25.5% |", "| 1.290-1.298 | - | 2.0 nm | +35.1% to +35.5% |"),
 ("budget prose", "overlay budget intro", "noise counts 1.41 times, a slow state held inside a bound up to twice", "noise counts 1.41 times, a slow state held inside a bound up to 1.41 times"),
 ("budget prose figure", "two machines paragraph", "is expected at 1.1-1.3 nm on its own (E28)", "is expected at 0.1-0.3 nm on its own (E28)"),
 ("package figure", "work packages", "gain identified to 5 ppm before each lot", "gain identified to 50 ppm before each lot"),
 ("sheet figure", "sheet: source", "- **Numbers:** 360 W in band at the doorway available", "- **Numbers:** 460 W in band at the doorway available"),
 ("sheet figure", "sheet: wafer table", "10 ms allowed for jerk and 16 ms for settling (G13)", "10 ms allowed for jerk and 26 ms for settling (G13)"),
 ("sheet figure", "sheet: sensor frame", "mirror sensors 4 pm (G8); tables to 0.06 nm", "mirror sensors 8 pm (G8); tables to 0.06 nm"),
 ("sheet figure", "sheet: projection optics", "mid-scale roughness of 0.098 nm (E22)", "mid-scale roughness of 0.198 nm (E22)"),
 ("sheet figure", "sheet: wafer clamp", "Burl heights to 2.6 nm over 5 mm (E26)", "Burl heights to 6.2 nm over 5 mm (E26)"),
 ("sheet figure", "sheet: mask", "pattern height within 11 nm (E26)", "pattern height within 21 nm (E26)"),
 ("sheet figure", "sheet: dose/system", "- **Numbers:** 167 pulses per point at 0.30 m/s", "- **Numbers:** 267 pulses per point at 0.30 m/s"),
 ("sheet figure", "sheet: vacuum", "Hydrogen transmits 97% over 5 m", "Hydrogen transmits 87% over 5 m"),
 ("sheet figure", "sheet: mirror mounts", "each steady to 3.0 mW, with each mask's light in each zone known to 0.69%", "each steady to 3.0 mW, with each mask's light in each zone known to 1.69%"),
 ("sheet figure", "sheet: illuminator", "geometric efficiency 66% or more for either", "geometric efficiency 56% or more for either"),
 ("walls figure", "metrology walls", "24 of the 32 build tests stop at one of these 10 walls", "14 of the 32 build tests stop at one of these 10 walls"),
 ("walls figure", "metrology walls", "steady to 4 pm over 11.5 minutes in vacuum", "steady to 40 pm over 11.5 minutes in vacuum"),
 ("walls figure", "walls", "a factor of 1.4-3 between a reflection count", "a factor of 1.1-1.3 between a reflection count"),
 ("rung-2 figure", "rung 2", "steepness of 2.1-2.3 and 13 nm lines 1.2-1.9", "steepness of 2.6-2.8 and 13 nm lines 1.2-1.9"),
 ("label", "rung 2", "(E12, OPEN-UNVERIFIED)", "(E12, OPEN-CAVEATED)"),
 ("text", "title", "v1.5-candidate", "v1.5 - PROPOSED"),
]
def run():
    p = subprocess.run([sys.executable, 'consistency.py'], cwd=BP, capture_output=True, text=True, timeout=300)
    fails = [l for l in p.stdout.split('\n') if l.startswith('FAIL')]
    return p.returncode, fails
res = []
try:
    rc0, f0 = run(); assert rc0 == 0, (rc0, f0[:3])
    for kind, where, old, new in C:
        n = cur.count(old)
        if n != 1: res.append(dict(kind=kind, where=where, old=old, status='SKIPPED: found %d times' % n)); print('SKIP', n, old[:60]); continue
        open(F, 'w', encoding='utf-8').write(cur.replace(old, new) + hist)
        rc, fails = run()
        res.append(dict(kind=kind, where=where, old=old, new=new, caught=bool(rc != 0 or fails), n_fail=len(fails), first=(fails[0][:160] if fails else '')))
        print(('CAUGHT' if (rc or fails) else 'MISSED'), '|', kind, '|', where, '|', old[:50], '->', new[:40], flush=True)
finally:
    open(F, 'w', encoding='utf-8').write(orig)
rc, _ = run(); assert rc == 0
json.dump(res, open(os.path.join(OUT, 'tenth_tamper_results.json'), 'w'), indent=1)
done = [r for r in res if 'caught' in r]
print('\nCAUGHT %d of %d' % (sum(r['caught'] for r in done), len(done)))
import collections
by = collections.defaultdict(lambda: [0, 0])
for r in done: by[r['kind']][0] += r['caught']; by[r['kind']][1] += 1
for k, v in by.items(): print('  %-22s %d of %d' % (k, *v))
