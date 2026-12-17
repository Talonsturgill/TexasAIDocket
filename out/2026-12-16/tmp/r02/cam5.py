import numpy as np,sys
W,H=1080,1350
def proj(cam,look,fov,p):
    cam=np.array(cam,float);f=np.array(look,float)-cam;f/=np.linalg.norm(f)
    r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f)
    d=np.array(p,float)-cam;x,y,z=d@r,d@u,d@f
    fp=(H/2)/np.tan(np.radians(fov/2));return np.array((W/2+fp*x/z,H/2-fp*y/z))
P=float(sys.argv[1]);cam=eval(sys.argv[2]);look=eval(sys.argv[3]);fov=float(sys.argv[4]);SL=float(sys.argv[5]) if len(sys.argv)>5 else 0.5
PK=-(3.6+0.76+1.1)
prev=None
for i in range(17):
    c=proj(cam,look,fov,(i*P,0,0));a=proj(cam,look,fov,(i*P-SL,0,0));b=proj(cam,look,fov,(i*P+SL,0,0))
    print(2010+i,c.round(),'len %.0f'%np.linalg.norm(b-a),'' if prev is None else 'sep %.0f'%np.linalg.norm(c-prev));prev=c
print('pole base',proj(cam,look,fov,(12*P,0,PK)).round(),'top',proj(cam,look,fov,(12*P,4.35,PK)).round())
for z in(-3.6,3.6):print('edge',z,proj(cam,look,fov,(-60,0,z)).round(),proj(cam,look,fov,(16*P+10,0,z)).round())
print('horizon',proj(cam,look,fov,(cam[0]-3000,0,cam[2]-3000)).round(), proj(cam,look,fov,(cam[0]-3000,0,cam[2])).round())
