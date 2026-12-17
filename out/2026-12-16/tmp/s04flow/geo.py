import numpy as np, sys
def proj(cam, look, pts, fov=62, W=2160, H=2700):
    c=np.array(cam,float); f=np.array(look,float)-c; f/=np.linalg.norm(f)
    r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f)
    t=np.tan(np.radians(fov)/2); out=[]
    for p in pts:
        d=np.array(p,float)-c; z=d@f
        if z<=0: out.append(None); continue
        x=(d@r)/z/(t*W/H); y=(d@u)/z/t
        out.append((round((x+1)/2*W),round((1-y)/2*H)))
    return out
U0,P=0.9,1.2
def run(cam,look,fov=62,v=0.0):
    print('cam',cam,'look',look,'fov',fov)
    for i in range(12):
        uc=U0+i*P
        a,b=proj(cam,look,[(uc-0.3,0,v),(uc+0.3,0,v)],fov)
        L,Rr=proj(cam,look,[(uc,0,-1.5),(uc,0,1.5)],fov)
        print(i,'fresh' if i<7 else 'ghost', 'y',a and a[1],b and b[1],'h',a and b and a[1]-b[1],'xL..xR',L,Rr)
    print('horizon', proj(cam,look,[(1000,0,400)],fov))
if __name__=="__main__":
 for spec in sys.argv[1:]:
  cam,look,fov,v=eval(spec); run(cam,look,fov,v)
