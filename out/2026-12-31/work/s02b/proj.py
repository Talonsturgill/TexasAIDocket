import numpy as np, sys
BW=0.026; STEP=0.0032; DAYS=365; LEAD=0.125; TAILR=0.05
Lt=LEAD+STEP*DAYS+TAILR
r0=0.034; p=0.031; PEEL=0.05
C=np.array([float(v) for v in sys.argv[3].split(",")])
SG=1
def spiral(phase):
    # theta from 0 (inner) outward; compute points until arc length Lt
    pts=[]; th=0; s=0; prev=None; ths=[]
    # need theta_max first: iterate
    dth=0.002
    while True:
        r=r0+p*th/(2*np.pi)
        pt=C+r*np.array([np.cos(SG*th+phase),np.sin(SG*th+phase)])
        if prev is not None: s+=np.linalg.norm(pt-prev)
        pts.append(pt); prev=pt; th+=dth
        if s>=Lt: break
    return np.array(pts), th
pts,thmax=spiral(0)
print('turns',thmax/2/np.pi,'outer r',r0+p*thmax/2/np.pi)
def proj(P,CAM,LOOK,fov=50,W=1080,H=1350):
    CAM=np.array(CAM);LOOK=np.array(LOOK)
    f=LOOK-CAM; f/=np.linalg.norm(f); up=np.array([0,1,0.]); r=np.cross(f,up); r/=np.linalg.norm(r); u=np.cross(r,f)
    d=P-CAM; x=d@r; y=d@u; z=d@f
    t=np.tan(np.radians(fov/2)); asp=W/H
    return np.stack([W/2+x/(z*t*asp)*W/2, H/2-y/(z*t)*H/2, z],1)
SG=float(sys.argv[5]) if len(sys.argv)>5 else 1
phase=float(sys.argv[4])-SG*thmax
pts,_=spiral(phase)
P3=np.stack([pts[:,0],np.zeros(len(pts)),pts[:,1]],1)
CAM=[float(a) for a in sys.argv[1].split(',')]; LOOK=[float(a) for a in sys.argv[2].split(',')]
q=proj(P3,CAM,LOOK)
print('bbox x',q[:,0].min(),q[:,0].max(),'y',q[:,1].min(),q[:,1].max())
print('outer end',q[-1], 'inner',q[0])
# band width px at outer end & far side
for i in [len(q)-1, len(q)-200, len(q)//2, 0]:
    a=P3[i]; b=a+np.array([BW,0,0]); c=a+np.array([0,0,BW])
    qa,qb,qc=proj(np.array([a,b,c]),CAM,LOOK)
    print(i, qa[:2].round(), 'bw px x', np.linalg.norm(qb[:2]-qa[:2]).round(), 'z', np.linalg.norm(qc[:2]-qa[:2]).round())
m=(q[:,0]<640)&(q[:,1]>800)
print('in type box',m.sum(), 'leftmost y range at x<400', q[q[:,0]<400][:,1].min() if (q[:,0]<400).any() else None, q[q[:,0]<400][:,1].max() if (q[:,0]<400).any() else None)
for i in [len(q)-1, len(q)-1-int(0.125/0.0006*0.0+0), ]: pass
# snap pos (arc 0.014 from outer end), label start/end
import math
s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]); S=s[-1]-s
for name,u in [('snap',0.014),('lab1',0.105),('line0',0.125)]:
    i=np.argmin(abs(S-u)); print(name,q[i][:2].round())
