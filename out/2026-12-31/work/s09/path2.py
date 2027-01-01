import math,sys
f=675/math.tan(math.radians(20)); EYE=0.85; pitch=math.radians(0.0)
def ss(a,b,x):
    t=min(1,max(0,(x-a)/(b-a))); return t*t*(3-2*t)
def h(x,z): return 7.0*ss(45,125,-z)
def proj(x,y,z):
    dy=y-EYE; dz=-z; c,s=math.cos(pitch),math.sin(pitch)
    yc=dy*c - dz*s; zc=dy*s+dz*c
    return 540+f*x/zc, 675-f*yc/zc
def bez(t,P):
    a,b,c,d=P; u=1-t
    return tuple(u**3*a[i]+3*u*u*t*b[i]+3*u*t*t*c[i]+t**3*d[i] for i in range(2))
P=eval(sys.argv[1])
pts=[bez(i/4000,P) for i in range(4001)]
L=[0]
for i in range(1,len(pts)): L.append(L[-1]+math.dist(pts[i],pts[i-1]))
tot=L[-1]; n=31; posts=[]; j=0
for k in range(n):
    s=tot*k/(n-1)
    while L[j]<s and j<len(L)-1: j+=1
    posts.append(pts[j])
print('len',round(tot),'spacing',round(tot/30,2))
prev=None; mn=1e9
for k,(x,z) in enumerate(posts):
    g=h(x,z); fx,fy=proj(x,g,z); tx,ty=proj(x,g+1.25,z)
    w=0.16*f/(-z)
    sep=abs(fx-prev[0]) if prev else 0
    if prev: mn=min(mn,sep/max(w,1))
    print(k+1,round(x,1),round(z,1),'foot',round(fx),round(fy),'top',round(ty),'w',round(w,1),'dx',round(sep))
    prev=(fx,fy)
print('min dx/width',round(mn,2))
