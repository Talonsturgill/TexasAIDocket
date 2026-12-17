import numpy as np,sys
exec(open('cam.py').read().split('P=float')[0])
def aim(cam,pt,sx,sy,fov):
    look=np.array(pt,float)
    for it in range(60):
        q=proj(cam,look,fov,pt);ex,ey=q[0]-sx,q[1]-sy
        f=look-np.array(cam);d=np.linalg.norm(f);f/=d;r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f)
        k=2*d*np.tan(np.radians(fov/2))/H;look=look+r*ex*k-u*ey*k
    return look
SL=float(sys.argv[5]) if len(sys.argv)>5 else 0.7;P=float(sys.argv[1]);cam=eval(sys.argv[2]);fov=float(sys.argv[3]);s=eval(sys.argv[4])
look=aim(cam,(8*P,0,0),s[0],s[1],fov)
for i in range(17):
    a=proj(cam,look,fov,(i*P-SL,0,0));b=proj(cam,look,fov,(i*P+SL,0,0))
    print(2010+i,[round(v) for v in a],[round(v) for v in b],'d=%.1f'%np.linalg.norm(np.array((i*P,0,0))-cam))
PK=3.6+0.76+1.1
print('pole base',[round(v) for v in proj(cam,look,fov,(12*P,0,PK))],'top',[round(v) for v in proj(cam,look,fov,(12*P,4.35,PK))])
for z in(-3.6,3.6):print('edge',z,[round(v) for v in proj(cam,look,fov,(-15,0,z))],[round(v) for v in proj(cam,look,fov,(16*P+15,0,z))])
print('horizon',[round(v) for v in proj(cam,look,fov,(cam[0]+3000,0,cam[2]-3000))],[round(v) for v in proj(cam,look,fov,(cam[0]+3000,0,cam[2]))])
