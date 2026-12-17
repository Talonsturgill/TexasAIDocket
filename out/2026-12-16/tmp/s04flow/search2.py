import numpy as np, sys
from geo import proj
U0,P=0.9,1.2
EX=int(sys.argv[1]); NB=7+EX
res=[]
for fov in [34,40,46,52,62]:
 for h in [1.6,2.0,2.5,3.0,3.5,4.5]:
  for back in [-1,-3,-5,-8,-12]:
    for vc in [-0.5,0.5]:
      for pitch in range(6,40,2):
        for yaw in [0,8,16]:
          cam=np.array([back,h,vc]); y=np.radians(yaw); p=np.radians(pitch)
          d=np.array([np.cos(y)*np.cos(p),-np.sin(p),np.sin(y)*np.cos(p)])
          look=cam+d*10
          hz=proj(cam,look,[cam+np.array([np.cos(y)*1e4,0,np.sin(y)*1e4])],fov)[0]
          if hz is None or not (350<hz[1]<1000): continue
          ys=[];ok=True
          for i in range(NB):
            uc=U0+i*P
            a,b=proj(cam,look,[(uc-0.3,0,0),(uc+0.3,0,0)],fov)
            if a is None or b is None: ok=False;break
            ys.append((a[1],b[1]))
          if not ok or ys[0][0]<2200: continue
          near=min(ys[0][0],2700); far=ys[NB-1][1]; gh=ys[7][0]-far
          share=gh/(near-far); h6=ys[6][0]-ys[6][1]
          if h6<40 or ys[0][1]>2550: continue
          res.append((round(share,3),fov,h,back,vc,pitch,yaw,hz[1],h6,ys[0],far))
res.sort(reverse=True)
for r in res[:12]: print(r)
