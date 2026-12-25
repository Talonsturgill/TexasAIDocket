import numpy as np
from proj09 import cam
P=cam([-4.21,1.19,1.97],[5.38,-0.5,-0.47],27.9)
def box(px,pz,H=1.45,hw=.36):
    pts=[P([px+a,y,pz+b]) for a in(-hw,hw) for b in(-hw,hw) for y in(0,H)]
    return min(p[0] for p in pts),max(p[0] for p in pts),min(p[1] for p in pts),max(p[1] for p in pts)
print('now',box(6.54,0.78))
for px in np.arange(5.2,7.6,0.2):
    for pz in np.arange(0.0,1.0,0.1):
        b=box(px,pz,1.55)
        if b[0]>=690 and b[1]<=900 and b[3]<=552 and b[2]>=70: print(round(px,1),round(pz,1),b,b[3]-b[2])
