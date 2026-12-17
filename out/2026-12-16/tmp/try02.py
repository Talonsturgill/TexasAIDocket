import numpy as np,sys
W,H=1080,1350
def proj(cam,look,fov,p):
    cam=np.array(cam,float);f=np.array(look,float)-cam;f/=np.linalg.norm(f)
    r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f)
    d=np.array(p)-cam;z=d@f;t=np.tan(np.radians(fov/2))
    x=(d@r)/z/(t*W/H);y=(d@u)/z/t
    return np.round([(x+1)/2*W,(1-y)/2*H]).astype(int)
P=float(sys.argv[1]);X0=-8*P;sx=lambda i:X0+i*P
for cs in sys.argv[2:]:
  ci,h,cz,li,lz,fov=map(float,cs.split(','))
  cam=[sx(ci),h,cz];look=[sx(li),0,lz]
  pts={'s0':[sx(0),0,0],'s4':[sx(4),0,0],'s8':[sx(8),0,0],'s12':[sx(12),0,0],'s16':[sx(16),0,0],'poleB':[sx(12),0,5.3],'poleT':[sx(12),4.3,5.3],'nearcurb16':[sx(16),0,4.4],'farcurb0':[sx(0),0,-4.4]}
  print(cs,{k:list(proj(cam,look,fov,v)) for k,v in pts.items()})
