import sys,io,contextlib
sys.path.insert(0,'/tmp/ref8c/repo/blueprint8')
with contextlib.redirect_stdout(io.StringIO()):
    import final8 as F
like,un,SD=F.P.rows_of_the_position()
for q in like: print(repr(q['row'][:70]), [round(x,4) for x in q['one']], 'HEAT' if any(x in q['row'] for x in F.B.HEAT) else '')
