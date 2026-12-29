import numpy as np, sys
W,H=1080,1350
def look_at(f,t):
    f=np.array(f,float);t=np.array(t,float); z=f-t; z/=np.linalg.norm(z); x=np.cross([0,1,0],z); x/=np.linalg.norm(x); y=np.cross(z,x); return x,y,z
def proj(cam,R,fov,p):
    x,y,z=R; d=np.array(p,float)-cam; xc,yc,zc=d@x,d@y,d@z
    k=(H/2)/np.tan(np.radians(fov/2)); return W/2+k*xc/-zc, H/2-k*yc/-zc
def aim(cam,pt,sx,sy,fov):
    look=np.array(pt,float)
    for i in range(60):
        R=look_at(cam,look); u,v=proj(cam,R,fov,pt); ex,ey=u-sx,v-sy
        d=np.linalg.norm(look-cam); k=2*d*np.tan(np.radians(fov/2))/H
        look=look+R[0]*ex*k-R[1]*ey*k
    return look_at(cam,look)
G=float(sys.argv[1]); EYE=float(sys.argv[2]); YTOP=float(sys.argv[3]); fov=float(sys.argv[4]); camz=float(sys.argv[5]); camx=float(sys.argv[6])
SX,SZ,SC,CY=float(sys.argv[7]),float(sys.argv[8]),float(sys.argv[9]),float(sys.argv[10])
def h_s(s): return -G*(s-8)
cam=np.array([camx,EYE,camz])
sg=h_s(12-SZ)
R=aim(cam,[SX,sg+CY*SC,SZ],800,330,fov)
print('sign face corners', [tuple(int(a) for a in proj(cam,R,fov,[SX+dx*SC*0.53,sg+(CY+dy*0.38)*SC,SZ])) for dx in(-1,1) for dy in(-1,1)])
print('sign foot', [int(a) for a in proj(cam,R,fov,[SX,sg,SZ])])
RC=float(sys.argv[11]); WZ=-6-RC-4.4; XC=float(sys.argv[12])
for x in [-12,-8,-5,-2,1,XC]:
    # nearest path height at wall foot approx
    if x<-RC: s=18+RC*np.pi/2+(-RC-x)
    else:
        phi=np.arctan2(-(WZ+6),x+RC); s=18+RC*min(max(phi,0),np.pi/2)
    hb=h_s(s)
    print('wall x',x,'top',[int(a) for a in proj(cam,R,fov,[x,YTOP,WZ])],'base',[int(a) for a in proj(cam,R,fov,[x,hb,WZ])],'hb %.2f'%hb)
print('horizon y', int(proj(cam,R,fov,[cam[0]-0, EYE, -5000])[1]))
for z in [2,0,-3,-6]:
    print('right wall top at z',z,[int(a) for a in proj(cam,R,fov,[XC,YTOP,z])])
for z in [2,0,-2,-4,-6]:
    print('left edge line z',z,[int(a) for a in proj(cam,R,fov,[-2.1,h_s(12-z),z])], 'right edge',[int(a) for a in proj(cam,R,fov,[2.1,h_s(12-z),z])])
for ph in [0.3,0.8,1.2]:
    x=-RC+(RC+2.1)*np.cos(ph); z=-6-(RC+2.1)*np.sin(ph); print('right edge arc',ph,[int(a) for a in proj(cam,R,fov,[x,h_s(18+RC*ph),z])])
