import numpy as np, math, sys
def proj(C,L,fov,pts,asp=0.8):
    C=np.array(C);L=np.array(L);f=L-C;f/=np.linalg.norm(f);r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f)
    t=math.tan(math.radians(fov/2));out=[]
    for p in pts:
        d=np.array(p)-C;x=d@r;y=d@u;z=d@f
        out.append((round(540+540*x/z/(t*asp)),round(675-675*y/z/t)))
    return out
lift=0.12;dw=0.98
def pts(a):
    a=math.radians(a);P=[]
    for s in(-1,1):
        X=s*(0.99-dw*math.cos(a));Z=-3.97-dw*math.sin(a)
        P+=[(X,0.94+lift,Z),(X,2.54+lift,Z)]
    P+=[(0,2.95+lift,-3.83),(0,0.36,-4.45),(0,0,-5.5)]
    return P
for args in [((0.25,0.95,-7.8),(0.1,2.99,-2.2),70,110),((0.2,0.95,-7.0),(0.1,2.7,-2.2),72,120),((0.2,1.0,-6.8),(0.1,2.6,-2.2),72,125),((0.15,0.9,-6.6),(0.05,2.55,-2.2),74,118)]:
    C,L,fov,a=args;print(args,proj(C,L,fov,pts(a)))
print('---')
for args in [((0.0,0.95,-7.8),(0.0,2.99,-2.2),70,135),((0.0,0.95,-7.8),(0.0,2.99,-2.2),72,145),((0.0,0.95,-7.5),(0.0,2.9,-2.2),72,145),((0.0,0.95,-7.4),(0.0,2.85,-2.2),72,150)]:
    C,L,fov,a=args;print(args,proj(C,L,fov,pts(a)))
print('===')
for args in [((0.1,0.95,-7.5),(0.05,3.05,-2.2),72,147),((0.1,0.95,-7.5),(0.05,3.15,-2.2),72,147)]:
    C,L,fov,a=args;print(args,proj(C,L,fov,pts(a)+[(0,0,-4.7),(0,0,-7.0)]))
print('###')
for args in [((0.1,1.15,-7.6),(0.05,2.8,-2.2),78,147),((0.1,1.1,-7.3),(0.05,2.75,-2.2),80,147),((0.1,1.2,-7.2),(0.05,2.6,-2.2),82,150)]:
    C,L,fov,a=args;print(args,proj(C,L,fov,pts(a)+[(0,0,-4.7),(0,0,-6.0)]))
