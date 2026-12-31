import numpy as np, sys
def proj(frm, look, fov, P, W=1080, H=1350):
    f=np.array(look,float)-frm; f/=np.linalg.norm(f)
    r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f)
    out=[]
    t=np.tan(np.radians(fov)/2); a=W/H
    for p in P:
        d=np.array(p,float)-frm; x=d@r; y=d@u; z=d@f
        out.append(((x/z/(t*a)+1)/2*W, (1-y/z/t)/2*H, z))
    return out
frm=np.array(eval(sys.argv[1])); look=eval(sys.argv[2]); fov=float(sys.argv[3])
XT,Y0,P,N,Z0,Z1=2.72,1.9,0.2,30,0.0,-12.0
pts=[(XT,Y0+k*P,z) for k in (0,1,N-2,N-1) for z in (Z0,Z1)]+[(1.9,0,Z0),(1.9,0,Z1),(3,11,Z1),(3,9,Z0)]+[(3,9.2,-1),(3,9.2,-2.2),(1.7,1.4,-1),(1.7,1.4,-11),(3,14,0),(-8,0,-12.8)]
for p,q in zip(pts,proj(frm,look,fov,pts)): print(p, [round(v) for v in q])
