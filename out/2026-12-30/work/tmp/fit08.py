import numpy as np, itertools
def proj(frm, look, fov, P, W=1080, H=1350):
    frm=np.array(frm,float); f=np.array(look,float)-frm; f/=np.linalg.norm(f)
    r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f)
    t=np.tan(np.radians(fov)/2); a=W/H; out=[]
    for p in P:
        d=np.array(p,float)-frm; x=d@r; y=d@u; z=d@f
        out.append(((x/z/(t*a)+1)/2*W, (1-y/z/t)/2*H))
    return np.array(out)
XT,Y0,P,N=2.58,1.9,0.2,30; YT=Y0+29*P
pts=[(XT,Y0,0),(XT,YT,0),(XT,Y0,-12),(XT,YT,-12)]
tgt=np.array([(985,1185),(925,560),(390,1150),(400,930)])
best=[]
for cx,cy,cz,lx,ly,fov in itertools.product(np.arange(-2.8,1.0,0.4),np.arange(1.6,4.6,0.4),np.arange(2,10,1.0),np.arange(-1,3.1,0.5),np.arange(2,7.1,0.5),range(40,76,4)):
    q=proj((cx,cy,cz),(lx,ly,-8),fov,pts); e=np.abs(q-tgt).sum(); best.append((e,(cx,cy,cz,lx,ly,fov)))
best.sort(); 
for b in best[:8]: print(round(b[0]),[round(float(v),2) for v in b[1]])
