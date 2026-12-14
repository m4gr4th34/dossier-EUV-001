import sys, io, contextlib, math
sys.path.insert(0,'/tmp/ref2/repo/blueprint13')
buf=io.StringIO()
with contextlib.redirect_stdout(buf):
    import gate13 as G
CT=G.CT
for pitch in (36.0,40.0):
    old=(CT.NA,CT.PITCH,CT.CD,CT.D); CT.NA,CT.PITCH,CT.CD,CT.D=0.33,pitch,pitch/2,G.LAM/(pitch*0.33)
    R=math.sqrt(0.2/4); c=CT.D/2; x,y=CT.quad(R,c)
    for bl in (3.0,3.35,4.0):
        b=CT.nils(CT.harmonics(x,y,dz=50.0),blur=bl,flare=0.05); print(pitch,bl,[round(float(v),3) for v in b])
    CT.NA,CT.PITCH,CT.CD,CT.D=old
