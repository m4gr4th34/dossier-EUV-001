"""Sixth referee pass, drafter's rerun (ledger E27). The fixed placement error of 17 nm lines on random machines, computed WITHOUT the 36-term
fit of shift17.py: the pattern shift is taken directly as the path difference between the two beams that form the image, for every source
point of both poles, so ripples of any fineness are followed. Used to test how far the figure depends on the assumed spectrum of the
mirror errors. Run: python3 direct17.py   (about 25 minutes). Writes direct17.results.json."""
import sys, os, math, json, hashlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, HERE + '/../optics'); sys.path.insert(0, HERE + '/../budget')
import shift17 as SH, margin17 as MG, system as SY
CHANGING = 0.83
G=SH.strip_geometry(); geo,rad=G["geo"],G["rad"]; XS=np.array(G["xs"]); PHI=G["PHI"]
# recover the pupil coordinates of the samples exactly as strip_geometry builds them
import tolerance_ring1mm as T
rt=T.rt; rt._cache.clear(); ch=rt.aim(120.0,0,0); NAo=rt.P["NA_object"]; sg=1.0 if ch[1]>0 else -1.0
pm=[]
for k in range(12):
    r=T.RSTOP*math.sqrt((k+0.5)/12)
    for j in range(32):
        th=2*math.pi*(j+0.5*(k%2))/32; lm=rt.aim(120.0,r*math.cos(th),r*math.sin(th),guess=ch); pm.append(((lm[0]-ch[0])/NAo,(lm[1]-ch[1])/NAo))
pm=np.array(pm)
def rotm(p): return np.array([[math.cos(p),-math.sin(p)],[math.sin(p),math.cos(p)]])
def basis(px,py): return np.stack([np.ones_like(px),px,py,px*px,px*py,py*py,px**3,px*px*py,px*py*py,py**3],1)
sx,sy,fill=MG.poles(81); sx=np.array(sx); sy=np.array(sy); d=13.5/(34.0*0.25)
hi=np.where(sx>0,sx,sx+d); lo=hi-d
print("poles: %d source points, px %.2f..%.2f; order separation %.3f"%(len(sx),sx.min(),sx.max(),d))
maps=[]; worst=0
for m,p in enumerate(PHI):
    u=pm@rotm(p).T; px,py=sg*u[:,1],u[:,0]; B=basis(px,py); row=[]
    for i in range(6):
        h=geo[m][1][i]; c=np.linalg.lstsq(B,h,rcond=None)[0]; worst=max(worst,np.abs(B@c-h).max()); row.append((basis(hi,sy)@c,basis(lo,sy)@c))
    maps.append(row)
print("cubic map pupil -> mirror: worst misfit %.2e mm"%worst)
# validation: the two beams of every source point sit one diffraction order apart, so a wavefront tilt of 1 nm (Noll term 2) must move the pattern 2/NA = 8 nm
tiltcheck=float(np.mean(2*(hi-lo))*34.0/13.5); assert abs(tiltcheck-8.0)<1e-6,tiltcheck; print("VALIDATION: a 1 nm wavefront tilt moves the pattern %.3f nm by this method (2/NA = 8) -> PASS"%tiltcheck)
assert worst<0.1
allh=[np.concatenate([hits[i] for _,hits in geo]) for i in range(6)]; cen=[h.mean(0) for h in allh]; rap=[np.hypot(*(h-c).T).max() for h,c in zip(allh,cen)]
Ap=[np.stack([np.ones(len(h)),h[:,0]-c[0],h[:,1]-c[1],((h-c)**2).sum(1)],1) for h,c in zip(allh,cen)]; Pinv=[np.linalg.pinv(a_) for a_ in Ap]
def run(beta,fmax=1.25,fminfac=8.0,n=300,seed=21,tiltcheck=False):
    rs=np.random.default_rng(seed); out=np.zeros((n,9))
    for t in range(n):
        for i in range(6):
            f=np.exp(rs.uniform(math.log(1/(fminfac*rap[i])),math.log(fmax/rad[i]),300)); an=rs.uniform(0,2*math.pi,300); amp=f**((2-beta)/2)*rs.normal(size=300); ph=rs.uniform(0,2*math.pi,300)
            kx,ky=2*math.pi*f*np.cos(an),2*math.pi*f*np.sin(an)
            ev=lambda h: np.cos(np.outer(h[:,0],kx)+np.outer(h[:,1],ky)+ph)@amp
            w=ev(allh[i]); co=Pinv[i]@w; res=w-Ap[i]@co; sc=0.08/math.sqrt((res**2).mean())
            def W(h): return sc*(ev(h)-np.stack([np.ones(len(h)),h[:,0]-cen[i][0],h[:,1]-cen[i][1],((h-cen[i])**2).sum(1)],1)@co)
            for m in range(9):
                a,b=maps[m][i]; out[t,m]+=-(W(a)-W(b)).mean()*34.0/13.5
    return out
sd=lambda v: float(np.sqrt(np.mean(np.array(v)**2)))
def report(tag,o):
    lin=np.array([r-np.polyval(np.polyfit(XS,r,1),XS) for r in o]); bw=np.array([r-np.polyval(np.polyfit(XS,r,2),XS) for r in o])
    f=3*sd(bw); print("%-64s as built %.3f; offset+rotation %.3f; +bow %.3f (1 sigma) -> per machine %.2f at 3 sigma; two machines with the changing errors: %.2f (%.2f without the bow)"%(tag,sd(o),sd(lin),sd(bw),f,math.hypot(CHANGING,math.sqrt(2)*f),math.hypot(CHANGING,math.sqrt(2)*3*sd(lin))))
    return sd(lin),sd(bw)
R={}
for s in (21,22,23): R["seed%d"%s]=report("1/f^2, 2.5 ripples per footprint, seed %d (n=300)"%s,run(2.0,seed=s))
for beta in (0.0,1.0,2.0,3.0):
    for fm in (1.25,2.5,5.0): R["b%d_f%g"%(beta,fm)]=report("1/f^%d, up to %.1f ripples per footprint diameter"%(beta,2*fm),run(beta,fmax=fm,n=200))
for ff in (2.0,1.0): R["fmin%g"%ff]=report("1/f^2, longest ripple %.0f x used-area radius"%ff,run(2.0,fminfac=ff,n=200))
R={k:[round(v[0],3),round(v[1],3)] for k,v in R.items()}; R['what']='[1 sigma after offset and rotation, 1 sigma after the bow as well], nm'; R['script_sha256']=hashlib.sha256(open(__file__,'rb').read()).hexdigest(); json.dump(R,open(HERE+'/direct17.results.json','w'),indent=1,sort_keys=True)
