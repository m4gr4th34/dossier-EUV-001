#!/usr/bin/env python3
"""The drafter's own tamper test of consistency.py (chain 9 run 6, ledger E56; widened in run 7 for version 1.6, ledger E57).
Not the referee's: theirs are in referee/.

It copies the repository to a throw-away folder, and there changes ONE number on ONE line at a time in the places a builder
reads, and counts how often consistency.py notices. The surfaces are those of the CURRENT part of BLUEPRINT.md (everything
before History; since chain 10 run 7 that is version 1.7, whose blocks are tagged 'V17 ...') and of BUILD_TESTS.md:
  (a) the prose of the section 'The requirement' of version 1.6 (it was the requirement section of version 1.5 in run 6;
      that run's counts are kept in referee/tamper17.run6.results.json);
  (b) the table of the requirement as it stands (between REQ17 BEGIN / END);
  (c) the 'Numbers' line of each specification sheet - its first number, then its last;
  (d) the 'Pass' line of each build test in BUILD_TESTS.md - its first number, then its last;
  (e) the status; (f) the claim and its judgements; (g) the proposal table, the first number of each row (it lies in the
  newest referee's column since the eleventh review) and (m) the first number of the drafter's column for version 1.6; (h) the acceptance table; (i) the design point; (j) the budgets and the 34 overlay rows;
  (k) the twelve work packages - for (e) to (k) the first number of each line; (n) the eleventh referee's list as answered
      and the list of what nobody publishes - the last number of each line;
  (l) every line written by hand (the introduction, the proposal test with the earlier referees' columns, section notes, the
      walls, the second rung) - its last number.
The public chapter page and the ledger rows are NOT surfaces here: how much of them the checker guards is measured in
process by pubcheck17.measure (chain 10 run 6), and it is a minority of their numbers.
Numbers inside dates and ledger ids are left alone; a line with no other number is skipped. Nothing in the repository is
edited. Writes tamper17.results.json beside this script. Run: python3 tamper17.py (about six minutes)."""
import os, re, sys, json, shutil, subprocess, tempfile, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
NUM = re.compile(r"(?<![A-Za-z0-9.\-])(\d+(?:\.\d+)?)(?![0-9]*-\d\d)(?![A-Za-z0-9])")
def change(tok):
    d = tok[-1]; return tok[:-1] + str((int(d) + 3) % 10)
def variants(line, which):
    ms = [m for m in NUM.finditer(line)]
    if not ms: return None
    m = ms[0] if which == "first" else ms[-1]; return line[:m.start(1)] + change(m.group(1)) + line[m.end(1):]
def cell_variant(line, k):
    """The first number of the k-th cell of a table row, changed."""
    c = line.split("|"); v = variants(c[k], "first") if k < len(c) else None
    if v is None: return None
    c[k] = v; return "|".join(c)
SELF = "tamper17.results.json was written by the present tamper17.py"
def run(bp):
    """True if consistency.py notices something. Its complaint that THIS script's results file is stale (true whenever this script has
    just been changed, until this run has rewritten the file) is not counted: the results file is never written by hand to quiet it."""
    p = subprocess.run([sys.executable, "consistency.py"], cwd=bp, capture_output=True, text=True, timeout=300)
    fails = [l for l in p.stdout.split("\n") if l.startswith("FAIL")]
    return any(SELF not in l for l in fails) or (p.returncode != 0 and not fails)
