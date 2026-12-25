import numpy as np, random
from proj09 import cam, vis, W, H
random.seed(21)
def floor_hit(C,L,fov,sx,sy):
    C=np.array(C,float);f=np.array(L,float)-C;f/=np.linalg.norm(f);r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f)
    k=(H/2)/np.tan(np.radians(fov/2)); d=f+r*(sx-W/2)/k+u*(H/2-sy)/k
    t=-C[1]/d[1]; return C+d*t
res=[]
for it in range(400000):
    C=(random.uniform(3,9),random.uniform(2.4,6),random.uniform(0,9))
    L=(random.uniform(-1,2),random.uniform(0.0,1.8),random.uniform(-9,-2))
    fov=random.uniform(30,50); s=random.uniform(2.2,2.7)
    zs=[-3-i*s for i in range(4)]
    walls=[(z,-1.0,-0.65,2.5) for z in zs]+[(z,-0.65,0.65,2.2) for z in zs]
    P,Cc=cam(C,L,fov); ok=True; info=[]; vs=[]
    for z in zs:
        cs=[P((x,y,z)) for x in (-.65,.65) for y in (0,2.2)]
        xs=[c[0] for c in cs]; ys=[c[1] for c in cs]
        if min(xs)<150 or max(xs)>930 or min(ys)<330 or max(ys)>860: ok=False;break
        info.append((min(xs),max(xs),min(ys),max(ys)))
    if not ok: continue
    if info[0][3]-info[0][2]<390: continue
    ch=floor_hit(C,L,fov,220,1310)
    if ch[2]>zs[0]+6 or ch[2]<zs[0]+1.0: continue
    a=P(ch);b=P(ch+np.array([0,1.6,0])); chh=(a[1]-b[1])/H
    if chh<0.36: continue
    pat=(random.uniform(0.0,1.4),zs[-1]-random.uniform(1.5,2.3))
    pa=P((pat[0],0,pat[1]));pb=P((pat[0],1.4,pat[1]))
    if max(pa[0],pb[0])>1000 or pb[1]<220: continue
    for z in zs:
        pts=[(x,y,z+0.03) for x in np.linspace(-0.55,0.55,7) for y in np.linspace(0.05,2.1,8)]
        vs.append(np.mean([vis(Cc,p,walls) for p in pts]))
    if min(vs)<0.85: continue
    pv=np.mean([vis(Cc,(pat[0]+dx,y,pat[1]),walls) for y in np.linspace(0.2,1.4,6) for dx in (-.25,.25)])
    if pv<0.9: continue
    res.append((min(vs)+chh+(info[0][3]-info[0][2])/1000,C,L,fov,s,pat,vs,info,(pa,pb),pv,ch,chh,b))
res.sort(key=lambda t:-t[0]); print(len(res))
for r in res[:8]:
    print("C=%s L=%s fov=%.1f s=%.2f pat=%s vis=%s pv=%.2f"%(np.round(r[1],2),np.round(r[2],2),r[3],r[4],np.round(r[5],2),np.round(r[6],2),r[9]))
    for v in r[7]: print("   door x %d..%d y %d..%d"%v)
    print("   patient base",np.round(r[8][0][:2]),"top",np.round(r[8][1][:2]), " cart at",np.round(r[10],2),"h=%.2f top=%s"%(r[11],np.round(r[12][:2])))
