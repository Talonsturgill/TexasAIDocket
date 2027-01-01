exec(open('cam.py').read().split("import sys")[0])
import math
def rot(lx,lz,a,cx,cz): c,s=math.cos(a),math.sin(a); return cx+lx*c+lz*s, cz-lx*s+lz*c
res=[]
for h in [0.17,0.19,0.21,0.23,0.25]:
 for zc in [0.36,0.40,0.44,0.48,0.52]:
  for fov in [38,42,46]:
   for sy in [860,880,900,920]:
    for lapz in [-0.05,0.0,0.05]:
     cbz=lapz+0.11-0.025-0.1725
     frm=[0.04,TOP+h,zc]; pr=aim(frm,[-0.01,LID,cbz],560,sy,fov)
     cb=[pr([*rot(lx,lz,-0.12,-0.01,cbz)][:1]+[LID]+[rot(lx,lz,-0.12,-0.01,cbz)[1]]) for lx in(-0.1175,0.1175) for lz in(-0.1725,0.1725)]
     ys=[p[1] for p in cb]
     lf=[pr([rot(lx,0.11,0.12,0,lapz)[0],TOP+0.008,rot(lx,0.11,0.12,0,lapz)[1]]) for lx in(-0.155,0,0.155)]
     junc=pr([0,TOP,-0.73])[1]
     hgt=min(H,max(ys))-max(0,min(ys))
     if lf[1][1]<1205 and 585<=junc<=700:
      res.append((hgt,h,zc,fov,sy,lapz,int(min(ys)),int(max(ys)),[int(v) for p in lf for v in p],int(junc)))
res.sort(reverse=True)
for r in res[:15]: print(r)
