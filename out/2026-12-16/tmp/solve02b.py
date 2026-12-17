import numpy as np
W,H=1080,1350; P=6.5; X0=-48
def proj(cam,look,fov,p):
    cam=np.array(cam,float);f=np.array(look,float)-cam;f/=np.linalg.norm(f)
    r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f)
    d=np.array(p)-cam;z=d@f;t=np.tan(np.radians(fov/2))
    x=(d@r)/z/(t*W/H);y=(d@u)/z/t
    return np.array([(x+1)/2*W,(1-y)/2*H]), z
rng=np.random.default_rng(2)
for P in (4.5,5.5,6.5):
 X0=-8*P
 for fov in (30,38,46):
  best=(1e18,None)
  for _ in range(40000):
    v=rng.uniform([-10,5,5,-60,-8],[30,25,50,60,8])
    cam=[X0+16*P+v[0],v[1],v[2]];look=[X0+16*P+v[3],0,v[4]]
    (a,za)=proj(cam,look,fov,[X0,0,0]);(b,zb)=proj(cam,look,fov,[X0+16*P,0,0])
    if za<1 or zb<1: continue
    (pb,_)=proj(cam,look,fov,[X0+12*P,0,5.3]);(pt,_)=proj(cam,look,fov,[X0+12*P,4.3,5.3])
    c=(a[0]-230)**2+(a[1]-420)**2+(b[0]-1000)**2+(b[1]-760)**2+ 4*max(0,330-(pb[1]-pt[1]))**2 + (pb[0]-760)**2*0.5
    if c<best[0]: best=(c,v,pb,pt)
  c,v,pb,pt=best
  print(P,fov,round(c),np.round(v,1),'pole',np.round(pb),np.round(pt))
