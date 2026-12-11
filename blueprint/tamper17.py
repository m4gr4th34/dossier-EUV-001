#!/usr/bin/env python3
"""The drafter's own tamper test of consistency.py (chain 9 run 6, ledger E56). Not the referee's: theirs are in referee/.

It copies the repository to a throw-away folder, and there changes ONE number on ONE line at a time, in four places a builder
reads, and counts how often consistency.py notices:
  (a) the requirement section of BLUEPRINT.md as the tenth referee read it;
  (b) the table of the requirement as it stands (between REQ17 BEGIN / END);
  (c) the 'Numbers' line of each specification sheet - its first number, then its last;
  (d) the 'Pass' line of each build test in BUILD_TESTS.md - its first number, then its last.
Numbers inside dates and ledger ids are left alone; a line with no other number is skipped. Nothing in the repository is
edited. Writes tamper17.results.json beside this script. Run: python3 tamper17.py (about three minutes)."""
import os, re, sys, json, shutil, subprocess, tempfile, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
NUM = re.compile(r"(?<![A-Za-z0-9.\-])(\d+(?:\.\d+)?)(?![0-9]*-\d\d)(?![A-Za-z0-9])")
def change(tok):
    d = tok[-1]; return tok[:-1] + str((int(d) + 3) % 10)
def variants(line, which):
    ms = [m for m in NUM.finditer(line)]
    if not ms: return None
    m = ms[0] if which == "first" else ms[-1]; return line[:m.start(1)] + change(m.group(1)) + line[m.end(1):]
def run(bp):
    p = subprocess.run([sys.executable, "consistency.py"], cwd=bp, capture_output=True, text=True, timeout=300)
    return p.returncode != 0 or any(l.startswith("FAIL") for l in p.stdout.split("\n"))
def main():
    tmp = tempfile.mkdtemp(prefix="tamper17_"); dst = os.path.join(tmp, "repo")
    shutil.copytree(ROOT, dst, ignore=shutil.ignore_patterns(".git", "node_modules", "katex", "__pycache__", "*.html", "figures", "chapters", "live", "timestamps"))
    bp = os.path.join(dst, "blueprint"); F, G = os.path.join(bp, "BLUEPRINT.md"), os.path.join(bp, "BUILD_TESTS.md"); B, T = open(F, encoding="utf-8").read(), open(G, encoding="utf-8").read()
    assert not run(bp), "the copy does not pass before any change"
    cur = B[:B.index("## History")]
    def lines_between(text, a, b): i = text.index(a); return text[i:text.index(b, i)].split("\n")
    surfaces = [("a. the requirement section as refereed", F, B, [l for l in lines_between(cur, "## The requirement: what a useful 17 nm machine must do", "## What v1.5 claims") if l.strip()], ("first",)),
                ("b. the requirement as it stands", F, B, [l for l in lines_between(cur, "<!-- REQ17 BEGIN", "<!-- REQ17 END -->")[1:] if l.startswith("| ") and not l.startswith("|---")], ("first",)),
                ("c. the sheets' numbers", F, B, [l for l in lines_between(cur, "<!-- SPEC SHEETS BEGIN", "<!-- SPEC SHEETS END -->") if l.startswith("- **Numbers:**")], ("first", "last")),
                ("d. the build tests' pass marks", G, T, [l for l in T.split("\n") if l.startswith("- **Pass:**")], ("first", "last"))]
    out = {}
    try:
        for name, path, text, lines, whiches in surfaces:
            tried = caught = 0; missed = []
            for l in lines:
                for w in whiches:
                    v = variants(l, w)
                    if v is None or v == l or text.count(l) != 1: continue
                    open(path, "w", encoding="utf-8").write(text.replace(l, v)); c = run(bp); tried += 1; caught += c
                    if not c: missed.append(l[:90])
            open(path, "w", encoding="utf-8").write(text); out[name] = dict(tried=tried, caught=caught, missed=missed); print("%-40s caught %d of %d" % (name, caught, tried), flush=True)
    finally: shutil.rmtree(tmp, ignore_errors=True)
    out["script_sha256"] = hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest()
    json.dump(out, open(os.path.join(HERE, "tamper17.results.json"), "w"), indent=1, sort_keys=True)
if __name__ == "__main__": main()
