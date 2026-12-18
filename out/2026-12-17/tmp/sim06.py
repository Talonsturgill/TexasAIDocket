import numpy as np, math, sys
MM=1e-3; W=215.9*MM; D=279.4*MM; TOP=44*MM; P=12*MM; X0=-W/2+18*MM
def run(G,E,lm,rm,tm,roll=0.0):
  g=math.radians(G); e=math.radians(E)
  d=np.array([-math.sin(g)*math.cos(e), math.sin(e), math.cos(g)*math.cos(e)])
  f=-d; up=np.array([0,1,0.]); r=np.cross(f,up); r/=np.linalg.norm(r); u=np.cross(r,f)
  c,s=math.cos(math.radians(roll)),math.sin(math.radians(roll)); r,u=c*r+s*u,-s*r+c*u
  V=lambda x,z: np.array([np.dot([x,0,z],r), np.dot([x,0,z],u)])
  C=[V(-W/2,-D/2),V(W/2,-D/2),V(W/2,D/2),V(-W/2,D/2)]
  zl=lambda i:-D/2+TOP+i*P
  st=[V(X0,zl(0)),V(X0,zl(17))]
  left=min(p[0] for p in st)-lm*MM; right=max(C[1][0],C[2][0])+rm*MM
  if rm<-100: right=V(W/2,zl(1))[0]+8*MM
  h=(right-left)*1.25; top=min(C[0][1],C[1][1])-tm*MM
  if tm<-100: top=max(st[0][1], V(W/2,zl(0))[1])+30*MM
  bot=top-h
  xs=np.linspace(left,right,216); ys=np.linspace(bot,top,270); X,Y=np.meshgrid(xs,ys)
  inside=np.ones_like(X,bool)
  for i in range(4):
    a=C[i]; b=C[(i+1)%4]; cr=(b[0]-a[0])*(Y-a[1])-(b[1]-a[1])*(X-a[0]); inside&=(cr<=0) if True else 0
  cov=inside.mean(); cov=max(cov,1-cov) if cov<0.01 else cov
  px=lambda p:(round((p[0]-left)/(right-left)*1080),round((top-p[1])/h*1350))
  print(G,E,'roll',roll,'cov %.2f'%cov,'pxmm %.2f'%(1080/((right-left)/MM)),'row0',px(st[0]),px(V(W/2,zl(0))),'row17',px(st[1]),'avrideEnd',px(V(X0+179*MM,zl(2))),'BR',px(C[2]),'BL',px(C[3]))
for args in [(-7,66,9,7,2),(9,60,9,11,3),(-25,50,9,-999,-999),(-20,55,9,-999,-999),(20,55,9,-999,-999),(25,50,9,-999,-999)]:
  run(*args)
print('---')
def run2(G,E,lm,vy,rmode=None):
  g=math.radians(G); e=math.radians(E)
  d=np.array([-math.sin(g)*math.cos(e), math.sin(e), math.cos(g)*math.cos(e)])
  f=-d; up=np.array([0,1,0.]); r=np.cross(f,up); r/=np.linalg.norm(r); u=np.cross(r,f)
  V=lambda x,z: np.array([np.dot([x,0,z],r), np.dot([x,0,z],u)])
  C=[V(-W/2,-D/2),V(W/2,-D/2),V(W/2,D/2),V(-W/2,D/2)]
  zl=lambda i:-D/2+TOP+i*P
  st=[V(X0,zl(0)),V(X0,zl(17))]
  left=min(p[0] for p in st)-lm*MM
  right=V(W/2,zl(1))[0]+10*MM if rmode is None else V(X0+rmode*MM, zl(2))[0]
  h=(right-left)*1.25; top=st[1][1]+vy/1350*h; bot=top-h
  xs=np.linspace(left,right,216); ys=np.linspace(bot,top,270); X,Y=np.meshgrid(xs,ys)
  inside=np.ones_like(X,bool)
  for i in range(4):
    a=C[i]; b=C[(i+1)%4]; cr=(b[0]-a[0])*(Y-a[1])-(b[1]-a[1])*(X-a[0]); inside&=(cr<=0)
  px=lambda p:(round((p[0]-left)/(right-left)*1080),round((top-p[1])/h*1350))
  print(G,E,lm,vy,'cov %.2f'%inside.mean(),'pxmm %.2f'%(1080/((right-left)/MM)),'row0',px(st[0]),'r0R',px(V(W/2,zl(0))),'row17',px(st[1]),'avEnd',px(V(X0+179*MM,zl(2))),'TL',px(C[0]),'TR',px(C[1]),'BR',px(C[2]),'BL',px(C[3]), 'aurEnd',px(V(X0+47*MM,zl(3))))
for a in [(18,58,9,1130),(16,60,9,1120),(20,56,12,1110),(14,62,9,1130)]: run2(*a)
print('===')
for a in [(-14,60,9,1150),(-18,58,9,1150),(-12,62,9,1170),(-16,56,9,1160)]: run2(*a)
print('###')
def run3(G,E,lm,ay,rm):
  g=math.radians(G); e=math.radians(E)
  d=np.array([-math.sin(g)*math.cos(e), math.sin(e), math.cos(g)*math.cos(e)])
  f=-d; up=np.array([0,1,0.]); r=np.cross(f,up); r/=np.linalg.norm(r); u=np.cross(r,f)
  V=lambda x,z: np.array([np.dot([x,0,z],r), np.dot([x,0,z],u)])
  C=[V(-W/2,-D/2),V(W/2,-D/2),V(W/2,D/2),V(-W/2,D/2)]
  zl=lambda i:-D/2+TOP+i*P
  st=[V(X0,zl(0)),V(X0,zl(17))]
  left=min(p[0] for p in st)-lm*MM
  right=V(W/2,zl(1))[0]+rm*MM
  h=(right-left)*1.25; av=V(X0+179*MM,zl(2)); top=av[1]+ay/1350*h; bot=top-h
  xs=np.linspace(left,right,216); ys=np.linspace(bot,top,270); X,Y=np.meshgrid(xs,ys)
  inside=np.ones_like(X,bool)
  for i in range(4):
    a=C[i]; b=C[(i+1)%4]; cr=(b[0]-a[0])*(Y-a[1])-(b[1]-a[1])*(X-a[0]); inside&=(cr<=0)
  px=lambda p:(round((p[0]-left)/(right-left)*1080),round((top-p[1])/h*1350))
  print(G,E,lm,ay,rm,'cov %.2f'%inside.mean(),'pxmm %.2f'%(1080/((right-left)/MM)),'row0',px(st[0]),'r0R',px(V(W/2,zl(0))),'r1R',px(V(W/2,zl(1))),'row17',px(st[1]),'avEnd',px(av),'TL',px(C[0]),'TR',px(C[1]),'BR',px(C[2]),'BL',px(C[3]),'aurEnd',px(V(X0+47*MM,zl(3))),'gatEnd',px(V(X0+33*MM,zl(5))))
for a in [(12,62,9,190,12),(10,62,9,190,12),(12,58,9,200,10),(8,64,9,190,10)]: run3(*a)
print('@@@')
for a in [(12,56,9,240,10),(12,54,9,240,10),(14,54,9,250,10)]: run3(*a)
