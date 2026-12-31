import numpy as np, sys
def proj(frm, look, fov, P, W=1080, H=1350):
    frm=np.array(frm,float); f=np.array(look,float)-frm; f/=np.linalg.norm(f)
    r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f)
    t=np.tan(np.radians(fov)/2); a=W/H; out=[]
    for p in P:
        d=np.array(p,float)-frm; x=d@r; y=d@u; z=d@f
        out.append(((x/z/(t*a)+1)/2*W, (1-y/z/t)/2*H, z))
    return out
if __name__=="__main__":
  pass
frm=eval(sys.argv[1]); look=eval(sys.argv[2]); fov=float(sys.argv[3])
XT,Y0,P,N=float(sys.argv[4]) if len(sys.argv)>4 else 2.58,1.9,0.2,30
Z0,Z1=0.0,-12.0
for z in (Z0,Z1):
    q=proj(frm,look,fov,[(XT,Y0+k*P,z) for k in range(N)])
    ys=[v[1] for v in q]; xs=[v[0] for v in q]
    print('z',z,'x',round(min(xs)),round(max(xs)),'y top',round(min(ys)),'bot',round(max(ys)),'min sp',round(min(np.diff(sorted(ys))),1))
for name,p in [('floor near',(1.75,0,0)),('floor far',(1.75,0,-12)),('top near wall',(3,8.25,0)),('end wall top',(0,9,-12.9)),('endwall floor left',(-3,0,-12.9)),('lamp',(3,9.3,-0.6))]:
    print(name,[round(v) for v in proj(frm,look,fov,[p])[0]])
