import sys,io,contextlib,json,time
sys.path.insert(0,'/tmp/ref8c/repo/blueprint8')
with contextlib.redirect_stdout(io.StringIO()):
    import final8 as F
LF=F.LF
out={}
for k in (1.83,2.01,1.83/0.67**2):
    t=time.time()
    with contextlib.redirect_stdout(io.StringIO()): h=LF.figures(True,LF.RQ,level=LF.LEVEL*k)
    out[k]={x:h[x] for x in ('carried_W','hottest_K','wavefront','zone_mW')}
    print(k,out[k],time.time()-t,flush=True)
json.dump(out,open('/tmp/ref8c/work/heat_low.json','w'))
