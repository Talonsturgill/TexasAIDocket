from fit import *
rng=np.random.default_rng(3); best=None
for it in range(60000):
    p=dict(s=rng.uniform(3.6,6),turn=rng.uniform(0,1.8),z0=3,cam=[rng.uniform(-30,30),4.4,rng.uniform(8,40)],
           tgt=[rng.uniform(-30,40),1.5,-60],fov=rng.uniform(30,50),k=0.2,w=0.8)
    rects,hz,g=evalp(**p)
    if not (440<hz<700): continue
    if min(r[0] for r in rects)<70 or max(r[1] for r in rects)>1010 or max(r[3] for r in rects)>1250: continue
    if g and (g[0][0]<0.4 or g[0][1]<5): continue
    sc=rects[0][3]-rects[0][2] + 0.5*(rects[1][3]-rects[1][2]) + 20*min(r[1]-r[0] for r in rects)
    if best is None or sc>best[0]: best=(sc,p,hz,g[:2])
print(best)
