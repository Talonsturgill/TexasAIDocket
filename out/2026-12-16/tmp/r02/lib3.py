import numpy as np,sys
exec(open('cam.py').read().split('P=float')[0])
def aim(cam,pt,sx,sy,fov):
    look=np.array(pt,float)
    for it in range(60):
        q=proj(cam,look,fov,pt);ex,ey=q[0]-sx,q[1]-sy
        f=look-np.array(cam);d=np.linalg.norm(f);f/=d;r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f)
        k=2*d*np.tan(np.radians(fov/2))/H;look=look+r*ex*k-u*ey*k
    return look
