import numpy as np, random
from proj09 import cam, vis, W, H
random.seed(7)
hw=1.0; wt=2.5
res=[]
for it in range(250000):
    C=(random.uniform(2,9),random.uniform(2.5,8),random.uniform(-1,9))
    L=(random.uniform(-1,2),random.uniform(0.2,1.8),random.uniform(-9,-2))
    fov=random.uniform(26,44); s=random.uniform(1.8,2.7)
    zs=[-3-i*s for i in range(4)]
    walls=[(z,-hw,hw,wt) for z in zs]
    P,Cc=cam(C,L,fov); ok=True; info=[]; vs=[]
    for z in zs:
        cs=[P((x,y,z)) for x in (-.65,.65) for y in (0,2.2)]
        xs=[c[0] for c in cs]; ys=[c[1] for c in cs]
        if min(xs)<200 or max(xs)>985 or min(ys)<200 or max(ys)>1010: ok=False;break
        info.append((min(xs),max(xs),min(ys),max(ys)))
    if not ok: continue
    if info[0][3]-info[0][2]<360: continue
    pat=(random.uniform(0.2,1.6),zs[-1]-random.uniform(1.6,2.4))
    a=P((pat[0],0,pat[1]));b=P((pat[0],1.4,pat[1]))
    if max(a[0],b[0])>1045 or b[1]<160: continue
    for z in zs:
        pts=[(x,y,z+0.03) for x in np.linspace(-0.55,0.55,7) for y in np.linspace(0.05,2.1,8)]
        vs.append(np.mean([vis(Cc,p,walls) for p in pts]))
    if min(vs)<0.8: continue
    pv=np.mean([vis(Cc,(pat[0]+dx,y,pat[1]),walls) for y in np.linspace(0.2,1.4,6) for dx in (-.25,.25)])
    if pv<0.8: continue
    res.append((min(vs)-0.06*C[1],C,L,fov,s,pat,vs,info,(a,b)))
res.sort(key=lambda t:-t[0]); print(len(res))
for r in res[:6]:
    print("C=%s L=%s fov=%.1f s=%.2f pat=%s vis=%s"%(np.round(r[1],2),np.round(r[2],2),r[3],r[4],np.round(r[5],2),np.round(r[6],2)))
    for v in r[7]: print("   door x %d..%d y %d..%d"%v)
    print("   patient base",np.round(r[8][0][:2]),"top",np.round(r[8][1][:2]))
