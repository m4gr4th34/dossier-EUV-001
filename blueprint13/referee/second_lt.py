import sys, os, io, math, json, contextlib
HERE='/tmp/ref2/repo/blueprint13'; BP='/tmp/ref2/repo/blueprint'
for p in ("/budget", "/light", "/stage", "/heat", "/throughput", "/imaging"): sys.path.insert(0, BP + p)
sys.path.insert(0, HERE)
buf=io.StringIO()
with contextlib.redirect_stdout(buf):
    import light13 as L
S=L.share(); print('share %.5f%%'%(100*S), 'EOL %.4f'%L.EOL, 'scan %.3f mm'%(1e3*L.scan_len()))
import numpy as np
print('chain product by hand', np.prod([0.67**4,0.66,0.65,0.67**6,0.80,0.97,0.95,0.90]))
out={}
for n in (10,31,45):
    lot=[n*r/25 for r in L.READ]
    well=[L.watts(r+L.PLATE+L.CAL+s) for r,s in zip(L.READ,lot)]
    worst=[L.watts(r+L.PLATE+L.CAL+s+3600/120/25) for r,s in zip(L.READ,lot)]
    ceil=max(worst)/0.8; src=ceil/(S*L.EOL); SRC=10*math.ceil(src/10)
    ce=SRC*S*L.EOL; cf=SRC*S; lo=SRC*S*0.0049/0.00519*L.EOL
    sp=[100*(ce-max(worst))/ce,100*(ce-min(worst))/ce]
    print(n,'well %.3f-%.3f'%tuple(well),'worst %.3f-%.3f'%tuple(worst),'ceil %.3f src %.1f -> %d'%(ceil,src,SRC),'ce %.3f cf %.3f'%(ce,cf),'spare %.1f-%.1f'%tuple(sp),'low %.1f'%(100*(lo-max(worst))/lo),'v %.3f/%.3f'%(cf/7.8,ce/7.8),'win %.2f ms'%(1/(cf/7.8)),'laser %.1f'%(L.LASER_KW_PER_W*SRC))
    out[n]=dict(well=well,worst=worst,ceil=ceil,src=src,SRC=SRC,ce=ce,cf=cf,spare=sp,low=100*(lo-max(worst))/lo)
# with 580 W and 45 readings: spare
n=45; lot=[n*r/25 for r in L.READ]; worst=[L.watts(r+L.PLATE+L.CAL+s+3600/120/25) for r,s in zip(L.READ,lot)]
ce=580*S*L.EOL; print('580W with 45 reads: spare worst %.1f-%.1f'%(100*(ce-max(worst))/ce,100*(ce-min(worst))/ce), 'low share %.1f'%(100*(580*S*0.0049/0.00519*L.EOL-max(worst))/(580*S*0.0049/0.00519*L.EOL)))
# wph at ceiling end of life with 31 reads
n=31; lot=[n*r/25 for r in L.READ]
print('wph at 580W EOL, worst', [round(L.wph(ce, r+L.PLATE+L.CAL+s+1.2),1) for r,s in zip(L.READ,lot)], 'well',[round(L.wph(ce, r+L.PLATE+L.CAL+s),1) for r,s in zip(L.READ,lot)])
json.dump({str(k):v for k,v in out.items()},open('/tmp/ref2/work/lt.json','w'))
