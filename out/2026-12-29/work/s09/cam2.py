import numpy as np, sys
def cam(fr, look, fov):
    fr=np.array(fr,float); look=np.array(look,float)
    f=look-fr; f/=np.linalg.norm(f); r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f)
    fp=675/np.tan(np.radians(fov/2))
    def P(p):
        d=np.array(p,float)-fr; z=d@f; return (round(540+fp*(d@r)/z), round(675-fp*(d@u)/z))
    return P
fr=eval(sys.argv[1]); look=eval(sys.argv[2]); fov=float(sys.argv[3]); S=1.2; PITCH=float(sys.argv[4]) if len(sys.argv)>4 else 1.75; BX=float(sys.argv[6]) if len(sys.argv)>6 else 2.7; B0=float(sys.argv[5]) if len(sys.argv)>5 else -4
P=cam(fr,look,fov)
print('VP', P(np.array(fr)+[0,0,-1e4]))
ty=0.76
for k in [0,1,2,3,13]:
    z=-k*PITCH; print('A',k,'top',P([0,ty+0.36*S,z]),'base',P([0,ty,z]),'L',P([-.135*S,ty+.3*S,z]),'R',P([.135*S,ty+.3*S,z]))
for k in [0,1,13]:
    z=B0-k*PITCH; print('B',k,P([BX,ty+.3*S,z]))
for name,p in [('chairtop',[0.3,0.98,0.95]),('chairseatF',[0.3,0.46,1.2]),('page',[0,ty,0.25]),('pageN',[0,ty,0.39]),('hp',[-0.35,0.8,0.2]),('tableEndL',[-0.65,ty,0.5]),('tableEndR',[0.65,ty,0.5]),('farwallTop',[0,9,-28]),('farwallBase',[0,0,-28])]:
    print(name,P(p))
