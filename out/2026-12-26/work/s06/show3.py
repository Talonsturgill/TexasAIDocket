import fit, numpy as np, sys, json
def path(s,turn,z0,ex=1.6,x0=0):
    pts=[];x,z=x0,z0;hd=0.0
    for i in range(26):
        pts.append((x,z)); t=i/25; hd=turn*min(1,t*ex)
        x+=s*np.sin(hd); z-=s*np.cos(hd)
    return pts
p=json.loads(sys.argv[1]); ex=p.pop('ex')
fit.path=lambda s,turn,z0: path(s,turn,z0,ex)
rects,hz,g=fit.evalp(**p)
print('hz',round(hz)); 
for i,r in enumerate(rects): print(i,[round(v) for v in r])
print(g[:3]); print([tuple(round(v,2) for v in q) for q in path(p['s'],p['turn'],p['z0'],ex)])
