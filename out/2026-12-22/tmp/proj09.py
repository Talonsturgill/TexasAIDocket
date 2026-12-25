import numpy as np, sys
def cam(frm, look, fov):
    frm=np.array(frm,float); look=np.array(look,float)
    f=look-frm; f/=np.linalg.norm(f); r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f)
    F=675/np.tan(np.radians(fov/2))
    def P(p):
        d=np.array(p,float)-frm; z=d@f
        return (round(540+F*(d@r)/z), round(675-F*(d@u)/z), round(z,2))
    return P
def show(frm, look, fov, pitch=1.6, n=4, cart=None):
    P=cam(frm,look,fov); print('cam',frm,look,fov)
    for i in range(n):
        x=i*pitch
        print(' door',i+1,'footL',P([x-0.65,0,0]),'footR',P([x+0.65,0,0]),'lever',P([x+0.45,1.02,0.05]),'topL',P([x-0.65,2.2,0])[:2],'topR',P([x+0.65,2.2,0])[:2])
    if cart:
        cx,cz=cart
        pts=[P([cx+a,y,cz+b]) for a in(-.33,.33) for b in(-.35,.35) for y in(0,1.5)]
        print(' cart x',min(p[0] for p in pts),max(p[0] for p in pts),'y',min(p[1] for p in pts),max(p[1] for p in pts))
    print(' wall end', P([n*pitch-0.6,0,0])[:2], 'horizon y', P([frm[0]+ (look[0]-frm[0])*1000, frm[1], frm[2]+(look[2]-frm[2])*1000])[1])
show([-2.4,2.0,3.2],[2.4,0.75,0],34,cart=(-0.2,2.0))
show([-2.0,1.9,3.6],[2.2,0.8,0],36,cart=(0.6,2.4))
show([-1.6,1.8,4.2],[2.4,0.8,0],34,pitch=1.5,cart=(-0.6,1.8))
