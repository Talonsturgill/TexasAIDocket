import numpy as np
from proj09 import cam
cx,h,cz,lx,ly,lz,fov,pitch=[-3.01, 2.44, 1.93, 2.27, -0.26, 0.45, 38.62, 1.51]
P=cam([cx,h,cz],[lx,ly,lz],fov)
for c in [(1.6,2.2),(2.0,2.3),(2.4,2.4),(1.8,2.6),(2.2,2.0),(2.6,2.2)]:
    pts=[P([c[0]+a,y,c[1]+b]) for a in(-.33,.33) for b in(-.35,.35) for y in(0,1.5)]
    print('cart',c,'x',min(p[0] for p in pts),max(p[0] for p in pts),'y',min(p[1] for p in pts),max(p[1] for p in pts))
print('wall end', P([3*pitch+0.95,0,0]), P([3*pitch+0.95,1.5,0]))
print('far floor', P([12,0,0]),P([12,0,3]),P([20,0,6]))
