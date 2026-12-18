import numpy as np, itertools
from sim import *
def area(psi,el,dist,tgt,fov):
    pr,pos=cam(psi,el,dist,tgt,fov)
    # sample pixels, cast ray to y=0
    p,e_=np.radians(psi),np.radians(el)
    f=np.array([np.cos(p)*np.cos(e_),-np.sin(e_),-np.sin(p)*np.cos(e_)])
    r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f); t=np.tan(np.radians(fov)/2)
    hit=0;tot=0
    for px in np.linspace(0,1080,28):
        for py in np.linspace(0,1350,34):
            d=f+r*(px-540)/675*t+u*(675-py)/675*t
            tot+=1
            if d[1]>=0: continue
            s=-pos[1]/d[1]; q=pos+d*s
            if abs(q[0])<SW/2 and abs(q[2])<SD/2: hit+=1
    return hit/tot
best=[]
for psi in range(0,61,5):
 for el in (22,26,30,34):
  for fov in (24,30,36):
   for dist in np.arange(0.3,0.9,0.05):
    for tx in (-0.03,0,0.03,0.06):
     for tz in (-0.03,0,0.03,0.06):
      a=dict(psi=psi,el=el,dist=float(dist),tgt=[tx,0,tz],fov=fov)
      pr,_=cam(**a)
      ok=True
      for i in range(18):
        s=pr((X0,0,z(i)))
        if s is None or not(40<s[0]<1040 and 250<s[1]<1160): ok=False;break
      if not ok: continue
      v=pr((X0,0,z(17)))
      if v[1]<850: continue
      for i in (0,1):
        e=pr((X0+N[i]*U,0,z(i)))
        if e and 0<=e[0]<=1080 and 0<=e[1]<=1350: ok=False
      if not ok: continue
      best.append((area(**a),a))
best.sort(key=lambda b:-b[0])
for b in best[:12]: print(round(b[0],2),b[1])
