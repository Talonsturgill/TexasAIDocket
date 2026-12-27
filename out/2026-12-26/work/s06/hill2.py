import numpy as np, sys
pay=np.array([15000000,25000000,15000000,15450000,15913500,16390905,16882632,17389111,17910784,18448108,19001551,19571598,20158746,20763508,21386413,22028006,22688846,23369511,24070597,24792714,25536496,26302591,27091669,27904419,28741551,29603798])/1e6
W,H=1080,1350; K=0.2; WD=0.8
names=['s','h0','turn','ex','cx','cy','cz','tx','tz','fov']
lo=np.array([3.5,-0.5,-1.5,0.8,-40,3,-5,-60,-90,34]); hi=np.array([7,0.5,1.5,3,40,9,40,60,-5,62])
def path(s,h0,turn,ex):
    k=np.arange(26); hd=h0+turn*np.minimum(1,k/25*ex)
    x=np.concatenate([[0],np.cumsum(s*np.sin(hd[:-1]))]); z=3-np.concatenate([[0],np.cumsum(s*np.cos(hd[:-1]))])
    return x,z
def ev(v,full=False):
    s,h0,turn,ex,cx,cy,cz,tx,tz,fov=v
    x,z=path(s,h0,turn,ex)
    if z.min()<-140: return -1e9,None
    C=np.array([cx,cy,cz]); f=np.array([tx,0,tz])-C; f/=np.linalg.norm(f); r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f)
    F=H/2/np.tan(np.radians(fov)/2)
    hz=H/2-F*(-f[1])/np.hypot(f[0],f[2])*0  # approx below
    d=np.array([f[0],0,f[2]]); d/=np.linalg.norm(d); hz=H/2-F*(d@u)/(d@f)
    R=[]
    for i in range(26):
        P=np.array([[x[i]+a,y,z[i]+b] for a in(-WD/2,WD/2) for b in(-WD/2,WD/2) for y in(-0.3,K*pay[i])])-C
        zz=P@f
        if zz.min()<1: return -1e9,None
        sx=W/2+F*(P@r)/zz; sy=H/2-F*(P@u)/zz; R.append((sx.min(),sx.max(),sy.min(),sy.max()))
    R=np.array(R); pen=0
    pen+=max(0,70-R[:,0].min())+max(0,R[:,1].max()-1010)+max(0,R[:,3].max()-1185)+max(0,95-R[:,0].min())
    pen+=max(0,abs(hz-560)-60)
    gmin=9
    for i in range(26):
        for j in range(i+1,26):
            a,b=R[i],R[j]
            if a[3]<b[2]-4 or b[3]<a[2]-4: continue
            g=max(b[0]-a[1],a[0]-b[1]); need=max(7,0.6*min(a[1]-a[0],b[1]-b[0]))
            pen+=max(0,need-g)*3
    wmin=(R[:,1]-R[:,0]).min(); pen+=max(0,10-wmin)*20
    span=R[:,3].max()-R[:,2].min()
    sc=(R[0,3]-R[0,2])+0.5*span-10*pen
    return sc,(R,hz)
rng=np.random.default_rng(int(sys.argv[1])); best=(-1e18,None)
for start in range(12):
    v=np.array([6.027,0.124,0.791,0.912,4.468,9.0,18.611,9.417,-63.152,56.574])+(hi-lo)*0.03*rng.normal(size=10); v=np.clip(v,lo,hi); sc,_=ev(v); step=0.05
    for it in range(1500):
        c=np.clip(v+(hi-lo)*step*rng.normal(size=10)*(rng.random(10)<0.4),lo,hi); s2,_=ev(c)
        if s2>sc: v,sc=c,s2
        if it%300==299: step*=0.6
    if sc>best[0]: best=(sc,v)
sc,v=best; _,(R,hz)=ev(v)
print(round(sc,1),dict(zip(names,np.round(v,3))),'hz',round(hz))
print([ [int(q) for q in r] for r in R])
