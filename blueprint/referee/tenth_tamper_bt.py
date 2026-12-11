#!/usr/bin/env python3
"""The TENTH referee's own tamper test of blueprint/consistency.py, kept as the referee wrote it (chain 8 run 6, 2026-12-11) so
that the list of changes is on file. It makes single plausible changes, one at a time, to the pass marks in BUILD_TESTS.md,
and counts how many consistency.py catches. On v1.5 as refereed: 3 of 10 caught.

IT EDITS FILES IN PLACE AND RESTORES THEM, so it runs ONLY on a throw-away copy of the repository:
    cp -r <repo> /tmp/copy && python3 blueprint/referee/tenth_tamper_bt.py /tmp/copy/blueprint
It refuses any path that is not under the system's temporary directory. The only edits made to the referee's text are this header, the path taken
from the command line with that guard, and where the results file is written (beside the copy)."""
import os, sys
if len(sys.argv) != 2: sys.exit(__doc__)
BP = os.path.abspath(sys.argv[1])
import tempfile
if not os.path.realpath(BP).startswith(os.path.realpath(tempfile.gettempdir()) + os.sep): sys.exit("refused: %s is not under the temporary directory; run on a copy made there" % BP)
OUT = os.path.join(BP, "..", "..")
import subprocess, sys, json
G = BP + '/BUILD_TESTS.md'
orig = open(G, encoding='utf-8').read()
C = [("BT-10 pass mark", "no more than 0.222 nm along the scan and 0.228 nm after the sideways step", "no more than 0.322 nm along the scan and 0.228 nm after the sideways step"),
     ("BT-20 pass mark", "at least 138.0 wafers/hour. At 1.30 W", "at least 128.0 wafers/hour. At 1.30 W"),
     ("BT-21 pass mark (strict)", "Identical layers of 17 nm lines: 1.05 nm or less", "Identical layers of 17 nm lines: 1.50 nm or less"),
     ("BT-21 half-dose mark", "is no larger than 0.14 nm anywhere in the field", "is no larger than 0.24 nm anywhere in the field"),
     ("BT-26 pass mark", "by no more than 0.09 nm, sensor included", "by no more than 0.19 nm, sensor included"),
     ("BT-28 pass mark", "Fine-line offset repeatable to 0.04 nm and the scale across the scan to 0.05 nm", "Fine-line offset repeatable to 0.14 nm and the scale across the scan to 0.05 nm"),
     ("BT-31 pass mark (a)", "no more than 5 ppm at three standard deviations", "no more than 50 ppm at three standard deviations"),
     ("BT-31 pass mark (c)", "differ by no more than 0.28 nm along the scan and 0.22 nm across it", "differ by no more than 0.38 nm along the scan and 0.22 nm across it"),
     ("BT-06 pass mark", "placement along the scan is 0.28 nm or less", "placement along the scan is 0.48 nm or less"),
     ("walls count", "24 of the 32 tests need a measurement", "4 of the 32 tests need a measurement")]
def run():
    p = subprocess.run([sys.executable, 'consistency.py'], cwd=BP, capture_output=True, text=True)
    return p.returncode, [l for l in p.stdout.split('\n') if l.startswith('FAIL')]
res = []
try:
    for k, old, new in C:
        n = orig.count(old)
        if n != 1: print('SKIP', n, k); continue
        open(G, 'w', encoding='utf-8').write(orig.replace(old, new)); rc, f = run(); res.append((k, bool(rc or f))); print('CAUGHT' if (rc or f) else 'MISSED', k)
finally: open(G, 'w', encoding='utf-8').write(orig)
print(sum(c for _, c in res), 'of', len(res)); json.dump(res, open(os.path.join(OUT, 'tenth_tamper_bt_results.json'), 'w'))
