import numpy as np
from proj09 import cam
rng=np.random.default_rng(5); res=[]
for _ in range(400000):
    cx=rng.uniform(-9,-1); h=rng.uniform(1.6,3.4); cz=rng.uniform(1.0,8); lx=rng.uniform(0.5,4); ly=rng.uniform(-1.5,1.5); lz=rng.uniform(-1,2); fov=rng.uniform(14,40); pitch=rng.uniform(1.4,1.7)
    P=cam([cx,h,cz],[lx,ly,lz],fov)
    f=[P([i*pitch+0.65,0,0]) for i in range(4)]
    if min(q[2] for q in f)<0.5: continue
    if not(90<f[0][0]<280 and 760<f[0][1]<860 and 540<f[3][0]<655): continue
    if f[0][1]-f[1][1]<88 or f[1][1]-f[2][1]<116: continue
    lev4=P([3*pitch+0.45,1.02,0.05])
    if lev4[1]<135: continue
    ok=None
    for px in np.arange(0,6,0.4):
        for pz in np.arange(0.8,5,0.4):
            pts=[P([px+a,y,pz+b]) for a in(-.33,.33) for b in(-.35,.35) for y in(0,1.5)]
            if min(p[2] for p in pts)<0.5: continue
            x0,x1,y0,y1=min(p[0] for p in pts),max(p[0] for p in pts),min(p[1] for p in pts),max(p[1] for p in pts)
            if x0>f[1][0]+290 and x1<1050 and y1<1215 and y1>1000 and y0>f[2][1]+118 and (ok is None or (y1-y0)>(ok[5]-ok[4])): ok=(round(px,1),round(pz,1),x0,x1,y0,y1)
    if not ok: continue
    w2=f[1][0]-P([pitch-0.65,0,0])[0]
    res.append((w2,[round(float(v),2) for v in (cx,h,cz,lx,ly,lz,fov,pitch)],[q[:2] for q in f],ok,lev4[:2]))
res.sort(key=lambda r:-r[0])
print(len(res))
for r in res[:8]: print(r)
res.sort(key=lambda r:r[1][1])
print('lowest cams'); 
for r in res[:6]: print(r)
