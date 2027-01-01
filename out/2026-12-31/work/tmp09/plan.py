import math,sys
import numpy as np
W,H=1080,1350; FOV=40; EYE=float(__import__("os").environ.get("EYE","0.6")); PITCH=float(sys.argv[1]) if len(sys.argv)>1 else 4.0
def ss(a,b,x):
    t=min(1,max(0,(x-a)/(b-a))); return t*t*(3-2*t)
def hAt(x,z):
    d=-z
    return 3.4*ss(25,85,d)-1.2*ss(95,150,d)+ss(200,320,d)*(3+2*math.sin(x*0.011+1.3))
p=math.radians(PITCH); t=math.tan(math.radians(FOV/2)); asp=W/H
def proj(x,y,z):
    yy=y-EYE; zz=-z
    # rotate by pitch: camera looks up by p
    yc=yy*math.cos(p)-zz*math.sin(p); zc=yy*math.sin(p)+zz*math.cos(p)
    return (0.5+x/zc/(2*t*asp))*W, (0.5-yc/zc/(2*t))*H
F=[(-2.8,-9),(-1.0,-40),(6,-52),(-14,-92)]
if len(sys.argv)>2: F=eval(sys.argv[2])
def bez(s):
    u=1-s; return [u**3*F[0][i]+3*u*u*s*F[1][i]+3*u*s*s*F[2][i]+s**3*F[3][i] for i in (0,1)]
pts=[bez(i/4000) for i in range(4001)]
arc=[0]
for i in range(1,len(pts)): arc.append(arc[-1]+math.dist(pts[i],pts[i-1]))
T=arc[-1]; print('arc',round(T,1),'spacing',round(T/30,2))
posts=[]
j=0
for k in range(31):
    s=T*k/30
    while arc[j]<s: j+=1
    posts.append(pts[j])
prev=None; bad=0
for k,(x,z) in enumerate(posts):
    y=hAt(x,z); f=proj(x,y,z); tp=proj(x,y+1.35,z)
    wpx=0.19*(f[1]-tp[1])/1.35
    gap=abs(f[0]-prev) if prev is not None else 99
    flag='' if gap>=1.8*wpx else ' OVERLAP'
    if flag: bad+=1
    print(k+1,round(x,1),round(z,1),'foot',[round(v) for v in f],'top',round(tp[1]),'h',round(f[1]-tp[1]),'gap',round(gap,1),'need',round(1.8*wpx,1),flag)
    prev=f[0]
print('bad',bad)
print('horizon far 400m', [round(v) for v in proj(0,hAt(0,-400),-400)], 'crest80',[round(v) for v in proj(0,hAt(0,-80),-80)])
MB=(0.75,-3.2); top=1.49
print('mb foot',[round(v) for v in proj(MB[0],0,MB[1])],'top',[round(v) for v in proj(MB[0],top,MB[1])])
# door: mailbox yaw -0.6, mouth at local z=+0.29
import math as m
yaw=-0.6; mx,mz=MB[0]+m.sin(yaw)*0.29*-1*-1, MB[1]+m.cos(yaw)*0.29
print('door bottom', [round(v) for v in proj(mx,0.875,mz)], 'box bottom', [round(v) for v in proj(mx,1.185,mz)], 'box top',[round(v) for v in proj(MB[0],1.52,MB[1])])
