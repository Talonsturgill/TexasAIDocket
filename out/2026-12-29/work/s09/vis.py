import numpy as np, sys
def cam(fr, look, fov):
    fr=np.array(fr,float); look=np.array(look,float)
    f=look-fr; f/=np.linalg.norm(f); r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f)
    fp=675/np.tan(np.radians(fov/2))
    def P(p):
        d=np.array(p,float)-fr; z=d@f; return np.array([540+fp*(d@r)/z, 675-fp*(d@u)/z, z])
    return P
fr=eval(sys.argv[1]); look=eval(sys.argv[2]); fov=float(sys.argv[3]); S=1.2; PITCH=float(sys.argv[4]); BX=float(sys.argv[5]); B0=float(sys.argv[6])
P=cam(fr,look,fov); ty=0.76
L=[]
for k in range(14): L.append(('A%d'%k,0,-k*PITCH))
for k in range(14): L.append(('B%d'%k,BX,B0-k*PITCH))
R=[]
for n,x,z in L:
    a=P([x-.13*S,ty+.36*S,z]); b=P([x+.13*S,ty+.2*S,z]); R.append((n,min(a[0],b[0]),a[1],max(a[0],b[0]),b[1],a[2]))
R.sort(key=lambda q:q[5])
mn=1
for i,(n,x0,y0,x1,y1,d) in enumerate(R):
    xs=np.linspace(x0,x1,12); ys=np.linspace(y0,y1,6); vis=0; tot=0
    for X in xs:
        for Y in ys:
            tot+=1
            if not any(q[1]<=X<=q[3] and q[2]<=Y<=q[4] for q in R[:i]) and 0<X<1080 and 0<Y<1350: vis+=1
    mn=min(mn,vis/tot)
    if vis/tot<0.25 or i<3: print(n,round(d,1),'vis',round(vis/tot,2),[round(v) for v in (x0,y0,x1,y1)])
print('min',mn); print('VP',P(np.array(fr)+[0,0,-1e4])[:2].round())
