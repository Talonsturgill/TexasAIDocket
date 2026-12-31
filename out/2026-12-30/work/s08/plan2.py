import numpy as np,sys
W,H=1080,1350
def cam(frm,look,fov):
    f=np.array(frm,float); l=np.array(look,float); fw=(l-f)/np.linalg.norm(l-f)
    r=np.cross(fw,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,fw)
    fp=(H/2)/np.tan(np.radians(fov/2))
    def P(p):
        d=np.array(p,float)-f; z=d@fw; return np.array((W/2+fp*(d@r)/z, H/2-fp*(d@u)/z))
    return P,f
frm=eval(sys.argv[1]); look=eval(sys.argv[2]); fov=float(sys.argv[3]); pitch=float(sys.argv[4]); rt=float(sys.argv[5])
P,f=cam(frm,look,fov)
X=2.68; z0=0.3; z1=-9.4; Y0=0.8
for zz in [z0,-3,-6,z1]:
    ys=[P([X-rt,Y0+pitch*k,zz]) for k in range(30)]
    # apparent gap: project tube top of k and bottom of k+1 -- visible gap if bottom(k+1) above top(k) in image, from camera's view (approx using silhouette points)
    gaps=[]
    for k in range(29):
        top=P([X,Y0+pitch*k+rt,zz])[1]; bot=P([X,Y0+pitch*(k+1)-rt,zz])[1]
        gaps.append(top-bot)
    print(zz,'x',round(ys[0][0]),'ylo',round(ys[0][1]),'yhi',round(ys[29][1]),'min gap px',round(min(gaps),1),'pitch px',round(ys[0][1]-ys[1][1],1),round(ys[28][1]-ys[29][1],1))
