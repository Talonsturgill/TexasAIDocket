import numpy as np, itertools, sys
W,H=1080,1350
def cam(C,L,fov):
    C=np.array(C,float);L=np.array(L,float);f=L-C;f/=np.linalg.norm(f)
    r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f)
    k=(H/2)/np.tan(np.radians(fov/2))
    def P(p):
        d=np.array(p,float)-C;z=d@f
        return (W/2+k*(d@r)/z, H/2-k*(d@u)/z, z)
    return P,C
def vis(C,P3,walls):
    # walls: list of (z, x0,x1,ytop). point visible if segment C->P3 doesn't cross any wall quad nearer
    for (z,x0,x1,yt) in walls:
        if (C[2]-z)*(P3[2]-z)>=0: continue
        t=(z-C[2])/(P3[2]-C[2])
        if t>=0.999: continue
        x=C[0]+t*(P3[0]-C[0]);y=C[1]+t*(P3[1]-C[1])
        if x0<=x<=x1 and 0<=y<=yt: return False
    return True
def report(C,L,fov,zs,hw=1.0,wt=2.5,cart=(-0.1,-0.6),pat=(0.2,-12.6)):
    P,Cc=cam(C,L,fov)
    walls=[(z,-hw,hw,wt) for z in zs]
    out=[]
    for z in zs:
        pts=[(x,y,z+0.03) for x in np.linspace(-0.55,0.55,9) for y in np.linspace(0.05,2.1,12)]
        v=np.mean([vis(Cc,p,walls) for p in pts])
        a=P((-.65,0,z));b=P((.65,2.2,z));c=P((.65,0,z));d=P((-.65,2.2,z))
        out.append("door z=%.1f vis=%.2f x %d..%d y %d..%d h=%d"%(z,v,min(a[0],d[0]),max(b[0],c[0]),min(b[1],d[1]),max(a[1],c[1]),max(a[1],c[1])-min(b[1],d[1])))
    a=P((cart[0],0,cart[1]));b=P((cart[0],1.6,cart[1]))
    out.append("cart base %d,%d top %d,%d h=%d (%.2f)"%(a[0],a[1],b[0],b[1],a[1]-b[1],(a[1]-b[1])/H))
    a=P((pat[0],0,pat[1]));b=P((pat[0],1.35,pat[1]))
    pv=np.mean([vis(Cc,(pat[0],y,pat[1]),walls) for y in np.linspace(0.3,1.35,8)])
    out.append("patient base %d,%d top %d,%d h=%d vis=%.2f"%(a[0],a[1],b[0],b[1],a[1]-b[1],pv))
    for nm,p in [("near floor corner L",(-hw,0,2.0)),("near R",(hw,0,2.0)),("far end R top",(hw,2.7,-14.6)),("far L floor",(-hw,0,-14.6))]:
        q=P(p);out.append("%s %d,%d"%(nm,q[0],q[1]))
    return "\n".join(out)
if __name__=="__main__":
    zs=[-3-i*8/3 for i in range(4)]
    for C,L,fov in [((-4.2,4.6,4.6),(0.1,0.9,-5.0),34),((-5.0,5.2,3.5),(0.0,0.8,-5.5),34),((-5.5,4.2,2.0),(0.0,0.9,-6.0),36),((-3.6,5.6,5.0),(0.1,0.8,-4.6),36)]:
        print(C,L,fov);print(report(C,L,fov,zs));print()
