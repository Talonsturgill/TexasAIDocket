import numpy as np, itertools
W,H=1080,1350
import sys
AX,AY=float(sys.argv[1]),float(sys.argv[2])
def proj(cam,look,fov,p):
    f=np.array(look)-cam; f/=np.linalg.norm(f); r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f)
    d=np.array(p)-cam; z=d@f; fl=(H/2)/np.tan(np.radians(fov/2))
    return W/2+fl*(d@r)/z, H/2-fl*(d@u)/z
def tower(floors,cols_a,cols_b,bay=1.3,fh=3.4,base=5.0):
    TW=cols_a*bay+1.6; TD=cols_b*bay+1.6; TH=base+floors*fh+1.2; return TW,TD,TH
best=[]
for floors in [11,12,13]:
  per=int(np.ceil(983*1.06/floors))
  for split in [0.55,0.6,0.65]:
    ca=int(round(per*split)); cb=per-ca
    TW,TD,TH=tower(floors,ca,cb)
    C=np.array([TW/2,TH,TD/2])  # near corner top: front +z face spans x, side +x face spans z
    for phi in [10,15,20,25]:  # bearing from +z toward +x of camera from corner
     for Dc in [60,65,70,75,80,90]:
      for drop in [3,5]:
       for fov in [52,55,58,61]:
        b=np.radians(phi); cam=np.array([C[0]+Dc*np.sin(b),TH-drop,C[2]+Dc*np.cos(b)])
        # aim: corner top at (720,480) -> approximate with look solve iterations
        look=C.copy()
        for it in range(30):
            x,y=proj(cam,look,fov,C); ex,ey=x-AX,y-AY
            if abs(ex)<.5 and abs(ey)<.5: break
            f=look-cam; d=np.linalg.norm(f); f/=d; r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f)
            k=2*d*np.tan(np.radians(fov/2))/H; look=look+r*ex*k-u*ey*k
        pts={}
        for sx in [-1,1]:
          for sz in [-1,1]:
            for yy in [0,TH]:
              pts[(sx,sz,yy)]=proj(cam,look,fov,[sx*TW/2,yy,sz*TD/2])
        xs=[p[0] for p in pts.values()]; ys=[p[1] for p in pts.values()]
        if min(xs)<30 or max(xs)>1050 or max(ys)>1340: continue
        lefttop=pts[(-1,1,TH)]
        pass
        chair_px=3.6/np.linalg.norm(cam-C)*(H/2)/np.tan(np.radians(fov/2))
        basey=max(ys)
        best.append((chair_px,floors,ca,cb,phi,Dc,drop,fov,round(basey),round(lefttop[0]),round(lefttop[1]),round(min(xs)),round(max(xs))))
best.sort(reverse=True)
for b in best[:15]: print(b)
