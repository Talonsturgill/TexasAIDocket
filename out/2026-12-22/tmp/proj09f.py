import numpy as np
from proj09 import cam
rng=np.random.default_rng(3); res=[]
for _ in range(300000):
    cx=rng.uniform(-14,-1); h=rng.uniform(1.8,9); cz=rng.uniform(1.0,12); lx=rng.uniform(0.5,4); ly=rng.uniform(-1.5,1.5); lz=rng.uniform(-1,2); fov=rng.uniform(10,40); pitch=rng.uniform(1.4,1.7)
    P=cam([cx,h,cz],[lx,ly,lz],fov)
    f=[P([i*pitch+0.65,0,0]) for i in range(4)]
    if min(q[2] for q in f)<0.5: continue
    if not(100<f[0][0]<260 and 800<f[0][1]<860 and f[3][0]<655 and f[3][0]>560): continue
    if f[0][1]-f[1][1]<90 or f[1][1]-f[2][1]<118: continue
    lev4=P([3*pitch+0.45,1.02,0.05])
    if lev4[1]<135: continue
    # cart
    ok=None
    for px in np.arange(0,5,0.5):
        for pz in np.arange(1.0,5,0.5):
            pts=[P([px+a,y,pz+b]) for a in(-.33,.33) for b in(-.35,.35) for y in(0,1.5)]
            x0,x1,y0,y1=min(p[0] for p in pts),max(p[0] for p in pts),min(p[1] for p in pts),max(p[1] for p in pts)
            if x0>660 and x1<1050 and y1<1215 and y1>1100 and y0>f[2][1]+120: ok=(px,pz,x0,x1,y0,y1)
    if not ok: continue
    w2=f[1][0]-P([pitch-0.65,0,0])[0]
    res.append((w2,[round(float(v),2) for v in (cx,h,cz,lx,ly,lz,fov,pitch)],[q[:2] for q in f],ok,lev4[:2]))
res.sort(key=lambda r:-r[0])
print(len(res))
for r in res[:6]: print(r)
