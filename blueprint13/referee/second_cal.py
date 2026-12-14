import sys, os, io, contextlib, json, time, numpy as np
ARGS=list(sys.argv)
R='/tmp/ref2/repo/blueprint13'; sys.path.insert(0,R)
buf=io.StringIO()
with contextlib.redirect_stdout(buf):
    import anchor13 as A
G=A.G; M=A.M; SY=A.SY
bars=np.round(np.arange(1.30,2.11,0.025),3)
def window(hp, blur, flare, rms=0.21, trials=100, seed=9, NA=0.33, ANG=6.0):
    with G.machine(hp, NA, ANG, 1.0):
        sx, sy, fill, D, whole = G.leaf(hp, NA); S = M.basis(SY.setup(hp, NA, ANG, (sx, sy), h=60.0))
        rng = np.random.default_rng(seed); wins = {b: [] for b in bars}; best=[]
        for t in range(trials):
            r = np.zeros(M.NZ); v = rng.normal(size=33); r[M.RAND] = v / np.sqrt((v ** 2).sum()) * rms
            worst = M.nils(S, r, M.DZ, flare=flare, blur=blur, jitter=0.2)[:, 0]; best.append(worst.max())
            for b in bars:
                g = M.DZ[worst >= b]; wins[b].append(float(g.max() - g.min()) if len(g) else 0.0)
    return float(np.mean(best)), {"%.3f"%b: float(np.percentile(w,5)) for b,w in wins.items()}
out={}
blurs=[float(x) for x in ARGS[1].split(',')]; flares=[float(x) for x in ARGS[2].split(',')]
for b in blurs:
  for f in flares:
    for hp in (16.0,14.0,13.0):
      inf,p5=window(hp,b,f)
      out["%g/%g/%g"%(hp,b,f)]=dict(in_focus=inf,p5=p5)
      print(hp,b,f,round(inf,3),{k:v for k,v in p5.items() if v>0},flush=True)
json.dump(out,open('/tmp/ref2/work/cal_%s_%s.json'%(ARGS[1],ARGS[2]),'w'),indent=1)
