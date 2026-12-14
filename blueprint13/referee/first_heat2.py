import sys,io,contextlib,json,math
import numpy as np
from scipy.special import ndtr
BP='/home/claude/dossier-euv-001/blueprint'
for p in ("/budget","/imaging","/optics","/light","/stage","/heat"): sys.path.insert(0,BP+p)
F={}
F={}

buf=io.StringIO()
with contextlib.redirect_stdout(buf):
    import pair20 as P
    like,un,SD=P.rows_of_the_position()
def draw(Lr,i,n=1000000,seed=12345,scale=None):
    rng=np.random.default_rng(seed); d=np.zeros(n); drv={}
    u=lambda z:2*ndtr(z)-1
    for k_,r in enumerate(Lr):
        if r['cause'] not in drv: drv[r['cause']]=(rng.standard_normal(n),rng.standard_normal(n))
        za,zb=drv[r['cause']]; v=r['one'][i]*(1 if scale is None else scale[k_]); k=r['kind']
        if k=='noise': d+=v*(za-zb)/3
        elif k=='bound': d+=v*(u(za)-u(zb))
        elif k=='one-sided': d+=0.5*v*(u(za)-u(zb))
        elif k=='two': d+=v*za/3
    return d
tot=lambda Lr,i,**k: float(np.percentile(np.abs(draw(Lr,i,**k)),99.73))
a=[tot(like,i) for i in (0,1)]; u_=[tot(un,i) for i in (0,1)]
F['alike_ch2']=(a,[1.295,1.343]); F['unlike_ch2']=(u_,[1.393,1.411])
f=min(0.88/x for x in a); F['common_factor']=(f,0.6553); F['factor_along']=(0.88/a[0],0.680)
held=[q for q in like if q['status']!='ALLOWANCE']; F['held_only']=([tot(held,i) for i in (0,1)],[0.684,0.840])
F['n_held_picked']=((len(held),len(like)-len(held)),(16,18))
rd=0.43*f; F['reading_allot']=(rd,0.282); F['readings_needed']=(math.ceil((1.36/rd)**2),24)
F['single_needed_in_10avg']=(rd*math.sqrt(10),0.891); F['gap']=(1.36/(rd*math.sqrt(10)),1.53)
core=math.sqrt(0.44528647668596305**2-0.43007**2); sc_allot=f*0.44528647668596305
r_need=math.sqrt(sc_allot**2-core**2); F['reading_needed_for_scale_row_single']=(r_need*math.sqrt(10),'not computed (0.891 from reading row only)')
F['unlike_at_share']=([f*x for x in u_],[0.912,0.925])
F['room_whole_sem0.3']=([math.sqrt((1.36-0.3)**2-(f*x)**2-0.354**2) for x in u_],[0.407,0.379])
fx=[0.114,0.096]; fp=min(math.sqrt(0.88**2-x**2)/u for x,u in zip(fx,u_)); F['pair_share']=(fp,0.620)
F['whole_pair']=([[math.sqrt((fp*u)**2+x**2+0.354**2)+s for s in (0.3,0.4)] for x,u in zip(fx,u_)],[[1.240,1.340],[1.249,1.349]])
F['whole_pair_spare_pct_worst']=(100*(1.7-max(math.sqrt((fp*u)**2+x**2+0.354**2)+0.4 for x,u in zip(fx,u_)))/1.7,'not stated (~20.6)')
# fixed term as a pure bias instead of quadrature (machine part)
F['machine_part_bias_at_0.620']=([fp*u+x for x,u in zip(fx,u_)],'not computed (quadrature used)')

k=1.483; core=math.sqrt(0.44528647668596305**2-0.4300697617828996**2)
def scaled(Lr):
    out=[]
    for q in Lr:
        r=q['row']; o=list(q['one'])
        if r.startswith('scale across the scan'): o=[0.0, math.hypot(k*core,0.4300697617828996)]
        elif any(x in r for x in ('step of light','same step','heat removal by the plates','zone steadiness','heater powers','heating pattern','each mask\'s light')): o=[k*x for x in o]
        out.append(dict(q,one=o))
    return out
G={}
lk=scaled(like); uk=scaled(un)
G['alike_heat_rows_scaled']=[tot(lk,i) for i in (0,1)]
G['unlike_heat_rows_scaled']=[tot(uk,i) for i in (0,1)]
G['common_factor_heat_scaled']=min(0.88/x for x in G['alike_heat_rows_scaled'])
hl=[q for q in lk if q['status']!='ALLOWANCE']
G['held_only_heat_scaled']=[tot(hl,i) for i in (0,1)]
m=math.tan(math.radians(6))/math.tan(math.radians(3.86))
lk2=[dict(q,one=[m*x for x in q['one']]) if q['row'].startswith('mask height') else q for q in lk]
G['alike_heat_scaled_maskheight_6deg']=[tot(lk2,i) for i in (0,1)]
G['held_only_heat_scaled_maskheight_6deg']=[tot([q for q in lk2 if q['status']!='ALLOWANCE'],i) for i in (0,1)]
import json; F=json.load(open('/tmp/referee13/figures.json'))
for kk in list(F):
    if 'heat' in kk and kk not in ('heat_rows_list',): F.pop(kk)
F.pop('alike_heat_and_maskheight6deg',None)
for kk,v in G.items(): F[kk]=(v,'not computed by the drafter')
json.dump(F,open('/tmp/referee13/figures.json','w'),indent=1,default=float)
print(G)
