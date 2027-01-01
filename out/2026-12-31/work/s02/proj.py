import numpy as np,sys,json
def proj(cam,look,fov,pts):
    cam=np.array(cam,float);f=np.array(look,float)-cam;f/=np.linalg.norm(f)
    r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f)
    fp=675/np.tan(np.radians(fov/2));out=[]
    for p in pts:
        d=np.array([p[0],0,p[1]])-cam;z=d@f
        out.append((round(540+fp*(d@r)/z),round(675-fp*(d@u)/z)))
    return out
cfg=json.loads(sys.argv[1])
print(proj(cfg['cam'],cfg['look'],cfg['fov'],cfg['path']))
