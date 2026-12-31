import numpy as np, itertools, sys
exec(open('fit08.py').read().split('best=[]')[0])
best=[]
for cx,cy,cz,lx,ly,fov in itertools.product(np.arange(-4.4,0.5,0.4),np.arange(1.6,5.0,0.4),np.arange(1,10,1.0),np.arange(0,8.1,1),np.arange(2,10.1,1),range(36,80,4)):
    q=proj((cx,cy,cz),(lx,ly,-8),fov,pts); e=np.abs(q-tgt).sum(); best.append((e,(cx,cy,cz,lx,ly,fov)))
best.sort()
for b in best[:6]:
    print(round(b[0]),[round(float(v),2) for v in b[1]]); print(proj(b[1][:3],(b[1][3],b[1][4],-8),b[1][5],pts).round())
