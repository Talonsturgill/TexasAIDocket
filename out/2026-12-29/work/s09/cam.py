import numpy as np, sys
def cam(fr, look, fov):
    fr=np.array(fr,float); look=np.array(look,float)
    f=look-fr; f/=np.linalg.norm(f); r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f)
    fp=675/np.tan(np.radians(fov/2))
    def P(p):
        d=np.array(p,float)-fr; z=d@f; return (540+fp*(d@r)/z, 675-fp*(d@u)/z, z)
    return P
fr=eval(sys.argv[1]); look=eval(sys.argv[2]); fov=float(sys.argv[3])
P=cam(fr,look,fov)
print('VP', [round(v) for v in P(np.array(fr)+[0,0,-1e4])[:2]])
for k in range(14):
    z=-k*1.75; top=P([0,1.10,z]); base=P([0,0.76,z]); l=P([-.135,1.03,z]); rr=P([.135,1.03,z])
    if k<4 or k>11: print('A',k,[round(v) for v in top[:2]],'base',round(base[1]),'x',round(l[0]),round(rr[0]))
for k in range(14):
    z=-5-k*1.75; c=P([2.7,1.03,z])
    if k<3 or k>11: print('B',k,[round(v) for v in c[:2]])
for name,p in [('chairtop',[1.0,0.98,0.3]),('chairseat',[1.0,0.46,0.4]),('page',[0.33,0.76,0.15]),('pageN',[0.33,0.76,0.35]),('hp',[0.45,0.8,-0.35]),('tableNearR',[0.65,0.76,1.0]),('tableNearL',[-0.65,0.76,1.0])]:
    print(name,[round(v) for v in P(p)[:2]])
