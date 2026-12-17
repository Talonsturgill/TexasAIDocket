import numpy as np,sys
W,H=1080,1350
def proj(cam,look,fov,p):
    cam=np.array(cam,float);f=np.array(look,float)-cam;f/=np.linalg.norm(f)
    r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f)
    d=np.array(p,float)-cam;x,y,z=d@r,d@u,d@f
    fp=(H/2)/np.tan(np.radians(fov/2));return (W/2+fp*x/z,H/2-fp*y/z)
P=float(sys.argv[1]);cam=eval(sys.argv[2]);look=eval(sys.argv[3]);fov=float(sys.argv[4])
for i in range(17):
    a=proj(cam,look,fov,(i*P-1.1,0,0));b=proj(cam,look,fov,(i*P+1.1,0,0))
    print(2010+i,[round(v) for v in a],[round(v) for v in b])
PK=3.6+0.76+1.1
print('pole base',[round(v) for v in proj(cam,look,fov,(12*P,0,PK))],'top',[round(v) for v in proj(cam,look,fov,(12*P,4.35,PK))])
for z in(-3.6,3.6):print('edge',z,[round(v) for v in proj(cam,look,fov,(-5,0,z))],[round(v) for v in proj(cam,look,fov,(16*P+10,0,z))])
print('horizon',[round(v) for v in proj(cam,look,fov,(cam[0]+3000,0,cam[2]-1500))])
