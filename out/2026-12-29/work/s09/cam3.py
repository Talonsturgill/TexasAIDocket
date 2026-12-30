import numpy as np, sys
def cam(fr, look, fov):
    fr=np.array(fr,float); look=np.array(look,float)
    f=look-fr; f/=np.linalg.norm(f); r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f)
    fp=675/np.tan(np.radians(fov/2))
    def P(p):
        d=np.array(p,float)-fr; z=d@f; return (round(540+fp*(d@r)/z), round(675-fp*(d@u)/z))
    return P
fr=eval(sys.argv[1]); look=eval(sys.argv[2]); fov=float(sys.argv[3]); S=1.2; PITCH=1.8; BX=-2.7; B0=-5.0
P=cam(fr,look,fov)
print('VP', P(np.array(fr)+[0,0,-1e4]))
ty=0.76
for k in [0,1,2,3,13]:
    z=-k*PITCH; print('A',k,'top',P([0,ty+0.36*S,z]),'base',P([0,ty,z]),'L',P([-.135*S,ty+.3*S,z]),'R',P([.135*S,ty+.3*S,z]))
for k in [0,1,2,13]:
    z=B0-k*PITCH; print('B',k,P([BX-0.16,ty+.3*S,z]),P([BX+.16,ty+.3*S,z]))
for name,p in [('chaircrestL',[0.05,0.98,1.05]),('chaircrestR',[0.5,0.98,0.95]),('seatback',[0.3,0.46,0.85]),('page',[0,ty,0.3]),('pageN',[0,ty,0.44]),('pageF',[0,ty,0.16]),('hp',[-0.36,0.8,0.25]),('tableEndL',[-0.65,ty,0.55]),('tableEndR',[0.65,ty,0.55]),('farwallTop',[0,9,-27]),('farwallBase',[0,0,-27]),('ceilnear',[0,9,-3])]:
    print(name,P(p))
