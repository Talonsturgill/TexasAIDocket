import numpy as np, sys
def run(a, T, cam, fov, sx, sy, W=1080, H=1350):
    th=-np.pi/2+a
    def w(x,y,z): return np.array([T[0]+x*np.cos(th)+z*np.sin(th), y, T[1]-x*np.sin(th)+z*np.cos(th)])
    cam=np.array(cam,float)
    def view(look):
        f=look-cam; f/=np.linalg.norm(f); r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f)
        def P(p):
            d=p-cam; z=d@f; t=np.tan(np.radians(fov/2))
            return np.array([W/2+(d@r)/z/t*(H/2), H/2-(d@u)/z/t*(H/2)])
        return P,r,u
    pt=w(0,0.741,0); look=pt.copy()
    for i in range(60):
        P,r,u=view(look); q=P(pt); e=q-[sx,sy]
        if abs(e).max()<.3: break
        d=np.linalg.norm(look-cam); k=2*d*np.tan(np.radians(fov/2))/H
        look=look+r*e[0]*k-u*e[1]*k
    names={'S0head':(-.52,1.25,-.75),'S1head':(.52,1.25,-.75),'S2head':(.52,1.25,.75),'S3head':(-.52,1.25,.75),
     'S0sh':(-.52,1.02,-.8),'S1sh':(.52,1.02,-.8),'S2sh':(.52,1.02,.8),'S3sh':(-.52,1.02,.8),
     'L0':(-.52,.85,-.4),'L1':(.52,.85,-.4),'L2':(.52,.85,.4),'L3':(-.52,.85,.4),
     'nearL':(1.2,.741,.6),'nearR':(1.2,.741,-.6),'farL':(-1.2,.741,.6),'farR':(-1.2,.741,-.6),'paper':(.35,.75,0),
     'S2chairfloor':(.52,0,1.1),'wall3m':None}
    for n,p in names.items():
        if p is None: continue
        q=P(w(*p)); print(f'{n:13s} {q[0]:7.0f} {q[1]:7.0f}')
    for y in (1.0,2.0,3.0,4.0):
        q=P(np.array([T[0],y,-3.2])); print('backwall y',y,round(q[1]))
a,tx,tz,cx,cy,cz,fov,sx,sy=map(float,sys.argv[1:])
run(a,(tx,tz),(cx,cy,cz),fov,sx,sy)
