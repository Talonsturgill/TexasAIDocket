import numpy as np, sys
BW=0.026; STEP=float(sys.argv[6]) if len(sys.argv)>6 else 0.0032; DAYS=365; LEAD=0.125; TAILR=0.05
Lt=LEAD+STEP*DAYS+TAILR
r0=0.032; p=0.031
CAM=np.array([float(a) for a in sys.argv[1].split(',')]); LOOK=np.array([float(a) for a in sys.argv[2].split(',')])
C=np.array([float(v) for v in sys.argv[3].split(",")]); P0=np.array([float(v) for v in sys.argv[4].split(",")]); ph=float(sys.argv[5])
def build(Lsp):
    ths=[0];s=0;th=0
    while s<Lsp:
        r=r0+p*th/(2*np.pi); s+=r*0.002; th+=0.002; ths.append(th)
    ths=np.array(ths); thm=ths[-1]; rr=r0+p*ths/(2*np.pi); a=ph-(thm-ths)
    pts=np.stack([C[0]+rr*np.cos(a),C[1]+rr*np.sin(a)],1); E=pts[-1]; T=(pts[-1]-pts[-2]);T/=np.linalg.norm(T)
    d=np.linalg.norm(P0-E); B1=E+T*d*0.4; B2=P0+np.array([0,-1])*d*0.35  # arrive heading toward camera (+z)... reversed later
    tt=np.linspace(0,1,400)[:,None]
    bz=(1-tt)**3*E+3*(1-tt)**2*tt*B1+3*(1-tt)*tt**2*B2+tt**3*P0
    return np.concatenate([pts,bz[1:]])
Lsp=Lt*0.8
for it in range(8):
    P=build(Lsp); L=np.sum(np.linalg.norm(np.diff(P,axis=0),axis=1)); Lsp+=Lt-L
P=P[::-1]  # start at snap
s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))])
def proj(X,fov=50,W=1080,H=1350):
    f=LOOK-CAM; f=f/np.linalg.norm(f); up=np.array([0,1,0.]); r=np.cross(f,up); r/=np.linalg.norm(r); u=np.cross(r,f)
    d=X-CAM; x=d@r; y=d@u; z=d@f; t=np.tan(np.radians(fov/2)); asp=W/H
    return np.stack([W/2+x/(z*t*asp)*W/2, H/2-y/(z*t)*H/2, z],1)
P3=np.stack([P[:,0],np.zeros(len(P)),P[:,1]],1); q=proj(P3)
print('L',s[-1].round(3),'Lsp',round(Lsp,3))
print('bbox x',q[:,0].min().round(),q[:,0].max().round(),'y',q[:,1].min().round(),q[:,1].max().round())
m=(q[:,0]<640)&(q[:,1]>790); print('in type box',m.sum())
sp=q[s>0.25]; print('coil bbox x',sp[:,0].min().round(),sp[:,0].max().round(),'y',sp[:,1].min().round(),sp[:,1].max().round())
for name,u in [('snap',0.014),('lab0',0.03),('lab1',0.105),('line0',0.125),('u0.25',0.25),('tail',s[-1]-0.05)]:
    i=np.argmin(abs(s-u)); a=P3[i]; qq=proj(np.array([a,a+[BW,0,0],a+[0,0,BW]]))
    print(name,q[i][:2].round(), 'bw px',np.linalg.norm(qq[1,:2]-qq[0,:2]).round(),np.linalg.norm(qq[2,:2]-qq[0,:2]).round(),'dist',q[i][2].round(3))
np.save('path.npy',P)
