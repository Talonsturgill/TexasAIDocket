import numpy as np, itertools
W,H=1080,1350; TOP=0.5; LID=TOP+0.016
def cam(frm,look,fov):
    f=np.array(frm);l=np.array(look);fw=(l-f)/np.linalg.norm(l-f);up=np.array([0,1,0]);r=np.cross(fw,up);r/=np.linalg.norm(r);u=np.cross(r,fw)
    t=np.tan(np.radians(fov/2));
    def proj(p):
        d=np.array(p)-f;z=d@fw;x=d@r/z/t/(W/H);y=d@u/z/t
        return ((x+1)/2*W,(1-y)/2*H)
    return proj
def aim(frm,pt,sx,sy,fov):
    look=np.array(pt,float)
    for i in range(60):
        pr=cam(frm,look,fov);q=pr(pt);ex,ey=q[0]-sx,q[1]-sy
        f=np.array(frm);fw=(look-f);d=np.linalg.norm(fw);fw/=d;r=np.cross(fw,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,fw)
        k=2*d*np.tan(np.radians(fov/2))/H
        look=look+r*ex*k-u*ey*k
    return cam(frm,look,fov)
import sys
for h,zc,fov,sy in itertools.product([0.13,0.16,0.19],[0.30,0.36,0.42],[44,50],[930,1000]):
    frm=[0.04,TOP+h,zc]; pr=aim(frm,[-0.01,LID,-0.045],560,sy,fov)
    c=[pr([x,LID,z]) for x in(-0.13,0.11) for z in(-0.21,0.13)]
    ys=[p[1] for p in c]; xs=[p[0] for p in c]
    wall=pr([0,TOP,-0.73])[1]; rail=pr([0,0.6,-0.74])[1]; top_wall=pr([0,2.8,-0.76])[1]
    hgt=min(H,max(ys))-max(0,min(ys))
    print(h,zc,fov,sy,'cb y',int(min(ys)),int(max(ys)),'h',int(hgt),'x',int(min(xs)),int(max(xs)),'junction',int(wall),'rail',int(rail))
print('---')
for h,zc,fov,sy in [(0.16,0.40,46,950),(0.17,0.40,46,960),(0.15,0.38,46,950),(0.16,0.38,48,960)]:
    frm=[0.04,TOP+h,zc]; pr=aim(frm,[-0.01,LID,-0.045],560,sy,fov)
    c=[pr([x,LID,z]) for x in(-0.13,0.11) for z in(-0.21,0.13)]
    ys=[p[1] for p in c]; xs=[p[0] for p in c]
    print(h,zc,fov,sy,'cb',[int(v) for v in(min(ys),max(ys),min(xs),max(xs))],'junc',int(pr([0,TOP,-0.73])[1]),'0.55',int(pr([0,0.55,-0.75])[1]),'0.6',int(pr([0,0.6,-0.75])[1]),'wall@y0 h?', [round(y,2) for y in np.linspace(0.5,1.6,12) if abs(pr([0,y,-0.76])[1])<60], 'pen', [int(v) for v in pr([-0.02,LID,0.08])], 'tableNear y1350 z?')
