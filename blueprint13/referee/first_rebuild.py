import sys,io,contextlib,json,math
import numpy as np
from scipy.special import ndtr
BP='/home/claude/dossier-euv-001/blueprint'
for p in ("/budget","/imaging","/optics","/light","/stage","/heat"): sys.path.insert(0,BP+p)
F={}
# ---------------- LIGHT (own formulas)
chain=[0.67**4,0.66,0.65,0.67**6,0.80,0.97,0.95,0.90]
S=float(np.prod(chain)); F['share_percent']=(100*S,0.5188)
R=0.026; depth=R-math.sqrt(R*R-0.013**2); L=0.033+0.001+depth; F['scan_mm']=(1e3*L,37.483)
step=max(0,0)+2*math.sqrt(0.026/20)+0.026   # 2v/a < 2 sqrt(w/a) below 0.72 m/s
def watts(cost,rate=120,dose=300.0):
    t=(3600/rate-4.0-cost)/96-step; return L/t*dose*0.026
reads=(0.16,0.84); base=[r+0.1+0.2+10*r/25 for r in reads]; worst=[b+30/25 for b in base]
need=[watts(c) for c in base]; needw=[watts(c) for c in worst]
F['need_well_W']=(need,[1.748,1.858]); F['need_worst_W']=(needw,[1.889,2.018])
ceil=max(needw)/0.8; F['ceiling_W']=(ceil,2.523)
eol=0.99**11; F['eol']=(eol,0.8953)
F['source_fresh_W']=(ceil/S,486.3); F['source_eol_W']=(ceil/(S*eol),543.1)
src=550; ce=src*S*eol; cf=src*S; F['ceil_eol_550']=(ce,2.555); F['ceil_fresh_550']=(cf,2.854)
F['spare_worst_pct']=([100*(ce-x)/ce for x in needw],[26.1,21.0]); F['spare_well_pct']=([100*(ce-x)/ce for x in need],[31.6,27.3])
vf=cf/(300*0.026); ve=ce/(300*0.026); F['v_fresh']=(vf,0.366); F['v_eol']=(ve,0.328)
F['window_ms_eol']=(1e3*0.001/ve,3.05); F['pulses_eol']=(0.001/ve*5e4,153)
F['window_ms_fresh']=(1e3*0.001/vf,'not given; dose package quotes 3.05 ms'); F['pulses_fresh']=(0.001/vf*5e4,'not given')
F['laser_kW']=(src*21.5/250,47.3)
F['illum_floor_pct']=(100*0.66*max(needw)/ce,52.1)
F['illum_for_fifth_500_600']=([100*0.66*ceil/(s*S*eol) for s in (500,600)],[71.7,59.7])
def wph(P,cost,dose=300.0):
    v=P/(dose*0.026); return 3600/(96*(L/v+step)+4+cost)
F['wph_worst_eol']=([wph(ce,c) for c in worst],[137.8,132.9])
# speed alternative: machine run at fresh source but EOL power used for spare: also check 20 mJ
# mask share for 13 nm: the 0.65 'clear share' and 66% illum with poles filling 9% (gate)
# ---------------- MASK CONTRAST
for b,f in ((3,.05),(2.5,.05),(2,.05),(2,.035),(1.5,.05)):
    F['contrast_needed_b%.1f_f%.3f'%(b,f)]=(2.20/(math.pi*(1-f)*math.exp(-2*math.pi**2*b*b/26**2)),None)
a0,a1=0.5,1/math.pi; F['binary_two_beam_max_contrast']=(2*a0*a1/(a0*a0+a1*a1),0.906)
F['hand_Y5_1.77']=(0.774*math.pi*0.95*math.exp(-2*math.pi**2*9/676),1.77)
# ---------------- OVERLAY with own draw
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
# ---- heat rows rescaled to the 13 nm light level (x1.483) before allotting
heat=lambda q: any(s in q['row'] for s in ('step of light','same step','heat removal by the plates','zone steadiness','scale across the scan','heater powers','heating pattern','each mask\'s light','mask\'s temperature model'))
k=1.483
sc=[k if heat(q) else 1.0 for q in like]
F['heat_rows_list']=([q['row'][:50] for q in like if heat(q)],None)
ah=[tot(like,i,scale=sc) for i in (0,1)]; F['alike_heat_rows_x1.483']=(ah,'not computed')
F['common_factor_heat_scaled']=(min(0.88/x for x in ah),'not computed')
heldh=[q for q in like if q['status']!='ALLOWANCE']; sch=[k if heat(q) else 1.0 for q in heldh]
F['held_only_heat_x1.483']=([tot(heldh,i,scale=sch) for i in (0,1)],'not computed')
# mask height row at 6 deg instead of Ch2's angle (geometric tan scaling)
for ang0 in (3.86,):
    m=math.tan(math.radians(6))/math.tan(math.radians(ang0))
    sc2=[m if q['row'].startswith('mask height') else (k if heat(q) else 1.0) for q in like]
    F['alike_heat_and_maskheight6deg']=([tot(like,i,scale=sc2) for i in (0,1)],'not computed'); F['maskheight_factor_6_over_3.86']=(m,None)
json.dump(F,open('/tmp/referee13/figures.json','w'),indent=1,default=float)
for k_,v in F.items(): print(k_,v)
