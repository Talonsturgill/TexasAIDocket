import numpy as np,sys
def cam(C,L,fov):
    C=np.array(C,float);L=np.array(L,float);f=(L-C);f/=np.linalg.norm(f)
    r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f)
    fp=675/np.tan(np.radians(fov/2))
    def P(p):
        d=np.array(p,float)-C; z=d@f; return (540+fp*(d@r)/z, 675-fp*(d@u)/z)
    return P
C=eval(sys.argv[1]);L=eval(sys.argv[2]);fov=float(sys.argv[3])
P=cam(C,L,fov)
pts={'row3 bot right':(0.226,0.243,0.012),'row3 bot left':(-0.30,0.243,0.012),'chin mid':(0.0,0.125,0),'chin top right':(0.296,0.125,0.0),'chin top left':(-0.46,0.125,0),
'screen top right':(0.296,0.455,0),'screen top left':(-0.46,0.455,0),'lens':(0.035,0.397,0.078),'wrong right top':(0.226,0.398,0.02),'wrong left':(-0.30,0.397,0.02),'desk front right':(0.3,0,0.3),'screen bot right':(0.296,0.125,0)}
for k,v in pts.items(): print(f"{k:18s} {P(v)[0]:7.0f} {P(v)[1]:7.0f}")
