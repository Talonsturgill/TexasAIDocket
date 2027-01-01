import math
f=675/math.tan(math.radians(20)); pitch=math.radians(-1.0)
def ss(a,b,x):
    t=min(1,max(0,(x-a)/(b-a))); return t*t*(3-2*t)
def h(x,z): return 8.0*ss(35,120,-z)
def proj(x,y,z):
    # camera at (0,1,0) looking -z pitched
    dy=y-1; dz=-z
    c,s=math.cos(pitch),math.sin(pitch)
    yc=dy*c - dz*s; zc=dy*s+dz*c
    return 540+f*x/zc, 675-f*yc/zc
def bez(t,P):
    a,b,c,d=P; u=1-t
    return tuple(u**3*a[i]+3*u*u*t*b[i]+3*u*t*t*c[i]+t**3*d[i] for i in range(2))
P=[(0.55,-7.5),(1.6,-40),(2,-85),(-34,-118)]
pts=[bez(i/2000,P) for i in range(2001)]
L=[0]
for i in range(1,len(pts)): L.append(L[-1]+math.dist(pts[i],pts[i-1]))
tot=L[-1]; n=31; posts=[]
j=0
for k in range(n):
    s=tot*k/(n-1)
    while L[j]<s and j<len(L)-1: j+=1
    posts.append(pts[j])
print('len',tot,'spacing',tot/30)
prev=None
for k,(x,z) in enumerate(posts):
    g=h(x,z); fx,fy=proj(x,g,z); tx,ty=proj(x,g+1.3,z)
    sep=math.hypot(fx-prev[0],fy-prev[1]) if prev else 0
    print(k+1,round(x,1),round(z,1),'foot',round(fx),round(fy),'top',round(ty),'hpx',round(fy-ty),'sep',round(sep))
    prev=(fx,fy)
print('horizon', proj(0,1,-1e6))
