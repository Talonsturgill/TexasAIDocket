import numpy as np
from proj09 import cam
cx,h,cz,lx,ly,lz,fov,pitch=[-3.01, 2.44, 1.93, 2.27, -0.26, 0.45, 38.62, 1.51]
P=cam([cx,h,cz],[lx,ly,lz],fov)
for px in np.arange(-1.5,3.01,0.25):
  for pz in np.arange(0.6,3.0,0.2):
    pts=[P([px+a,y,pz+b]) for a in(-.33,.33) for b in(-.35,.35) for y in(0,1.5)]
    if min(p[2] for p in pts)<0.3: continue
    x0,x1,y0,y1=min(p[0] for p in pts),max(p[0] for p in pts),min(p[1] for p in pts),max(p[1] for p in pts)
    if 1100<y1<1260 or (x1<1060 and x0>640 and y1>900): print(round(px,2),round(pz,2),x0,x1,y0,y1)
