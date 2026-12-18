from search import *
best=[]
for psi in range(40,71,5):
 for el in (20,23,26,29):
  for fov in (26,30,34,38):
   for dist in np.arange(0.3,0.7,0.04):
    for tx in (-0.04,-0.02,0,0.02):
     for tz in (-0.04,-0.02,0,0.02,0.04):
      a=dict(psi=psi,el=el,dist=float(dist),tgt=[tx,0,tz],fov=fov)
      pr,_=cam(**a)
      ok=True
      for i in range(3,18):
        s=pr((X0,0,z(i)))
        if s is None or not(20<s[0]<1060 and 200<s[1]<1130): ok=False;break
        e=pr((X0+N[i]*U,0,z(i)))
        if i<17 and e[0]>400: ok=False;break
      if not ok: continue
      v=pr((X0,0,z(17)))
      if v[1]<950: continue
      e=pr((X0+N[2]*U,0,z(2)))
      if not (e[1]<520 and e[0]>500): continue
      ok2=True
      for i in (0,1):
        e=pr((X0+N[i]*U,0,z(i)))
        if e and 0<=e[0]<=1080 and 0<=e[1]<=1350: ok2=False
        q=pr((SW/2,0,z(i)))
        if not(q and 0<q[0]<1080 and 0<q[1]<1350): ok2=False
      if not ok2: continue
      best.append((area(**a),a))
best.sort(key=lambda b:-b[0])
for b in best[:10]: print(round(b[0],2),b[1])
