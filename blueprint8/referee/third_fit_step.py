import math
from scipy.optimize import brentq
G=9.80665; A=4*G; AW=8*G; LS=0.021; W=0.026; N=192
tstep=2*math.sqrt(0.026/AW)
def tf(v,step=True):
    return LS/v + (max(2*v/A, tstep) if step else 2*v/A)
def fit(pts,step=True,LSx=None):
    global LS
    (w1,d1),(w2,d2)=pts
    g=lambda P:(3600/w1-N*tf(P/(d1*W),step))-(3600/w2-N*tf(P/(d2*W),step))
    P=brentq(g,0.3,30); C=3600/w1-N*tf(P/(d1*W),step); return P,C
print("step 26mm at 8g: %.1f ms"%(1e3*tstep))
for step in (False,True):
    P,C=fit(((175,500),(220,300)),step); print("step" if step else "no step","P=%.3f W C=%.2f s"%(P,C), "v50=%.3f 2v/A=%.1f ms"%(P/(500*W),2e3*P/(500*W)/A), "v30 2v/A=%.1f ms"%(2e3*P/(300*W)/A))
    def need(C,cost,rate=131,d=500):
        t=(3600/rate-C-cost)/N
        return brentq(lambda v: tf(v,step)-t, 1e-3, (A*tstep/2 if step else math.sqrt(LS*A/2)))*d*W
    for nm,cost in (("inside",0.3+1.1),("0.16",0.3+8*.16+72*.16/25+1.1),("0.84",0.3+8*.84+80*.84/25+1.1)):
        n=need(C,cost); print("  %s need %.2f ceiling EOL %.2f fresh %.2f src@share %.0f"%(nm,n,n/0.8,n/0.8/0.99**13,n/0.8/0.99**13/P*600))
for pts,nm in ((((175,500),(210,300)),'210'),(((175,500),(230,300)),'230'),(((185,200),(150,300)),'exe5000')):
    try: print(nm, fit(pts,True))
    except Exception as e: print(nm,'nofit',e)
print("--- 220 at 20 mJ with step model:")
try: print(fit(((175,500),(220,200)),True))
except Exception as e: print('no fit',e)
P,C=fit(((175,500),(220,300)),True)
vmax=A*tstep/2
print("max wph step model (v at step-limited corner %.3f): %.0f"%(vmax, 3600/(C+N*tf(vmax,True))))
