import numpy as np
exec(open('cam5.py').read().split('P=float')[0])
rng=np.random.default_rng(1)
best=[]
for it in range(60000):
    P=rng.uniform(2.2,3.2);fov=rng.uniform(28,50);h=rng.uniform(2,9)
    side=-1  # camera on the pole's side? pole at z=PKs
    PKs=+(5.46)
    cam=(12*P+rng.uniform(-6,30),h,rng.uniform(-35,-8))
    look=(rng.uniform(-10,40),0,rng.uniform(-6,6))
    try:
        pts=[proj(cam,look,fov,(i*P,0,0)) for i in range(17)]
        # in front check
        f=np.array(look)-np.array(cam);
        if any((np.array((i*P,0,0))-cam)@f<=0 for i in range(17)): continue
        pts=np.array(pts)
        if pts[:,0].min()<80 or pts[:,0].max()>1000 or pts[:,1].min()<300 or pts[:,1].max()>1250: continue
        sep=np.linalg.norm(np.diff(pts,axis=0),axis=1).min()
        pb=proj(cam,look,fov,(12*P,0,PKs));pt=proj(cam,look,fov,(12*P,4.35,PKs))
        if pb[0]<100 or pb[0]>980 or pt[1]<130 or pb[1]>1250: continue
        ht=np.linalg.norm(pb-pt)
        rd=pts[13]-pts[11];rd/=np.linalg.norm(rd)
        ps=pts[12]-pb;dist=np.linalg.norm(ps);ps/=dist
        perp=abs(rd@ps)  # want small (perpendicular)
        hz=proj(cam,look,fov,(cam[0]-3000,0,cam[2]))[1]
        s=min(sep,40)/40*2+min(ht,420)/420*2-perp*3-max(0,dist-250)/250
        if hz<60 or hz>420: continue
        best.append((s,P,fov,cam,look,sep,ht,perp,dist,hz))
    except Exception: pass
best.sort(key=lambda t:-t[0])
for b in best[:8]: print(['%.2f'%x if isinstance(x,float) else (tuple(round(v,1) for v in x) if isinstance(x,tuple) else x) for x in b])
