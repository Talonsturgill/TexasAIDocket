from fit import *
import sys
rng=np.random.default_rng(int(sys.argv[1])); best=None
for it in range(80000):
    ch=rng.uniform(4,40)
    p=dict(s=rng.uniform(3.6,6),turn=rng.uniform(-0.6,1.2),z0=3,cam=[rng.uniform(-40,40),ch,rng.uniform(5,60)],
           tgt=[rng.uniform(-40,40),0,rng.uniform(-80,-10)],fov=rng.uniform(26,50),k=0.2,w=0.8)
    rects,hz,g=evalp(**p)
    if not (330<hz<620): continue
    if min(r[0] for r in rects)<70 or max(r[1] for r in rects)>1010 or max(r[3] for r in rects)>1260: continue
    if min(r[2] for r in rects)<hz-60: continue
    if g and (g[0][0]<0.5 or g[0][1]<6): continue
    span=max(r[3] for r in rects)-min(r[2] for r in rects)
    sc=span + 15*min(r[1]-r[0] for r in rects)
    if best is None or sc>best[0]: best=(sc,span,p,hz,g[:2])
print(best)
