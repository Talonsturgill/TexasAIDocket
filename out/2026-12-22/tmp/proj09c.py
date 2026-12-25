import numpy as np
from proj09 import cam
rng=np.random.default_rng(1); best=(1e9,)
for _ in range(200000):
    cx=rng.uniform(-3.5,-0.5); h=rng.uniform(1.8,2.6); cz=rng.uniform(1.0,4.0); lx=rng.uniform(0.5,4); ly=rng.uniform(-1.5,1.0); lz=rng.uniform(-1,1.5); fov=rng.uniform(28,44); pitch=rng.uniform(1.45,1.8)
    P=cam([cx,h,cz],[lx,ly,lz],fov)
    f=[P([i*pitch+0.65,0,0]) for i in range(4)]
    if min(q[2] for q in f)<0.5: continue
    e=abs(f[0][0]-170)+abs(f[0][1]-850)+abs(f[3][0]-630)+abs(f[3][1]-335)
    if f[1][1]-f[2][1]<118 or f[0][1]-f[1][1]<90: e+=500
    if e<best[0]: best=(e,[round(float(v),2) for v in (cx,h,cz,lx,ly,lz,fov,pitch)],[q for q in f])
print(best)
cx,h,cz,lx,ly,lz,fov,pitch=best[1]
P=cam([cx,h,cz],[lx,ly,lz],fov)
for i in range(4):
    x=i*pitch
    print(i+1,'footL',P([x-0.65,0,0]),'footR',P([x+0.65,0,0]),'lever',P([x+0.45,1.02,0.05]),'topL',P([x-0.65,2.2,0])[:2],'topR',P([x+0.65,2.2,0])[:2])
for c in [(1.5,3.0),(2.0,3.0),(2.5,3.2),(2.0,3.6),(1.2,3.4)]:
    pts=[P([c[0]+a,y,c[1]+b]) for a in(-.33,.33) for b in(-.35,.35) for y in(0,1.5)]
    print('cart',c,'x',min(p[0] for p in pts),max(p[0] for p in pts),'y',min(p[1] for p in pts),max(p[1] for p in pts))
