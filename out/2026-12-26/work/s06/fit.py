import numpy as np, itertools, json, sys
pay=[15000000,25000000,15000000,15450000,15913500,16390905,16882632,17389111,17910784,18448108,19001551,19571598,20158746,20763508,21386413,22028006,22688846,23369511,24070597,24792714,25536496,26302591,27091669,27904419,28741551,29603798]
W,H=1080,1350
def path(s,turn,z0,x0=0):
    pts=[];x,z=x0,z0;hd=0.0
    for i in range(26):
        pts.append((x,z))
        t=i/25; hd=turn*t**1.6
        x+=s*np.sin(hd); z-=s*np.cos(hd)
    return pts
def look_at(C,T):
    f=np.array(T)-np.array(C); f/=np.linalg.norm(f)
    r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f); return f,r,u
def proj(P,C,f,r,u,fov):
    d=np.array(P)-np.array(C); z=d@f; F=H/2/np.tan(np.radians(fov)/2)
    return W/2+F*(d@r)/z, H/2-F*(d@u)/z, z
def evalp(s,turn,z0,cam,tgt,fov,k,w):
    f,r,u=look_at(cam,tgt); rects=[]
    for i,(x,z) in enumerate(path(s,turn,z0)):
        h=k*pay[i]/1e6
        xs=[];ys=[]
        for dx in(-w/2,w/2):
          for dz in(-w/2,w/2):
            for y in(-0.3,h):
              a,b,_=proj((x+dx,y,z+dz),cam,f,r,u,fov); xs.append(a); ys.append(b)
        rects.append((min(xs),max(xs),min(ys),max(ys)))
    # horizon
    hz=proj((cam[0]+f[0]*1e5,cam[1],cam[2]+f[2]*1e5),cam,f,r,u,fov)[1]
    gaps=[]
    for i in range(26):
      for j in range(i+1,26):
        a,b=rects[i],rects[j]
        if a[3]<b[2] or b[3]<a[2]: continue
        g=max(b[0]-a[1],a[0]-b[1]); gaps.append((g/ min(a[1]-a[0],b[1]-b[0]),g,i,j))
    return rects,hz,sorted(gaps)[:4]
if __name__=='__main__':
    p=json.loads(sys.argv[1])
    rects,hz,g=evalp(**p)
    print('horizon',round(hz))
    for i,rc in enumerate(rects): print(i,[round(v) for v in rc], 'w',round(rc[1]-rc[0]),'h',round(rc[3]-rc[2]))
    print('min gaps (ratio,px,i,j)',[(round(a,2),round(b,1),i,j) for a,b,i,j in g])
