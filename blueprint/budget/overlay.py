#!/usr/bin/env python3
"""Stage 9 (partial): roll up the overlay budget with what has been simulated so far.

Ten contributors, as in ledger B1. Where a simulation in blueprint/ gives a
value it replaces the equal-share allowance; the rest stay allowances, shown
with the hardware tolerance the ray traces convert them into. Reported both
ways the terms might add (ledger M5): independent (quadrature) and fully
correlated (plain sum). Scope: the simulated values carry all the scope notes
of E4 and E5; seven of ten terms have no model at all."""
import math
TARGET = 0.9; SHARE = TARGET / math.sqrt(10)
rows = [  # name, value or None (None = allowance), basis, tolerance note for rung 1 / rung 2
    ("wafer stage",      0.20, "simulated (E2, E4)",              "", ""),
    ("mask stage",       0.21, "simulated (E4), at wafer level",  "", ""),
    ("wafer alignment",  None, "allowance",                        "1 part in 17,000 of a 1.6 um signal (G2)", "same"),
    ("mask alignment",   None, "allowance",                        "", ""),
    ("wafer heating",    0.30, "simulated (E5): 2.5 mm plates + six-term correction", "", ""),
    ("mask heating",     None, "allowance",                        "0.13 nm/K at 5 ppb/K (H1)", "same"),
    ("mirror steadiness",None, "allowance, traced sensitivity",    "0.21 nrad and 0.14 nm per mirror (B5)", "0.31 nrad and 0.14 nm (D4)"),
    ("frame drift",      None, "allowance",                        "28 mK over 0.5 m at 20 ppb/K (B3)", "same"),
    ("wafer clamp",      None, "allowance",                        "", ""),
    ("mask height",      None, "allowance, traced angle",          "16 nm at 4 deg (G2)", "7 nm at 9.3 deg (D4)"),
]
vals = [SHARE if v is None else v for _, v, _, _, _ in rows]
rss = math.sqrt(sum(x * x for x in vals)); lin = sum(vals)
sim = sum(v * v for _, v, _, _, _ in rows if v is not None)
print("%-18s %6s  %-52s %-40s %s" % ("contributor", "nm", "basis", "rung 1 tolerance", "rung 2 tolerance"))
for (n, v, b, t1, t2), x in zip(rows, vals):
    print("%-18s %6.3f  %-52s %-40s %s" % (n, x, b, t1, t2))
print("\nquadrature total %.3f nm against %.1f (slack %.2f nm); plain sum %.2f nm" % (rss, TARGET, math.sqrt(TARGET ** 2 - rss ** 2), lin))
print("share of the budget (variance) that is simulated: %.0f%%" % (100 * sim / TARGET ** 2))
for name, hp in (("rung 1, 17 nm lines", 17.0), ("rung 2, 14.4 nm lines", 14.4)):
    t = hp / 5
    print("%s: a fifth of the line width allows %.2f nm = %.1f x the quadrature total, %.2f x the plain sum; tolerances loosen %.1f-fold" % (name, t, t / rss, t / lin, t / TARGET))
