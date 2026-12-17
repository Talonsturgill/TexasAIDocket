import numpy as np
exec(open('lib3.py').read())
rng=np.random.default_rng(1);best=[]
for P in (2.4,3.0):
  for t in range(6000):
    cam=(rng.uniform(-40,60),rng.uniform(1.5,16),rng.uniform(-30,30));fov=rng.uniform(26,56)
    if abs(cam[2])<5 and -5<cam[0]<16*P+5: continue
    sx,sy=rng.uniform(300,800),rng.uniform(500,950)
    try: look=aim(cam,(8*P,0,0),sx,sy,fov)
    except Exception: continue
    pts=[proj(cam,look,fov,(i*P,0.08,0)) for i in range(17)]
    if any(not(90<p[0]<990 and 160<p[1]<1240) for p in pts): continue
    sp=min(np.hypot(pts[i+1][0]-pts[i][0],pts[i+1][1]-pts[i][1]) for i in range(16))
    for side in (1,-1):
      PK=side*(3.6+0.76+1.1);b=proj(cam,look,fov,(12*P,0,PK));tp=proj(cam,look,fov,(12*P,4.35,PK))
      if not(80<b[0]<1000 and 140<tp[1]<1250 and b[1]<1260): continue
      ph=b[1]-tp[1]
      hz=proj(cam,look,fov,(cam[0]+3000*np.sign(8*P-cam[0] or 1),0,cam[2]))[1]
      sc=min(sp,40)/40+min(ph,330)/330
      best.append((sc,round(sp),round(ph),P,side,tuple(round(c,1) for c in cam),round(fov),round(sx),round(sy),round(hz)))
best.sort(reverse=True)
for b in best[:15]:print(b)
