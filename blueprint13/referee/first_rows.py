import sys,io,contextlib,json
BP='/home/claude/dossier-euv-001/blueprint'
for p in ("/budget","/imaging","/optics","/light","/stage","/heat"): sys.path.insert(0,BP+p)
buf=io.StringIO()
with contextlib.redirect_stdout(buf):
    import pair20 as P, eleventh17 as E
    like,un,SD=P.rows_of_the_position()
for q in like: print(q['status'][:10],q['kind'][:8],q['one'],q['row'][:90])
print(len(like), sum(q['status']=='ALLOWANCE' for q in like))
print({k:v for k,v in like[0].items() if k not in('row',)})
