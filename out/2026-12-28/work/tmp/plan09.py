import numpy as np,sys
def proj(frm,look,fov,p):
    f=np.array(frm,float);l=np.array(look,float);fw=l-f;fw/=np.linalg.norm(fw)
    r=np.cross(fw,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,fw)
    d=np.array(p,float)-f;x=d@r;y=d@u;z=d@fw
    t=np.tan(np.radians(fov/2));W,H=2160,2700
    return (W/2+x/z/t/(W/H)*W/2, H/2-y/z/t*H/2)
frm=eval(sys.argv[1]);look=eval(sys.argv[2]);fov=float(sys.argv[3])
pts={'full front top L':(-0.164,0.113,0.26),'full front bot R':(-0.006,-0.004,0.26),
'empty front top L':(0.006,0.113,0.362),'empty front bot R':(0.164,-0.004,0.362),'empty bot L':(0.006,-0.004,0.362),
'empty rear rim':(0.085,0.078,0.0),'full rear rim':(-0.085,0.078,-0.1),
'cab face top':(0,0.145,0),'cab top back':(0,0.145,-0.45),'wall 0.6':(0,0.6,-0.47),'row2 bottom':(0,-0.145,0.012),'row3 bottom':(0,-0.28,0.012),
'col edge 0.34':(0.34,0.0,0.0),'col -0.34':(-0.34,0,0)}
for k,p in pts.items(): print(k, ['%.0f'%v for v in proj(frm,look,fov,p)])
