import numpy as np
from proj09 import cam
def report(v):
    cx,h,cz,lx,ly,lz,fov,pitch=v
    P=cam([cx,h,cz],[lx,ly,lz],fov)
    for i in range(4):
        x=i*pitch
        print(i,'footL',P([x-0.65,0,0]),'footR',P([x+0.65,0,0]),'lever',P([x+0.45,1.02,0.05])[:2],'h1.6L',P([x-0.65,1.6,0])[:2],'topR',P([x+0.65,2.2,0])[:2])
    print('wall end',P([3*pitch+1.0,0,0])[:2],P([3*pitch+1.0,1.5,0])[:2],'horizon',P([cx+1e4*(lx-cx),h,cz+1e4*(lz-cz)])[1])
    best=[]
    for px in np.arange(2,12,0.25):
        for pz in np.arange(0.6,5,0.2):
            pts=[P([px+a,y,pz+b]) for a in(-.4,.4) for b in(-.4,.4) for y in(0,1.45)]
            x0,x1,y0,y1=min(p[0] for p in pts),max(p[0] for p in pts),min(p[1] for p in pts),max(p[1] for p in pts)
            if x0>690 and x1<1045 and y0>128: best.append((y1-y0,round(px,2),round(pz,2),x0,x1,y0,y1))
    best.sort(reverse=True)
    for b in best[:5]: print(' cart',b)
    for y in (990,1100,1210):
        for x in (80,320,1000):
            pass
    print('floor pts', P([-1.0,0,0.8])[:2],P([0,0,1.5])[:2],P([1,0,2.5])[:2], 'hinge0 at heights', P([-0.65,0.3,0])[:2],P([-0.65,1.0,0])[:2])
report([-4.21, 1.19, 1.97, 5.38, -0.5, -0.47, 27.91, 1.48])
