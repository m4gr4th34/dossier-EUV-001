#!/usr/bin/env python3
"""Chapter 4's checker. Fails (exit 1) if:
  1 a results file is not marked valid, or was written by a different version of its script (script_sha256);
  2 blueprint8/SPEC8.md or editions/chapter-4.source.html differs in any character from what doc8.render() writes now;
  3 a 'Vn (LABEL)' in SPEC8.md is not the label claim_ledger.csv gives that row;
  4 a citation chip on the page has no card, or a card no chip.
With --measure it also changes every number in the two files, one at a time and in memory, and counts how many changes it notices.
What it guards: the text against the results files and the ledger. What it does NOT guard: whether a script computes the right
thing, or whether a results file is right about the world - that is a referee's job.
Run: python3 check8.py [--measure]"""
import os, re, sys, json, csv, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(HERE + '/..'); sys.path.insert(0, HERE)
import doc8, functools
_render = functools.lru_cache(maxsize=1)(doc8.render)
_ledger = functools.lru_cache(maxsize=1)(lambda: {r[0]: r[4] for r in csv.reader(open(os.path.join(REPO, 'claim_ledger.csv'), encoding='utf-8', newline=''))})
FILES = (os.path.join(HERE, 'SPEC8.md'), os.path.join(REPO, 'editions', 'chapter-4.source.html'))
def problems(texts=None):
    out = []
    for k in doc8.RESULTS + doc8.EXTRA:
        R = json.load(open(os.path.join(HERE, k + '.results.json')))
        if not R.get("validation_ok"): out.append(k + ": not marked valid")
        if R.get("script_sha256") != hashlib.sha256(open(os.path.join(HERE, k + '.py'), 'rb').read()).hexdigest(): out.append(k + ": results older than the script - re-run " + k + ".py")
    md, page, _ = _render(); want = (md, page)
    have = texts if texts is not None else tuple(open(f, encoding='utf-8').read() for f in FILES)
    for f, h, w in zip(FILES, have, want):
        if h != w: out.append(os.path.relpath(f, REPO) + ": differs from doc8.render() - re-run doc8.py, never edit it by hand")
    L = _ledger()
    for i, lab in re.findall(r"\b(V\d+) \(([A-Z-]+)\)", have[0]):
        if L.get(i) != lab: out.append("SPEC8.md says %s is %s; the ledger says %s" % (i, lab, L.get(i)))
    chips = set(re.findall(r'data-c="([^"]+)"', have[1])); m = re.search(r'id="cites-data">\n(.*?)\n</script>', have[1], re.S)
    cards = set(json.loads(m.group(1))) if m else set()
    if chips != cards: out.append("chips without cards %s; cards without chips %s" % (sorted(chips - cards), sorted(cards - chips)))
    return out
def measure():
    base = tuple(open(f, encoding='utf-8').read() for f in FILES); n = caught = 0
    for j, t in enumerate(base):
        for mm in re.finditer(r"\d+(?:\.\d+)?", t):
            s = mm.group(0); d = s[-1]; new = s[:-1] + ("1" if d != "1" else "2"); tt = list(base); tt[j] = t[:mm.start()] + new + t[mm.end():]
            n += 1; caught += bool(problems(tuple(tt)))
    return n, caught
if __name__ == "__main__":
    p = problems()
    for x in p: print("FAIL: " + x)
    if p: sys.exit(1)
    print("check8: ALL CONSISTENT (%d results files," % len(doc8.RESULTS + doc8.EXTRA) + " SPEC8.md and chapter-4.source.html whole, ledger labels, citation cards)")
    if "--measure" in sys.argv: n, c = measure(); print("measured: %d of %d single changes to a number in the two files noticed" % (c, n))
