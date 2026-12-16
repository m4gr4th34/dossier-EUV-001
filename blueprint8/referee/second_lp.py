import sys, io, contextlib, inspect, json, time, math
sys.path.insert(0,'/tmp/ref8b/repo/blueprint8')
with contextlib.redirect_stdout(io.StringIO()):
    import repair8 as R
src=inspect.getsource(R.loop)
src2=src.replace("def loop(","def loop_fixed(").replace("per_sc = math.sqrt(max(0.0, sc_al ** 2 - (k * core) ** 2))","per_sc = math.sqrt(max(0.0, sc_al ** 2 - (f * k * core) ** 2))")
assert src2!=src.replace("def loop(","def loop_fixed(")
exec(src2, R.__dict__)
Pm,C=R.fit(); print('fit',Pm,C, 'LS',R.LS)
T=0.622*0.8
mode=sys.argv[1]
out={}
qs=[float(x) for x in sys.argv[2:]]
for q in qs:
    t=time.time()
    with contextlib.redirect_stdout(io.StringIO()):
        r=(R.loop if mode=='orig' else R.loop_fixed)(T,C,q)
    h=r['hist'][-1]
    print(mode,q,r['converged'],h.get('reason'),'ceil',h.get('next_ceiling_W'),'n',h.get('readings_before_lot'),h.get('readings_each_wafer'),'alike',h['alike'],'share',h['share'],'f*alike',[round(h['share']*x,3) for x in h['alike']],'unlike*f',[round(h['share']*x,3) for x in h['unlike']], round(time.time()-t),'s',flush=True)
