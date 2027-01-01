import json, numpy as np, sys, itertools
d=json.load(open('/home/user/TexasAIDocket/out/2026-12-31/work/tmp06/geo.json'))
P=np.array(d['P']); Q=np.array(d['poses']); L=d['L']; BT=0.045
W,H=1080,1350; A=W/H
def corners(fx,fz,y):
    out=[]
    for cx,cz in [(fx,fz),(fx,-fz),(-fx,-fz),(-fx,fz)]:
        x=Q[:,0]+cx*np.cos(Q[:,2])+cz*np.sin(Q[:,2]); z=Q[:,1]-cx*np.sin(Q[:,2])+cz*np.cos(Q[:,2])
        out.append(np.stack([x,np.full_like(x,y),z],-1))
    return np.stack(out,1) # N,4,3
C0=corners(0.55*L,0.24*L,BT); C1=corners(0.55*L,0.24*L,BT+0.5*L)
ALLP=np.concatenate([C0.reshape(-1,3),C1.reshape(-1,3)])
def basis(F,T):
    f=T-F; f/=np.linalg.norm(f); r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f); return f,r,u
def tang(X,F,f,r,u):
    Y=X-F; z=Y@f; return (Y@r)/z,(Y@u)/z,z
def solve(F,T,top=170,bot=1290,x0=50,x1=1030):
    f,r,u=basis(F,T); a,b,z=tang(ALLP,F,f,r,u)
    if (z<=0.05).any(): return None
    # use view offset: choose tanh and center shift so bounds map exactly to box
    # px = (a/(th*A)+1)/2*W + sx ; want [x0,x1]; py=(1-b/th)/2*H + sy
    th1=(a.max()-a.min())/(A*(x1-x0)/W*2)
    th2=(b.max()-b.min())/((bot-top)/H*2)
    th=max(th1,th2)
    return dict(F=F,T=T,th=th,fov=2*np.degrees(np.arctan(th)),f=f,r=r,u=u,ac=(a.max()+a.min())/2,bc=(b.max()+b.min())/2,wide=th1>=th2,top=top,x0=x0,x1=x1)
def proj(s,X):
    a,b,z=tang(X,s['F'],s['f'],s['r'],s['u'])
    th=s['th']
    px=(a-s['ac'])/(th*A)/2*W + (s['x0']+s['x1'])/2
    # align top
    bmax=None
    py=(s['bc']-b)/th/2*H
    return px,py
def metrics(s):
    px,py=proj(s,ALLP); off=s['top']-py.min()
    fr=np.stack([Q[:,0]+0.5*L*np.cos(Q[:,2]),np.full(len(Q),BT),Q[:,1]-0.5*L*np.sin(Q[:,2])],-1)
    bk=np.stack([Q[:,0]-0.5*L*np.cos(Q[:,2]),np.full(len(Q),BT),Q[:,1]+0.5*L*np.sin(Q[:,2])],-1)
    ax,ay=proj(s,fr); bx,by=proj(s,bk); ln=np.hypot(ax-bx,ay-by); ls=np.sort(ln)
    return dict(fov=round(s['fov'],1),ybot=round(py.max()+off),p50=round(ls[372]),p90=round(ls[670]),mx=round(ls[-1]),mn=round(ls[0]),wide=s['wide'])
