import numpy as np, itertools
exec(open('fit08.py').read().split('tgt=')[0])
tgt=np.array([(1000,1195),(935,600),(420,1150),(430,880)])
best=[]
for cx,cy,cz,lx,ly,lz,fov in itertools.product(np.arange(-6.4,-1,0.6),np.arange(1.6,4.4,0.4),np.arange(2,10,1.0),np.arange(0,8.1,1),np.arange(4,16.1,2),(-4,-8,-12),range(44,84,4)):
    q=proj((cx,cy,cz),(lx,ly,lz),fov,pts); e=np.abs(q-tgt).sum(); best.append((e,(cx,cy,cz,lx,ly,lz,fov)))
best.sort()
for b in best[:5]:
    print(round(b[0]),[round(float(v),2) for v in b[1]]); print(proj(b[1][:3],b[1][3:6],b[1][6],pts).round().tolist())
