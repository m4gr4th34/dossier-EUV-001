import math
from scipy.optimize import brentq
G=9.80665; A=4*G; F=192; W=0.026
def fit(LS,w1,d1,w2,d2,a=A):
    tf=lambda v: LS/v+2*v/a
    g=lambda P:(3600/w1-F*tf(P/(d1*W)))-(3600/w2-F*tf(P/(d2*W)))
    try: P=brentq(g,0.05,200)
    except Exception as e: return None
    return P, 3600/w1-F*tf(P/(d1*W))
LS=0.02098
print('base',fit(LS,175,500,220,300))
for d2 in (200,250,300,350,400):
    print('220 at',d2/10, fit(LS,175,500,220,d2))
for ls in (0.0165+0.001,0.0185,0.02098,0.023,0.025):
    print('LS',ls, fit(ls,175,500,220,300))
# scan time, need for 131 wph with costs
P,C=fit(LS,175,500,220,300)
tf=lambda v: LS/v+2*v/A
vmax=math.sqrt(LS*A/2); print('vmax (min time) ',vmax, 'tfield min',tf(vmax), 'P at vmax 50mJ', vmax*500*W)
def need(cost,target=131):
    t=(3600/target-C-cost)/F
    if t<=tf(vmax): return None
    v=brentq(lambda v: tf(v)-t,1e-4,vmax); return v*500*W
for cost in (2.08,9.64,3.18,10.74): print(cost, need(cost))
print('175 wph at 50 at time', 3600/175, 'scan part', F*tf(P/13), 'v',P/13)
# EXE:5000 150 wph same slide; what dose/power does the model imply at C?
for d in ():
    f=lambda Pw: 3600/(C+F*tf(Pw/(d*W)))-150
    print('EXE5000 150wph at',d,'->P', brentq(f,0.1,20))
# 185 at 20 for EXE5000

print('---')
import numpy as np
def fit_all(LS,w1,d1,w2,d2):
    tf=lambda v: LS/v+2*v/A
    vmax=math.sqrt(LS*A/2)
    g=lambda P:(3600/w1-F*tf(P/(d1*W)))-(3600/w2-F*tf(P/(d2*W)))
    Ps=np.linspace(0.3,30,30000); vals=[g(p) for p in Ps]; roots=[]
    for i in range(len(Ps)-1):
        if vals[i]*vals[i+1]<0:
            P=brentq(g,Ps[i],Ps[i+1]); C=3600/w1-F*tf(P/(d1*W)); roots.append((round(P,3),round(C,3),'v2/vmax=%.2f'%(P/(d2*W)/vmax)))
    return roots
print('5200B 175@50,220@30',fit_all(LS,175,500,220,300))
print('5200B 175@50,220@20',fit_all(LS,175,500,220,200))
print('5000 185@20,150@30',fit_all(LS,185,200,150,300))
print('max wph at C=3.0', 3600/(3.0056+192*(LS/vmax+2*vmax/A)))
for w2 in (200,210,215,225,230): print('220->',w2, fit_all(LS,175,500,w2,300))
# with 5000 calibration, what does 5200B need?
print('===')
for cost in (0.0,0.3,0.3+0.16*8+78*0.16/25, 0.3+1+0.84, 0.3+0.84*8+78*0.84/25):
    print('cost',round(cost,2),'need',need(cost), 'with idle', need(cost+3600/131/25))
print('maker 175 at 50 with 3.51 W; 131 wph needs at zero extra', need(0))
