import numpy as np, itertools
from geo import proj
U0,P=0.9,1.2
import sys
EX=int(sys.argv[1]); NB=7+EX
res=[]
for h in [1.2,1.6,2.0,2.5,3.0,3.5,4.0]:
  for back in [-0.5,-1.5,-3,-5]:
    for vc in [-3.0,-2.0,-1.0,0.0]:
      for pitch in range(8,40,3):
        for yaw in range(0,50,5):  # degrees off +u toward +v
          cam=np.array([back,h,vc]); y=np.radians(yaw); p=np.radians(pitch)
          d=np.array([np.cos(y)*np.cos(p),-np.sin(p),np.sin(y)*np.cos(p)])
          look=cam+d*10
          hz=proj(cam,look,[cam+np.array([np.cos(y)*1e4,0,np.sin(y)*1e4])])[0]
          if hz is None or not (300<hz[1]<760): continue
          ys=[];ok=True
          for i in range(NB):
            uc=U0+i*P
            a,b=proj(cam,look,[(uc-0.3,0,0),(uc+0.3,0,0)])
            if a is None or b is None: ok=False;break
            ys.append((a[1],b[1],a[0]))
          if not ok: continue
          near=min(ys[0][0],2700); far=ys[NB-1][1]; gh=ys[7][0]-far
          if near-far<900: continue
          share=gh/(near-far); h6=ys[6][0]-ys[6][1]
          if h6<30 or ys[0][1]>2600: continue
          res.append((round(share,3),h,back,vc,pitch,yaw,hz[1],h6,ys[0][0],far, ys[NB-1][2]))
res.sort(reverse=True)
for r in res[:25]: print(r)
