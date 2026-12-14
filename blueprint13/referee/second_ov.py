import sys, os, io, math, json, contextlib
ARGS=list(sys.argv)
HERE='/tmp/ref2/repo/blueprint13'; BP='/tmp/ref2/repo/blueprint'
for p in ("/budget", "/imaging", "/optics", "/light", "/stage", "/heat"): sys.path.insert(0, BP + p)
sys.path.insert(0, HERE)
buf=io.StringIO()
with contextlib.redirect_stdout(buf):
    import pair20 as P, eleventh17 as E
like, un, SD = P.rows_of_the_position(); tot = lambda L: [E.total(L, i, seed=29) for i in (0, 1)]
rd = [q for q in like if q["row"].startswith("the per-wafer reading")][0]["one"][0]
sc = [q for q in like if q["row"].startswith("scale across the scan")][0]["one"][1]; core = math.sqrt(sc ** 2 - rd ** 2)
HEAT = ("step of light", "same step", "heat removal by the plates", "zone steadiness", "heater powers", "heating pattern", "each mask's light")
m6 = math.tan(math.radians(6.0)) / math.tan(math.radians(3.86))
def at13(L,k):
    out = []
    for q in L:
        o = list(q["one"])
        if q["row"].startswith("scale across the scan"): o = [0.0, math.hypot(k * core, rd)]
        elif any(x in q["row"] for x in HEAT): o = [k * x for x in o]
        elif q["row"].startswith("mask height"): o = [m6 * x for x in o]
        out.append(dict(q, one=o))
    return out
res={}
print('rd',rd,'sc',sc,'core',core)
nheat=sum(1 for q in like if any(x in q["row"] for x in HEAT) or q["row"].startswith("scale across"))
print('heat rows',nheat, [q['row'][:40] for q in like if any(x in q["row"] for x in HEAT)])
for k in (1.0,1.40,1.483,1.564):
    a=tot(at13(like,k)); u=tot(at13(un,k)); h=tot([q for q in at13(like,k) if q["status"]!="ALLOWANCE"])
    f=min(0.8/x for x in a); fx=[0.114,0.096]; fb=min((0.8-x)/uu for x,uu in zip(fx,u))
    rd13=f*rd; n=math.ceil((1.36/rd13)**2); one10=rd13*math.sqrt(10)
    res[k]=dict(alike=a,unlike=u,held=h,share=f,share_bias=fb,reads=n,one10=one10)
    print(k,[round(x,3) for x in a],[round(x,3) for x in u],'held',[round(x,3) for x in h],'share %.4f bias %.4f reads %d one10 %.3f'%(f,fb,n,one10))
# rows where status
for q in like: print(q['status'], q['kind'] if 'kind' in q else '', q['row'][:70], q['one'])
json.dump({str(k):v for k,v in res.items()},open('/tmp/ref2/work/ov.json','w'))
