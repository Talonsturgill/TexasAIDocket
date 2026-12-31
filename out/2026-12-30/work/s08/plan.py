import numpy as np,sys
W,H=1080,1350
def cam(frm,look,fov):
    f=np.array(frm,float); l=np.array(look,float); fw=(l-f)/np.linalg.norm(l-f)
    r=np.cross(fw,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,fw)
    fp=(H/2)/np.tan(np.radians(fov/2))
    def P(p):
        d=np.array(p,float)-f; z=d@fw; return (W/2+fp*(d@r)/z, H/2-fp*(d@u)/z, z)
    return P
frm=eval(sys.argv[1]); look=eval(sys.argv[2]); fov=float(sys.argv[3])
P=cam(frm,look,fov)
X=2.7; z0=0.3; z1=-12.6
for k in [0,10,20,27,29]:
    y=0.8+0.26*k
    a=P([X,y,z0]); b=P([X,y,z1])
    print(k, [round(v) for v in a],[round(v) for v in b])
# spacing at far end
ys=[P([X,0.8+0.26*k,z1])[1] for k in range(30)]
print('far pitch px',round(ys[0]-ys[1],1),round(ys[28]-ys[29],1))
ys=[P([X,0.8+0.26*k,(z0+z1)/2])[1] for k in range(30)]
print('mid pitch px',round(ys[0]-ys[1],1),round(ys[28]-ys[29],1), 'mid x', round(P([X,4,(z0+z1)/2])[0]))
print('far wall corners', [ [round(v) for v in P(p)[:2]] for p in [[-3,0,-15],[3,0,-15],[-3,10,-15],[3,10,-15]]])
print('left wall near', [ [round(v) for v in P(p)[:2]] for p in [[-3,0,0],[-3,8,0],[-3,0,-15],[-3,8,-15]]])
print('lamps', [round(v) for v in P([0,2.6,-15])])
