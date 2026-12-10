#!/usr/bin/env python3
"""Re-run every model whose inputs changed since deps.lock.json was written, then rewrite the record.
python3 lock_deps.py            re-runs what is stale (a model is stale when a script or results file it was built on has changed)
python3 lock_deps.py --attest a.results.json,b.results.json    records those WITHOUT re-running (only for results produced in the
                                same working session as the present files; the record says which were attested and which re-run)"""
import sys, os, json, subprocess, datetime
import deps17 as D
LOCK = os.path.join(D.HERE, "deps.lock.json")
def main():
    lock = json.load(open(LOCK)) if os.path.exists(LOCK) else {}; attest = set(sys.argv[2].split(",")) if len(sys.argv) > 2 and sys.argv[1] == "--attest" else set(); today = datetime.date.today().isoformat()
    for r in D.DEPS:                                     # in the order listed: a model comes after the models it reads
        cur = D.current()[r]
        if lock.get(r, {}).get("deps") == cur["deps"] and lock.get(r, {}).get("results") == cur["results"]: continue
        if os.path.basename(r) in attest: how = "attested"
        else:
            script = r.replace(".results.json", ".py"); print("re-running %s" % script, flush=True)
            p = subprocess.run([sys.executable, os.path.basename(script)], cwd=os.path.join(D.HERE, os.path.dirname(script)), capture_output=True, text=True)
            if p.returncode != 0: print(p.stdout[-800:], p.stderr[-800:]); sys.exit("%s failed: the record was not updated" % script)
            how = "re-run"; new = D.current()[r]
            if new["results"] != cur["results"]: print("   NOTE: %s CHANGED when re-run - check every figure quoted from it" % r)
            cur = new
        lock[r] = dict(cur, how=how, on=today)
    json.dump(lock, open(LOCK, "w"), indent=1, sort_keys=True); print("deps.lock.json: %d results files recorded" % len(lock))
if __name__ == "__main__": main()
