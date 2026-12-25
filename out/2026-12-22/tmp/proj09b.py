import numpy as np, itertools
from proj09 import cam
best=[]
for cx,h,cz,lx,ly,fov,pitch in itertools.product([-3.4,-2.8,-2.2,-1.6],[1.9,2.1,2.3],[1.6,2.0,2.4,2.8,3.2],[1.5,2.0,2.5,3.0],[0.3,0.6,0.9],[30,34,38],[1.5,1.7]):
    P=cam([cx,h,cz],[lx,ly,0],fov)
    f=[P([i*pitch+0.65,0,0]) for i in range(4)]
    tgt=[(165,850),(None,None),(None,None),(640,335)]
    e=abs(f[0][0]-165)+abs(f[0][1]-850)+abs(f[3][0]-640)+abs(f[3][1]-335)
    if f[1][1]-f[2][1]<118 or f[0][1]-f[1][1]<90: e+=500
    best.append((e,(cx,h,cz,lx,ly,fov,pitch),[q[:2] for q in f]))
best.sort(key=lambda b:b[0])
for b in best[:8]: print(b)
