"""Which scripts and results files each results file of the 17 nm blueprint was built on (besides the script that wrote it, whose hash
the results file carries itself). Used by lock_deps.py, which re-runs a model when something it was built on has changed and then
records the hashes in deps.lock.json, and by consistency.py, which fails when the record no longer matches the files."""
import hashlib, os
HERE = os.path.dirname(os.path.abspath(__file__))
DEPS = {'heat/mask17.results.json': ['heat/mirror.py', 'imaging/rcwa.py', 'imaging/margin17.py', 'imaging/system.py'],
        'heat/heater17.results.json': ['heat/mirror.py', 'heat/mask17.py'],
        'heat/flood17.results.json': ['heat/mirror.py', 'heat/mask17.py', 'imaging/rcwa.py'],
        'budget/crossrows17.results.json': ['heat/mask17.results.json', 'stage/flex.py', 'stage/design17.py', 'heat/wafer.py', 'light/budget.py', 'imaging/distort17.py', 'budget/frame17.py', 'budget/overlay17.py'],
        'budget/useful17.results.json': ['budget/overlay17.py', 'light/budget.py'],
        'budget/seventh17.results.json': ['budget/overlay17.py', 'budget/budgets17.py', 'light/budget.py', 'heat/mask17.results.json'],
        'budget/point17.results.json': ['light/budget.py', 'budget/budgets17.py', 'budget/overlay17.py', 'stage/flex.py', 'stage/design17.py', 'heat/wafer.py', 'heat/plates17.py'],
        'budget/usecase17.results.json': ['budget/overlay17.py', 'imaging/pair17.results.json', 'heat/mask17.results.json'],
        'imaging/pair17.results.json': ['imaging/direct17.py', 'imaging/shift17.results.json', 'imaging/margin17.py'],
        'light/throughput17.results.json': ['light/budget.py'],
        'heat/plates17.results.json': ['heat/wafer.py', 'light/budget.py'],
        'budget/missing17.results.json': ['budget/overlay17.py', 'budget/budgets17.py', 'heat/flood17.results.json'],
        'imaging/edge17.results.json': ['imaging/direct17.py', 'imaging/pair17.results.json', 'imaging/margin17.py'],
        'imaging/profile17.results.json': ['imaging/direct17.py', 'imaging/contact17.py', 'imaging/edge17.py', 'imaging/contact17.results.json', 'imaging/edge17.results.json'],
        'budget/grouping17.results.json': ['budget/overlay17.py', 'budget/usecase17.py', 'imaging/contact17.results.json', 'imaging/profile17.results.json', 'imaging/marks17.results.json', 'stage/repeat17.results.json', 'heat/two17.results.json', 'budget/layer17.results.json'],
        'budget/layer17.results.json': ['light/budget.py', 'budget/budgets17.py', 'budget/overlay17.py', 'stage/flex.py', 'stage/design17.py', 'budget/point17.py', 'budget/missing17.py', 'budget/point17.results.json', 'budget/missing17.results.json', 'budget/crossrows17.results.json', 'budget/frame17.results.json', 'stage/repeat17.results.json'],
        'budget/ninth17.results.json': ['budget/overlay17.py', 'budget/usecase17.py', 'budget/grouping17.py', 'budget/budgets17.py', 'light/budget.py', 'stage/flex.py', 'stage/design17.py', 'budget/layer17.results.json', 'budget/grouping17.results.json', 'imaging/profile17.results.json', 'imaging/contact17.results.json'],
        'budget/tables17.results.json': ['budget/overlay17.py', 'budget/usecase17.py', 'budget/grouping17.py', 'budget/ninth17.py', 'budget/layer17.py', 'stage/flex.py', 'stage/design17.py', 'budget/ninth17.results.json', 'budget/layer17.results.json', 'imaging/profile17.results.json'],
        'budget/product17.results.json': ['imaging/contact17.py', 'budget/tables17.results.json', 'imaging/contact17.results.json', 'imaging/profile17.results.json', 'budget/ninth17.results.json', 'budget/layer17.results.json'],
        'budget/product17.results.json': ['imaging/contact17.py', 'budget/tables17.results.json', 'imaging/contact17.results.json', 'imaging/profile17.results.json', 'budget/ninth17.results.json', 'budget/layer17.results.json'],
        'budget/budget15.results.json': ['budget/overlay17.py', 'budget/usecase17.py', 'budget/grouping17.py', 'budget/layer17.py', 'budget/missing17.py', 'budget/require17.py', 'budget/product17.py', 'heat/wafer.py', 'heat/plates17.py', 'heat/mirror.py', 'heat/mask17.py', 'heat/flood17.py', 'heat/two17.py', 'budget/tables17.results.json', 'heat/two17.results.json', 'heat/flood17.results.json', 'budget/point17.results.json', 'budget/ninth17.results.json', 'budget/layer17.results.json', 'budget/missing17.results.json', 'budget/frame17.results.json', 'budget/usecase17.results.json', 'imaging/profile17.results.json', 'imaging/contact17.results.json'],
        'imaging/follow17.results.json': ['imaging/direct17.py', 'imaging/contact17.py', 'imaging/marks17.results.json'],
        'budget/placed17.results.json': ['budget/budget15.results.json', 'imaging/marks17.results.json', 'imaging/profile17.results.json', 'imaging/follow17.results.json', 'budget/tenth17.results.json'],
        'imaging/across17.results.json': ['imaging/profile17.py', 'imaging/direct17.py', 'imaging/contact17.py', 'imaging/edge17.py', 'imaging/profile17.results.json'],
        'budget/rows17.results.json': ['budget/light17.py', 'budget/sourced17.py', 'budget/budget15.py', 'budget/tables17.py', 'stage/flex.py', 'stage/design17.py', 'budget/light17.results.json', 'budget/sourced17.results.json', 'budget/placed17.results.json', 'budget/tables17.results.json', 'imaging/across17.results.json'],
        'budget/packages17.results.json': ['budget/layer17.py', 'budget/budget15.py', 'budget/budgets17.py', 'budget/rows17.results.json', 'budget/light17.results.json', 'budget/placed17.results.json', 'imaging/across17.results.json', 'budget/layer17.results.json'],
        'budget/light17.results.json': ['budget/sourced17.py', 'budget/budget15.py', 'budget/tables17.py', 'budget/budgets17.py', 'light/budget.py', 'heat/two17.py', 'heat/wafer.py', 'heat/plates17.py', 'heat/mirror.py', 'heat/mask17.py', 'heat/flood17.py', 'stage/flex.py', 'stage/design17.py', 'budget/sourced17.results.json', 'budget/budget15.results.json', 'budget/tables17.results.json', 'budget/tenth17.results.json', 'budget/point17.results.json', 'budget/claim15.results.json', 'heat/two17.results.json', 'heat/flood17.results.json', 'budget/placed17.results.json'],
        'budget/sourced17.results.json': ['budget/budget15.results.json', 'budget/placed17.results.json', 'budget/tenth17.results.json'],
        'budget/tenth17.results.json': ['budget/budget15.results.json', 'imaging/marks17.results.json', 'budget/claim15.results.json', 'budget/tables17.results.json'],
        'budget/claim16.results.json': ['budget/rows17.py', 'budget/light17.py', 'budget/sourced17.py', 'budget/budget15.py', 'budget/budgets17.py', 'budget/packages17.py', 'budget/overlay17.py', 'build_tests.py', 'budget/rows17.results.json', 'budget/light17.results.json', 'budget/packages17.results.json', 'budget/sourced17.results.json', 'budget/placed17.results.json', 'imaging/across17.results.json', 'budget/tables17.results.json', 'budget/budget15.results.json', 'heat/two17.results.json', 'budget/layer17.results.json', 'imaging/contact17.results.json'],
        'budget/claim15.results.json': ['budget/budgets17.py', 'budget/budget15.py', 'budget/require17.py', 'budget/budget15.results.json', 'budget/tables17.results.json', 'budget/require17.results.json', 'budget/product17.results.json', 'budget/layer17.results.json', 'heat/two17.results.json', 'imaging/contact17.results.json', 'budget/point17.results.json', 'budget/ninth17.results.json'],
        'budget/require17.results.json': ['budget/overlay17.py', 'budget/tables17.results.json', 'budget/ninth17.results.json', 'budget/grouping17.results.json', 'budget/usecase17.results.json', 'imaging/profile17.results.json', 'budget/layer17.results.json'],
        'budget/present17.results.json': ['budget/overlay17.py', 'budget/layer17.results.json', 'budget/grouping17.results.json', 'heat/two17.results.json', 'imaging/contact17.results.json', 'budget/point17.results.json', 'imaging/profile17.results.json'],
        'heat/two17.results.json': ['heat/flood17.py', 'heat/mask17.py', 'heat/mirror.py', 'heat/flood17.results.json', 'budget/missing17.results.json'],
        'imaging/marks17.results.json': ['imaging/direct17.py', 'imaging/contact17.py', 'imaging/edge17.py', 'imaging/profile17.py', 'imaging/profile17.results.json', 'imaging/edge17.results.json'],
        'stage/repeat17.results.json': ['stage/flex.py', 'stage/design17.py'],
        'imaging/contact17.results.json': ['imaging/direct17.py', 'imaging/pair17.results.json', 'imaging/margin17.py', 'budget/overlay17.py', 'budget/usecase17.py'],
        'budget/eighth17.results.json': ['budget/overlay17.py', 'budget/usecase17.py', 'imaging/pair17.results.json', 'imaging/edge17.results.json', 'budget/usecase17.results.json', 'budget/point17.results.json']}
def sha(rel): return hashlib.sha256(open(os.path.join(HERE, rel), 'rb').read()).hexdigest()
def current(): return {r: dict(results=sha(r), deps={d: sha(d) for d in ds}) for r, ds in DEPS.items()}
def drift(lock, cur):
    """Results files whose own bytes, or the bytes of anything they were built on, differ from the record."""
    return sorted(r for r in cur if lock.get(r, {}).get("results") != cur[r]["results"] or lock.get(r, {}).get("deps") != cur[r]["deps"])