def main():
    tmp = tempfile.mkdtemp(prefix="tamper17_"); dst = os.path.join(tmp, "repo")
    shutil.copytree(ROOT, dst, ignore=shutil.ignore_patterns(".git", "node_modules", "katex", "__pycache__", "*.html", "figures", "chapters", "live", "timestamps"))
    os.makedirs(os.path.join(dst, "editions"), exist_ok=True); shutil.copy(os.path.join(ROOT, "editions", "chapter-2.source.html"), os.path.join(dst, "editions"))      # consistency.py reads the chapter page since chain 10 run 6
    bp = os.path.join(dst, "blueprint"); F, G = os.path.join(bp, "BLUEPRINT.md"), os.path.join(bp, "BUILD_TESTS.md"); B, T = open(F, encoding="utf-8").read(), open(G, encoding="utf-8").read()
    assert not run(bp), "the copy does not pass before any change"
    cur = B[:B.index("## History")]
    def lines_between(text, a, b): i = text.index(a); return text[i:text.index(b, i)].split("\n")
    def block(tag): return [l for l in lines_between(cur, "<!-- %s BEGIN" % tag, "<!-- %s END -->" % tag)[1:] if l.strip()]
    req = lines_between(cur, "## The requirement, as it stands for version 1.7\n", "## What v1.7 claims"); tab = set(lines_between(cur, "<!-- REQ17 BEGIN", "<!-- REQ17 END -->"))
    sys.path.insert(0, os.path.join(bp, "budget")); import claim17 as C17; hw = set(C17.handwritten(cur).split("\n")); prow = [l for l in cur.split("\n") if re.match(r"\| P[1-6] \|", l)]
    hd = [l for l in cur.split("\n") if l.startswith("| # | Proposal condition |")][0].split("|"); k16 = [i for i, x in enumerate(hd) if x.strip().startswith(C17.COL17)][0]
    hand = [l for l in cur.split("\n") if l in hw and l.strip() and not l.startswith("<") and not l.startswith("|---")] + prow      # a proposal row's last number lies in an earlier column, kept as the record
    surfaces = [("a. the requirement's prose", F, B, [l for l in req if l.strip() and l not in tab and not l.startswith("<!--") and not l.startswith("## ")], ("first",)),
                ("b. the requirement as it stands", F, B, [l for l in lines_between(cur, "<!-- REQ17 BEGIN", "<!-- REQ17 END -->")[1:] if l.startswith("| ") and not l.startswith("|---")], ("first",)),
                ("c. the sheets' numbers", F, B, [l for l in lines_between(cur, "<!-- SPEC SHEETS BEGIN", "<!-- SPEC SHEETS END -->") if l.startswith("- **Numbers:**")], ("first", "last")),
                ("d. the build tests' pass marks", G, T, [l for l in T.split("\n") if l.startswith("- **Pass:**")], ("first", "last")),
                ("e. the status", F, B, block("V17 STATUS"), ("first",)),
                ("f. the claim and its judgements", F, B, block("V17 CLAIM") + block("V17 JUDGE"), ("first",)),
                ("g. the proposal table, the first number of each row", F, B, prow, ("first",)),
                ("m. the drafter's column of the proposal table for version 1.7", F, B, prow, ("cell16",)),
                ("h. the acceptance table", F, B, [l for l in block("V17 ACCEPT") if l.startswith("| A")], ("first",)),
                ("i. the design point", F, B, [l for l in block("V17 DESIGN") if not l.startswith("|---")][1:], ("first",)),
                ("j. the budgets and the overlay rows", F, B, [l for l in block("V17 BUDGETS") + block("V17 OVERLAY") if l.startswith("| ") and not l.startswith("|---")], ("first",)),
                ("k. the twelve work packages", F, B, [l for l in block("V17 PACKAGES") if l.startswith("| ") and not l.startswith("|---")][1:], ("first",)),
                ("n. the eleventh referee's list answered, and what nobody publishes", F, B, [l for l in block("V17 MAYNOT") if not l.startswith("|---")][1:] + block("V17 UNPUBLISHED"), ("last",)),
                ("l. what is written by hand", F, B, hand, ("last",))]
    out = {}
    try:
        for name, path, text, lines, whiches in surfaces:
            tried = caught = 0; missed = []
            for l in lines:
                for w in whiches:
                    v = cell_variant(l, k16) if w == "cell16" else variants(l, w)
                    head = cur if path == F else text                      # a line of BLUEPRINT.md is changed in the current part only: History may hold a copy of it
                    if v is None or v == l or head.count(l) != 1: continue
                    open(path, "w", encoding="utf-8").write(text.replace(l, v, 1) if path == F and text.index(l) < len(cur) else text.replace(l, v)); c = run(bp); tried += 1; caught += c
                    if not c: missed.append(l[:90])
            open(path, "w", encoding="utf-8").write(text); out[name] = dict(tried=tried, caught=caught, missed=missed); print("%-40s caught %d of %d" % (name, caught, tried), flush=True)
    finally: shutil.rmtree(tmp, ignore_errors=True)
    out["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest()
    json.dump(out, open(os.path.join(HERE, "tamper17.results.json"), "w"), indent=1, sort_keys=True)
if __name__ == "__main__": main()
