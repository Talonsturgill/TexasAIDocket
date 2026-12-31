import numpy as np, sys
W,H=1080,1350
def cam(frm,look,fov):
    f=np.array(frm,float); z=f-np.array(look,float); z/=np.linalg.norm(z)
    x=np.cross([0,1,0],z); x/=np.linalg.norm(x); y=np.cross(z,x)
    t=1/np.tan(np.radians(fov/2)); a=W/H
    def P(p):
        d=np.array(p,float)-f; cx,cy,cz=d@x,d@y,d@z
        if cz>=0: return None
        return ((cx*t/a/(-cz))+1)/2*W, (1-(cy*t/(-cz)))/2*H
    return P
R=float(sys.argv[1]);WC=float(sys.argv[2]);frm=eval(sys.argv[3]);look=eval(sys.argv[4]);fov=float(sys.argv[5])
NB=int(sys.argv[6]); span=float(sys.argv[7]); y0,y1=0.9,2.6
P=cam(frm,look,fov)
d=span/NB
for b in range(NB):
    ph=-span/2+d*(b+0.5)
    out=[]
    for e in (-0.43,0.43):
        a=np.radians(ph+e*d)
        for yy in (y0,y1):
            p=(R*np.sin(a),yy,WC-R*np.cos(a)); q=P(p); out.append(None if q is None else tuple(int(v) for v in q))
    print(b,round(ph,1),out)
for nm,p in [('chair foot',eval(sys.argv[8])),]:
    print(nm,P(p),P((p[0],1.3,p[2])))
