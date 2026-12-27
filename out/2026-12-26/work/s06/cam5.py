# Rebuild camera for slide 06: projection arithmetic, one evaluation per parameter set (no search).
import math, json, sys
PAY=[15000000,25000000,15000000,15450000,15913500,16390905,16882632,17389111,17910784,18448108,19001551,19571598,20158746,20763508,21386413,22028006,22688846,23369511,24070597,24792714,25536496,26302591,27091669,27904419,28741551,29603798]
W,H=1080,1350
def run(K_M,PW,STEP,BETA,PSI,D0,X0PX,YH,FOV,Z0=-1.0):
    f=(H/2)/math.tan(math.radians(FOV/2))
    hmax=K_M*max(PAY)/1e6
    pitch=math.atan((H/2-YH)/f)          # down
    # camera on axis z, looking yaw PSI (0 = straight to sea, -z), positive turns right (+x)
    d=(math.sin(math.radians(PSI)),0,-math.cos(math.radians(PSI)))
    r=(math.cos(math.radians(PSI)),0,math.sin(math.radians(PSI)))
    u=(math.sin(math.radians(PSI+BETA)),0,-math.cos(math.radians(PSI+BETA)))
    # E chosen so pile0 foot (at depth D0 along view) lands... we set E by foot y target
    return f,pitch,d,r,u,hmax
def proj(C,pitch,d,r,f,P):
    v=[P[i]-C[i] for i in range(3)]
    zc=v[0]*d[0]+v[2]*d[2]; xc=v[0]*r[0]+v[2]*r[2]; yc=v[1]
    # pitch down
    z2=zc*math.cos(pitch)-yc*math.sin(pitch); y2=yc*math.cos(pitch)+zc*math.sin(pitch)
    return (W/2+f*xc/z2, H/2-f*y2/z2)
def solve(K_M,PW,STEP,BETA,PSI,D0,X0PX,YH,FOV,EOVER,Z0=-1.0):
    f,pitch,d,r,u,hmax=run(K_M,PW,STEP,BETA,PSI,D0,X0PX,YH,FOV)
    E=EOVER*hmax
    lat=D0*(X0PX-W/2)/f
    p0=(Z0 and 0)  # placeholder
    # pile0 world at (x0, Z0); camera = pile0 - D0*d - lat*r
    x0=0.0
    C=(x0-D0*d[0]-lat*r[0], E, Z0-D0*d[2]-lat*r[2])
    pos=[(x0+k*STEP*u[0], Z0+k*STEP*u[2]) for k in range(26)]
    feet=[];caps=[]
    for k,(x,z) in enumerate(pos):
        h=K_M*PAY[k]/1e6
        feet.append(proj(C,pitch,d,r,f,(x,0,z))); caps.append(proj(C,pitch,d,r,f,(x,h,z)))
    pts=feet+caps
    dmin=min(math.dist(pts[i],pts[j]) for i in range(52) for j in range(i+1,52))
    wpx=[f*PW/ ( (pos[k][0]-C[0])*d[0]+(pos[k][1]-C[2])*d[2]) for k in (0,25)]
    hpx=[feet[k][1]-caps[k][1] for k in range(26)]
    look=(C[0]+100*d[0]*math.cos(pitch), E-100*math.sin(pitch), C[2]+100*d[2]*math.cos(pitch))
    return dict(f=f,E=E,hmax=hmax,cam=C,look=look,pos=pos,feet=feet,caps=caps,dmin=dmin,wpx=wpx,hpx=hpx,pitch=math.degrees(pitch))
if __name__=='__main__':
    a=json.loads(sys.argv[1])
    s=solve(**a)
    print('E %.2f hmax %.2f cam %s look %s pitch %.2f'%(s['E'],s['hmax'],[round(v,3) for v in s['cam']],[round(v,3) for v in s['look']],s['pitch']))
    print('min pair dist %.1f  width px near/far %s'%(s['dmin'],[round(v) for v in s['wpx']]))
    print('feet', [(round(x),round(y)) for x,y in s['feet']])
    print('caps', [(round(x),round(y)) for x,y in s['caps']])
    print('hpx', [round(v) for v in s['hpx']], 'last/first %.2f second/first %.2f'%(s['hpx'][25]/s['hpx'][0], s['hpx'][1]/s['hpx'][0]))
    print('row z end %.1f'%s['pos'][-1][1])
