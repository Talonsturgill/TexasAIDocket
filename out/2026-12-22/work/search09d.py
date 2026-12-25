import numpy as np, random
from proj09 import cam, vis, W, H
random.seed(4)
zs=[-3-i*8/3 for i in range(4)]
hw=1.0; wt=2.5
walls=[(z,-hw,hw,wt) for z in zs]
best=[]
def score(C,L,fov,cart):
    P,Cc=cam(C,L,fov)
    s=0; info={}
    vs=[]
    for z in zs:
        pts=[(x,y,z+0.03) for x in np.linspace(-0.55,0.55,7) for y in np.linspace(0.05,2.1,8)]
        vs.append(np.mean([vis(Cc,p,walls) for p in pts]))
        cs=[P((x,y,z)) for x in (-.65,.65) for y in (0,2.2)]
        xs=[c[0] for c in cs]; ys=[c[1] for c in cs]
        if min(xs)<50 or max(xs)>1050 or min(ys)<120 or max(ys)>1340: return None
        info[z]=(min(xs),max(xs),min(ys),max(ys))
    if min(vs)<0.5: return None
    a=P((cart[0],0,cart[1]));b=P((cart[0],1.6,cart[1]))
    h=(a[1]-b[1])/H
    if h<0.2: return None
    if b[0]>420 or b[0]<40: return None   # cart at left, top below 560
    if a[1]<1100 or a[0]<-60: return None
    # open floor bottom right: project floor edge x=+hw.. camera side edge; want edge above y=800 at x=600
    d1=info[zs[0]]
    s=min(min(vs),0.9)*1.5+min(h,0.36)*3
    return s,vs,info,(a,b,h)
res=[]
for it in range(120000):
    C=(random.uniform(0.8,7),random.uniform(2.5,11),random.uniform(0,10))
    L=(random.uniform(-1,1.5),random.uniform(0.3,1.6),random.uniform(-8,-2))
    fov=random.uniform(26,52)
    cart=(random.uniform(-0.3,0.3),random.uniform(-1.6,1.2))
    r=score(C,L,fov,cart)
    if r: res.append((r[0],C,L,fov,cart,r))
res.sort(key=lambda t:-t[0])
print(len(res))
for r in res[:6]:
    print("C=%s L=%s fov=%.1f cart=%s"%(np.round(r[1],2),np.round(r[2],2),r[3],np.round(r[4],2)))
    print(" vis",np.round(r[5][1],2)," cart top",np.round(r[5][3][1][:2])," base",np.round(r[5][3][0][:2]),"h=%.2f"%r[5][3][2])
    for z,v in r[5][2].items(): print("  door %.1f x %d..%d y %d..%d"%(z,*v))
