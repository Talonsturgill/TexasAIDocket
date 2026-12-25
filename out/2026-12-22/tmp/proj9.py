import numpy as np, math
CAM=np.array([-4.21,1.19,1.97]);LOOK=np.array([5.38,-0.5,-0.47]);FOV=27.9;W,H=1080,1350
f=LOOK-CAM;f/=np.linalg.norm(f);r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f)
F=(H/2)/math.tan(math.radians(FOV/2))
def P(p):
    d=np.array(p,float)-CAM;z=d@f
    return round(W/2+F*(d@r)/z),round(H/2-F*(d@u)/z)
import sys
for name,p in [('lever4',(4.93,1.02,0.1)),('foot1',(5.2,0,0.1)),('wallEnd',(5.5,0,0.06)),('door0 foot',(0,0,0.06))]:
    print(name,P(p))
for XE in (8.0,8.4,9.0):
    print('corner',XE,P((XE,0,0.06)),P((XE,0.9,0.06)),'endwall z=1.5',P((XE,0,1.5)))
for cx,cz,h in [(5.04,0.78,1.42),(5.2,1.0,1.5),(5.3,1.1,1.5),(5.6,1.05,1.55),(5.4,1.2,1.5)]:
    pts=[P((cx+a,y,cz+b)) for a in(-.38,.38) for b in(-.38,.38) for y in(0,h)]
    xs=[p[0] for p in pts];ys=[p[1] for p in pts]
    print('cart',cx,cz,h,min(xs),max(xs),min(ys),max(ys),(max(ys)-min(ys))/H)
for z in (0.3,0.6,0.9,1.2):
    print('pool z',z,P((-0.6,0,z)),P((0,0,z)),P((0.8,0,z)))
print('--')
for h in (1.42,1.5,1.55,1.6):
  for cx in (5.4,5.7,6.0,6.3):
    for cz in (0.6,0.7,0.8):
        c=P((cx,0,cz));t=P((cx,h,cz));b=P((cx-0.3,0,cz+0.15))
        print(h,cx,cz,'centre',c,'top',t[1],'nearbase',b,'frac',round((b[1]-t[1])/H,3))
