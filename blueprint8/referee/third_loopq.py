import sys,io,contextlib,json,time
sys.path.insert(0,'/tmp/ref8c/repo/blueprint8')
with contextlib.redirect_stdout(io.StringIO()):
    import final8 as F
Pm,C=F.R8.fit(); T=0.7*0.8/0.9*0.8
out={}
for q in (0.46,0.47,0.55,0.7):
    t=time.time(); r=F.loop(T,C,q,(0.84,))
    out[q]=dict(conv=r['converged'],last=r['hist'][-1],n=r.get('n'),m=r.get('m'),ceil=r.get('ceil'),f=r.get('f'),u=[r['f']*x for x in r['u']] if r['converged'] else None)
    print(q,out[q],round(time.time()-t),flush=True)
json.dump(out,open('loopq.json','w'),default=str)
