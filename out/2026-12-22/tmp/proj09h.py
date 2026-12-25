import numpy as np
from proj09 import cam
rng=np.random.default_rng(7); res=[]
for _ in range(600000):
    h=rng.uniform(1.1,1.35); cx=rng.uniform(-6,-0.8); cz=rng.uniform(0.6,5); lx=rng.uniform(0.5,6); ly=rng.uniform(-0.5,1.6); lz=rng.uniform(-1,2.5); fov=rng.uniform(22,46); pitch=rng.uniform(1.42,1.7)
    P=cam([cx,h,cz],[lx,ly,lz],fov)
    f=[P([i*pitch+0.65,0,0]) for i in range(4)]
    if min(q[2] for q in f)<0.5: continue
    if not(170<f[0][0]<250 and 820<f[0][1]<860 and 600<f[3][0]<660): continue
    if f[0][1]-f[1][1]<118 or f[1][1]-f[2][1]<84 or f[2][1]-f[3][1]<52: continue
    t3=P([3*pitch+0.65,2.2,0]); l3=P([3*pitch+0.45,1.02,0.05])
    if t3[1]>60 or l3[1]<235: continue
    w3=f[3][0]-P([3*pitch-0.65,0,0])[0]
    res.append((w3,[round(float(v),2) for v in (cx,h,cz,lx,ly,lz,fov,pitch)],[q[:2] for q in f],t3[:2],l3[:2]))
res.sort(key=lambda r:-r[0])
print(len(res))
for r in res[:6]: print(r)
