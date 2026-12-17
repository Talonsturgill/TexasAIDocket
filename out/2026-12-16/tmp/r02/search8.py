import numpy as np
exec(open('cam5.py').read().split('P=float')[0])
rng=np.random.default_rng(5);best=[]
for it in range(200000):
    P=rng.uniform(2.0,3.0);fov=rng.uniform(34,60);h=rng.uniform(5,22)
    cam=(16*P+rng.uniform(2,25),h,rng.uniform(-3,3));look=(rng.uniform(-10,30),0,rng.uniform(-5,5))
    f=np.array(look)-np.array(cam)
    if any((np.array((i*P,0,0))-cam)@f<=1 for i in range(17)) or (np.array((12*P,4.35,-5.46))-cam)@f<=1: continue
    pts=np.array([proj(cam,look,fov,(i*P,0,0)) for i in range(17)])
    if pts[:,0].min()<90 or pts[:,0].max()>990 or pts[:,1].min()<200 or pts[:,1].max()>1200: continue
    sep=np.linalg.norm(np.diff(pts,axis=0),axis=1).min()
    if sep<16 or not (230<pts[:,0].mean()<420): continue
    pb=proj(cam,look,fov,(12*P,0,-5.46));pt=proj(cam,look,fov,(12*P,4.35,-5.46))
    if pb[0]>990 or pb[0]<90 or pt[1]<140 or pb[1]>1220: continue
    hz=proj(cam,look,fov,(cam[0]-3000,0,cam[2]))[1]
    if hz<50 or hz>330: continue
    ht=np.linalg.norm(pb-pt);rd=pts[13]-pts[11];rd/=np.linalg.norm(rd);ps=pts[12]-pb;dist=np.linalg.norm(ps);ps/=dist;perp=abs(rd@ps)
    s=min(ht,380)/380*3-perp*3-dist/300+min(sep,30)/30
    best.append((round(s,2),round(P,2),round(fov,1),tuple(round(v,1) for v in cam),tuple(round(v,1) for v in look),round(sep),round(ht),round(perp,2),round(dist),round(hz)))
best.sort(key=lambda t:-t[0])
for b in best[:10]: print(b)
