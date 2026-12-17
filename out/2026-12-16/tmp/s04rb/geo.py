import numpy as np, sys
from PIL import Image, ImageDraw
def look(cam, tgt, vfov, W=1080, H=1350):
    cam=np.array(cam,float); f=np.array(tgt,float)-cam; f/=np.linalg.norm(f)
    r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); up=np.cross(r,f)
    fp=(H/2)/np.tan(np.radians(vfov/2))
    def P(p):
        d=np.array(p,float)-cam; z=d@f
        return (W/2+fp*(d@r)/z, H/2-fp*(d@up)/z)
    return P
def run(name, cam, tgt, vfov, U0=0.9, N=12):
    P=look(cam,tgt,vfov); im=Image.new('RGB',(1080,1350),(110,80,130)); g=ImageDraw.Draw(im)
    # horizon
    hz=P((cam[0]+1e4*(tgt[0]-cam[0]),0,cam[2]+1e4*(tgt[2]-cam[2])))
    g.line([(0,hz[1]),(1080,hz[1])],fill=(200,150,200))
    for i in range(N):
        u=U0+i*1.2; pts=[P((x,0,z)) for x,z in [(u-.3,-1.5),(u+.3,-1.5),(u+.3,1.5),(u-.3,1.5)]]
        g.polygon(pts,fill=(245,240,235) if i<7 else (70,50,90))
    # stop bar at v=2.4 to 2.85 along u 0..ROAD
    for (a,b) in [((0,0,2.6),(16,0,2.6))]:
        g.line([P(a),P(b)],fill=(255,255,0),width=3)
    im.save(f'out/2026-12-16/tmp/s04rb/{name}.png'); im.resize((432,540)).save(f'out/2026-12-16/tmp/s04rb/{name}-s.png')
# u,y,v : convert to x,y,z = u,y,v
cfgs={
 'a':((-1.2,0.4,0.0),(6,0,0.0),74),
 'b':((-1.0,0.4,-2.6),(5,0,0.8),74),   # diagonal from the bar ends
 'c':((-2.0,0.45,-4.0),(5,0,1.0),60),
}
for k,v in cfgs.items(): run(k,*v)
def stats(cam,tgt,vfov,U0=0.9):
    P=look(cam,tgt,vfov); out=[]
    for i in range(12):
        u=U0+i*1.2; ys=[P((x,0,z))[1] for x in (u-.3,u+.3) for z in (-1.5,0,1.5)]
        out.append(round(P((u,0,0))[1]))
    return out
cfg2={
 'd':((-1.5,1.0,0.0),(4,0,0.0),60),
 'e':((-1.6,0.9,-3.4),(4.5,0,0.6),62),
 'f':((-1.2,0.6,-3.0),(4.0,0,0.6),66),
 'g':((-2.5,1.2,-4.5),(4.5,0,0.4),52),
}
if __name__=='__main__':
    for k,v in cfg2.items(): run(k,*v); print(k,stats(*v))
