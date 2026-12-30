import numpy as np, sys
def proj(cam, look, fov, p, W=1080, H=1350):
    cam=np.array(cam,float); f=np.array(look,float)-cam; f/=np.linalg.norm(f)
    r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f)
    d=np.array(p,float)-cam; z=d@f; x=d@r; y=d@u
    k=(H/2)/np.tan(np.radians(fov/2)); return round(W/2+k*x/z), round(H/2-k*y/z)
def rot(p, yaw, at):
    c,s=np.cos(yaw),np.sin(yaw); x,y,z=p; return [at[0]+c*x+s*z, y, at[2]-s*x+c*z]
cam=eval(sys.argv[1]); look=eval(sys.argv[2]); fov=float(sys.argv[3])
desk=eval(sys.argv[4]); dyaw=float(sys.argv[5]); hw,hd,top=eval(sys.argv[6])
sd=eval(sys.argv[7]); syaw=float(sys.argv[8])
print('giant top corners', [proj(cam,look,fov,rot([sx*hw,top,sz*hd],dyaw,desk)) for sx in(-1,1) for sz in(-1,1)])
print('giant feet front', [proj(cam,look,fov,rot([sx*hw,0,hd],dyaw,desk)) for sx in(-1,1)])
print('sheet tail end', proj(cam,look,fov,rot([0,0,hd+0.2+1.4],dyaw,desk)))
print('student desk top/feet', [proj(cam,look,fov,rot([sx*0.31,h,sz*0.4],syaw,sd)) for sx in(-1,1) for sz in(-1,1) for h in(0,0.86)])
print('board corners', [proj(cam,look,fov,p) for p in ([-3.6,2.05,-4.9],[3.2,2.05,-4.9],[-3.6,0.92,-4.9],[3.2,0.92,-4.9])])
print('ceiling back', proj(cam,look,fov,[0,5.0,-5]), proj(cam,look,fov,[-4.5,5.0,-5]), proj(cam,look,fov,[-4.5,3.62,-3.35-0.61]), proj(cam,look,fov,[-4.5,0.82,1.6]), 'floor back', proj(cam,look,fov,[0,0,-5]))
