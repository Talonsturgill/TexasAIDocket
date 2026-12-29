import math, sys, json
from PIL import Image, ImageDraw
import numpy as np
P = json.loads(sys.argv[1])
CAM = np.array(P['cam']); FOV = P['fov']; W, H = 540, 675
az, el = math.radians(P['az']), math.radians(P['el'])
sun = np.array([math.sin(az)*math.cos(el), math.sin(el), math.cos(az)*math.cos(el)])
psi = math.radians(P['psi']); S = np.array(P.get('S',[0,0]),dtype=float)
def rotY(v):  # three.js rotation.y: x' = x cos + z sin, z' = -x sin + z cos
    x, y, z = v; return np.array([x*math.cos(psi) + z*math.sin(psi), y, -x*math.sin(psi) + z*math.cos(psi)])
def world(v): return rotY(v) + np.array([S[0], 0, S[1]])
def shadow(p): return p - p[1]/sun[1]*sun
# camera: look at target
t = math.tan(math.radians(FOV/2))
FC = np.array([P['sign'][0], P.get('fcy', 2.16), P['sign'][1]]); TX, TY = P['px'][0]/2, P['px'][1]/2
yaw = math.atan2(FC[0]-CAM[0], -(FC[2]-CAM[2])); pit = 0.0
def basis(yaw, pit):
    f = np.array([math.sin(yaw)*math.cos(pit), math.sin(pit), -math.cos(yaw)*math.cos(pit)]); r = np.cross(f, [0,1,0]); r /= np.linalg.norm(r); u = np.cross(r, f); return f, r, u
for it in range(60):
    f, r, u = basis(yaw, pit); d = FC - CAM; z = d@f; sx = W/2 + (d@r)/z/t*H/2; sy = H/2 - (d@u)/z/t*H/2
    yaw += (sx - TX)/(H/2)*t*0.9; pit -= (sy - TY)/(H/2)*t*0.9
f, r, u = basis(yaw, pit); print('yaw', round(math.degrees(yaw),1), 'pitch', round(math.degrees(pit),1))
def proj(p):
    d = p - CAM; z = d @ f
    if z <= 0.05: return None
    return (W/2 + (d@r)/z/t*H/2, H/2 - (d@u)/z/t*H/2)
def box(x0,x1,y0,y1,z0,z1,n=6):
    return [world(np.array([x,y,z])) for x in np.linspace(x0,x1,n) for y in np.linspace(y0,y1,n) for z in np.linspace(z0,z1,n)]
if 'G' in P:
    BY0, BZ0, BX0 = P['broom']; S = np.array([0.0,0.0]); m = shadow(world(np.array([0, BY0, BZ0]))); S = np.array(P['G']) - np.array([m[0], m[2]]); print('S', S.round(2))
parts = {'hopper': box(-1.12,1.12,1.02,2.76,-3.0,-0.9), 'cab': box(-1.12,1.12,0.62,2.6,0.95,2.6), 'tank': box(-1,1,1.08,1.92,-0.1,0.8), 'chassis': box(-1,1,0.4,0.75,-3,2.7)}
BY, BZ, BX = P['broom']
sl = sun.copy(); # broom disc facing sun: circle in plane perpendicular to sun
a1 = np.cross(sun, [0,1,0]); a1/=np.linalg.norm(a1); a2 = np.cross(sun, a1)
for s in (1,-1):
    c = world(np.array([s*BX, BY, BZ])); parts['broom%d'%s] = [c + 0.56*(math.cos(q)*a1 + math.sin(q)*a2) for q in np.linspace(0, 2*math.pi, 40)]
img = Image.new('RGB', (W, H), (120,170,230)); dr = ImageDraw.Draw(img)
# ground grid
for x in np.arange(-6, 10, 1.0):
    pts = [proj(np.array([x, 0, z])) for z in np.linspace(-0.3, -40, 60)]; pts = [p for p in pts if p]
    if len(pts) > 1: dr.line(pts, fill=(90,90,110) if abs(x-2.3)>0.01 and abs(x+2.3)>0.01 else (255,220,0))
for z in np.arange(-1, -40, -1.0):
    pts = [proj(np.array([x, 0, z])) for x in np.linspace(-6, 10, 30)]; pts = [p for p in pts if p]
    if len(pts) > 1: dr.line(pts, fill=(90,90,110))
from itertools import combinations
def hull(pts):
    pts = sorted(set(pts));
    if len(pts) < 3: return pts
    def cr(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lo=[];
    for p in pts:
        while len(lo)>=2 and cr(lo[-2],lo[-1],p)<=0: lo.pop()
        lo.append(p)
    up=[]
    for p in reversed(pts):
        while len(up)>=2 and cr(up[-2],up[-1],p)<=0: up.pop()
        up.append(p)
    return lo[:-1]+up[:-1]
inframe = False
for k, pts in parts.items():
    sh = [proj(shadow(p)) for p in pts]; sh = [(round(a,1), round(b,1)) for a,b in [q for q in sh if q]]
    if len(sh) > 2: dr.polygon(hull(sh), fill=(30,40,110) if 'broom' not in k else (60,20,90))
    for p in pts:
        q = proj(p)
        if q and 0 <= q[0] <= W and 0 <= q[1] <= H: inframe = True
F = np.array(P['sign']); 
for y in (0, 1.69, 2.64):
    q = proj(np.array([F[0], y, F[1]])); 
    if q: dr.ellipse([q[0]-4,q[1]-4,q[0]+4,q[1]+4], fill=(255,0,0))
img.save(P['out']); print('sweeper in frame:', inframe)
