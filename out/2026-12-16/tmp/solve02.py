import numpy as np
W,H=1080,1350; P=6.5; X0=-48
def proj(cam,look,fov,p):
    cam=np.array(cam,float);f=np.array(look,float)-cam;f/=np.linalg.norm(f)
    r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f)
    d=np.array(p)-cam;z=d@f;t=np.tan(np.radians(fov/2))
    x=(d@r)/z/(t*W/H);y=(d@u)/z/t
    return np.array([(x+1)/2*W,(1-y)/2*H])
rng=np.random.default_rng(1)
for fov in (22,28,34):
  best=(1e18,None)
  for _ in range(60000):
    v=rng.uniform([-60,8,0,0,-8],[10,40,60,104,8])
    cam=[X0+v[0],v[1],v[2]];look=[X0+v[3],0,v[4]]
    a=proj(cam,look,fov,[X0,0,0]);b=proj(cam,look,fov,[X0+16*P,0,0])
    c=(a[0]-210)**2+(a[1]-1080)**2+(b[0]-880)**2+(b[1]-340)**2
    if c<best[0]: best=(c,v)
  v=best[1];cam=[X0+v[0],v[1],v[2]];look=[X0+v[3],0,v[4]]
  near=np.linalg.norm(proj(cam,look,fov,[X0+P,0,0])-proj(cam,look,fov,[X0,0,0]));far=np.linalg.norm(proj(cam,look,fov,[X0+16*P,0,0])-proj(cam,look,fov,[X0+15*P,0,0]))
  pole=proj(cam,look,fov,[X0+12*P,0,5.3]); top=proj(cam,look,fov,[X0+12*P,4.3,5.3])
  print(fov,round(best[0]),np.round(v,1),'near/far px',round(near),round(far),'pole',np.round(pole),np.round(top))
