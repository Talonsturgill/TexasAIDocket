import numpy as np, random
from proj09 import cam, vis, W, H
random.seed(11)
res=[]
for it in range(300000):
    C=(random.uniform(3,9),random.uniform(3,8),random.uniform(0,9))
    L=(random.uniform(-1,2),random.uniform(0.2,1.8),random.uniform(-9,-2))
    fov=random.uniform(28,44); s=random.uniform(2.2,2.7)
    zs=[-3-i*s for i in range(4)]
    walls=[(z,-1.0,-0.65,2.5) for z in zs]+[(z,-0.65,0.65,2.2) for z in zs]
    P,Cc=cam(C,L,fov); ok=True; info=[]; vs=[]
    for z in zs:
        cs=[P((x,y,z)) for x in (-.65,.65) for y in (0,2.2)]
        xs=[c[0] for c in cs]; ys=[c[1] for c in cs]
        if min(xs)<170 or max(xs)>930 or min(ys)<250 or max(ys)>960: ok=False;break
        info.append((min(xs),max(xs),min(ys),max(ys)))
    if not ok: continue
    if info[0][3]-info[0][2]<400: continue
    pat=(random.uniform(0.0,1.4),zs[-1]-random.uniform(1.5,2.3))
    a=P((pat[0],0,pat[1]));b=P((pat[0],1.4,pat[1]))
    if max(a[0],b[0])>1000 or b[1]<220: continue
    for z in zs:
        pts=[(x,y,z+0.03) for x in np.linspace(-0.55,0.55,7) for y in np.linspace(0.05,2.1,8)]
        vs.append(np.mean([vis(Cc,p,walls) for p in pts]))
    if min(vs)<0.85: continue
    pv=np.mean([vis(Cc,(pat[0]+dx,y,pat[1]),walls) for y in np.linspace(0.2,1.4,6) for dx in (-.25,.25)])
    if pv<0.9: continue
    res.append((min(vs)-0.08*C[1]+(info[0][3]-info[0][2])/1000,C,L,fov,s,pat,vs,info,(a,b),pv))
res.sort(key=lambda t:-t[0]); print(len(res))
for r in res[:8]:
    print("C=%s L=%s fov=%.1f s=%.2f pat=%s vis=%s pv=%.2f"%(np.round(r[1],2),np.round(r[2],2),r[3],r[4],np.round(r[5],2),np.round(r[6],2),r[9]))
    for v in r[7]: print("   door x %d..%d y %d..%d"%v)
    print("   patient base",np.round(r[8][0][:2]),"top",np.round(r[8][1][:2]))
