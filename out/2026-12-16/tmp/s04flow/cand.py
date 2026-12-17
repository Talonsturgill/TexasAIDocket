import numpy as np, sys
from geo import proj
U0,P=0.9,1.2
h,back,vc,pitch,yaw,EX,fu,fv,FOV=[float(x) for x in sys.argv[1:10]]; EX=int(EX)
import functools; proj=functools.partial(proj,fov=FOV)
cam=np.array([back,h,vc]); y=np.radians(yaw); p=np.radians(pitch)
look=cam+10*np.array([np.cos(y)*np.cos(p),-np.sin(p),np.sin(y)*np.cos(p)])
print('LOOK',[round(x,2) for x in look])
for i in range(7+EX):
  uc=U0+i*P
  pts=proj(cam,look,[(uc-0.3,0,0),(uc+0.3,0,0),(uc,0,-1.5),(uc,0,1.5)])
  print(i,'F' if i<7 else 'G',pts[0][1],pts[1][1],pts[0][1]-pts[1][1],'ends',pts[2],pts[3])
print('horizon',proj(cam,look,[cam+np.array([np.cos(y)*1e4,0,np.sin(y)*1e4])]))
print('falcon base/top',proj(cam,look,[(fu,0,fv),(fu,6.5,fv)]))
print('car nose', proj(cam,look,[(5.2,0,2.6),(5.2,1.4,4.0)]))
