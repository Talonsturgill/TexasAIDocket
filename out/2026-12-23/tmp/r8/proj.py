import numpy as np, sys, math
def proj(cam, look, fov, pts, aspect=0.8):
    cam=np.array(cam); f=np.array(look)-cam; f/=np.linalg.norm(f)
    r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f)
    t=math.tan(math.radians(fov/2)); out=[]
    for p in pts:
        d=np.array(p)-cam; x=d@r; y=d@u; z=d@f
        out.append((round(0.5+x/(z*t*aspect)/2,3), round(0.5-y/(z*t)/2,3)))
    return out
def box(at, ry, w, d, h, y0=0.9):
    c,s=math.cos(ry),math.sin(ry); pts=[]
    for dx in (-w/2,w/2):
        for dz in (-d/2,d/2):
            for yy in (y0, y0+h):
                pts.append((at[0]+dx*c+dz*s, yy, at[1]-dx*s+dz*c))
    return pts
def rng(ps):
    xs=[p[0] for p in ps]; ys=[p[1] for p in ps]; return (min(xs),max(xs),min(ys),max(ys))
cam=eval(sys.argv[1]); look=eval(sys.argv[2]); fov=float(sys.argv[3])
case=eval(sys.argv[4]); bx=eval(sys.argv[5])
# case body + lid upright approx (lid top at back edge, height D*sin)
cb=box(case[:2],case[2],0.40,0.30,0.125)
c,s=math.cos(case[2]),math.sin(case[2])
lid=[]
for dx in (-0.2,0.2):
    bxz=(case[0]+dx*c+(-0.15)*s, case[1]-dx*s+(-0.15)*c)
    lid.append((bxz[0],0.9+0.125+0.30*math.sin(2.0-math.pi/2+math.pi/2)*1.0,bxz[1]))
print('case', rng(proj(cam,look,fov,cb)), 'lid top', proj(cam,look,fov,lid))
print('box', rng(proj(cam,look,fov,box(bx[:2],bx[2],0.194,0.093,0.08))))
print('backedge left', proj(cam,look,fov,[(-0.8,0.9,-0.62),(0,0.9,-0.62)]))
