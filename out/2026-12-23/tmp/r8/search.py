import itertools, math
exec(open('proj.py').read().split("cam=eval")[0])
best=[]
for cy in (1.28,1.32,1.36):
 for cz in (0.9,1.0,1.1):
  for cx in (-0.3,-0.15,0.0):
   for lx in (0.0,0.1,0.2):
    for ly in (0.98,1.0,1.02):
     for fov in (38,42):
      for casex in (0.25,0.35,0.45):
       for casez in (-0.35,-0.45):
        for bxx in (-0.1,0.0,0.1):
         for bxz in (0.2,0.32,0.44):
          cam=[cx,cy,cz]; look=[lx,ly,-0.1]
          ry=-math.atan2(casex-cx, cz-casez)*0.7
          cb=proj(cam,look,fov,box((casex,casez),ry,0.4,0.3,0.125)); r=rng(cb)
          c,s=math.cos(ry),math.sin(ry)
          lid=proj(cam,look,fov,[(casex+dx*c-0.27*s,0.9+0.125+0.27,casez-dx*(-s)*0-0.27*c) for dx in (-0.2,0.2)])
          if min(l[0] for l in lid)<0.53 or max(l[0] for l in lid)>0.97 or min(l[1] for l in lid)<0.13: continue
          if r[0]<0.42 or r[1]>0.97: continue
          bry=-math.atan2(bxx-cx, cz-bxz)+0.25
          br=rng(proj(cam,look,fov,box((bxx,bxz),bry,0.194,0.093,0.08)))
          if br[0]<0.18 or br[1]>0.9 or br[3]>0.89: continue
          be=proj(cam,look,fov,[(0.0,0.9,-0.75)])[0]
          if be[1]<0.49: continue
          bw=br[1]-br[0]; cw=r[1]-r[0]
          best.append((bw+0.5*cw,cam,look,fov,(casex,casez,round(ry,2)),(bxx,bxz,round(bry,2)),[round(v,2) for v in r],[round(v,2) for v in br],be))
best.sort(key=lambda t:-t[0])
for b in best[:8]: print(b)
print(len(best))
