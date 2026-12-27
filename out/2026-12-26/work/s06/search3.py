import fit, numpy as np, sys
from fit import *
def path(s,turn,z0,ex=1.6,x0=0):
    pts=[];x,z=x0,z0;hd=0.0
    for i in range(26):
        pts.append((x,z)); t=i/25; hd=turn*min(1,t*ex)
        x+=s*np.sin(hd); z-=s*np.cos(hd)
    return pts
rng=np.random.default_rng(int(sys.argv[1])); best=None
for it in range(70000):
    ex=rng.uniform(1,3)
    fit.path=lambda s,turn,z0,ex=ex: path(s,turn,z0,ex)
    p=dict(s=rng.uniform(3.5,7),turn=rng.uniform(0.3,2.0),z0=3,cam=[rng.uniform(-20,20),rng.uniform(3,9),rng.uniform(5,30)],
           tgt=[rng.uniform(-10,60),0,rng.uniform(-60,-5)],fov=rng.uniform(34,60),k=0.2,w=0.8)
    rects,hz,g=fit.evalp(**p)
    if not (420<hz<680): continue
    if min(r[0] for r in rects)<70 or max(r[1] for r in rects)>1010 or max(r[3] for r in rects)>1270: continue
    if g and (g[0][0]<0.5 or g[0][1]<6): continue
    xs=[ (r[0]+r[1])/2 for r in rects]
    h0=rects[0][3]-rects[0][2]; wmin=min(r[1]-r[0] for r in rects)
    sc=h0+15*wmin
    if best is None or sc>best[0]: best=(sc,h0,wmin,ex,p,hz,g[:2])
print(best)
