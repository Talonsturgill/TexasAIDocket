import numpy as np
W,H=1080,1350
def proj(cam,look,fov,p):
    cam=np.array(cam,float);f=np.array(look,float)-cam;f/=np.linalg.norm(f)
    r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f)
    d=np.array(p)-cam;z=d@f;t=np.tan(np.radians(fov/2))
    x=(d@r)/z/(t*W/H);y=(d@u)/z/t
    return np.array([(x+1)/2*W,(1-y)/2*H]),z
P=4.6;X0=-8*P;sx=lambda i:X0+i*P
rng=np.random.default_rng(3)
for fov in (20,26,32):
  best=(1e18,)
  for _ in range(80000):
    v=rng.uniform([-60,10,10],[0,60,90])
    cam=[sx(0)+v[0],v[1],v[2]];look=[sx(8),0,0]
    a,za=proj(cam,look,fov,[sx(0),0,0]);b,zb=proj(cam,look,fov,[sx(16),0,0])
    # shift: allow screen translation via aim later: compare vector only
    d=b-a; c=(d[0]-920)**2+(d[1]+930)**2
    if c<best[0]:
      pb,_=proj(cam,look,fov,[sx(12),0,5.3]);pt,_=proj(cam,look,fov,[sx(12),4.3,5.3])
      n=np.linalg.norm(proj(cam,look,fov,[sx(1),0,0])[0]-a);fa=np.linalg.norm(b-proj(cam,look,fov,[sx(15),0,0])[0])
      hz,_=proj(cam,[sx(8),0,0],fov,[sx(8)+5000*(sx(8)-cam[0])/abs(sx(8)-cam[0]+1e-9),0,0])
      best=(c,np.round(v,1),round(pb[1]-pt[1]),round(n),round(fa))
  print(fov,best)
