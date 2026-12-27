import math, numpy as np
PAY=[15000000,25000000,15000000,15450000,15913500,16390905,16882632,17389111,17910784,18448108,19001551,19571598,20158746,20763508,21386413,22028006,22688846,23369511,24070597,24792714,25536496,26302591,27091669,27904419,28741551,29603798]
K=0.44; S=1.25; Wd=0.5; N=26; L=S*(N-1)
a=math.radians(40); u=np.array([math.cos(a),0,-math.sin(a)])
th=math.radians(65); va=a+th; v=np.array([math.cos(va),0,-math.sin(va)])
C=np.array([0,0,-48.0]); D=140; hc=15.2
cam=C-D*v+np.array([0,hc,0])
W,H=1080,1350
def proj(p,f,yaw,pitch):
  fwd=np.array([math.cos(va+yaw)*math.cos(pitch),-math.sin(pitch),-math.sin(va+yaw)*math.cos(pitch)])
  r=np.cross(fwd,[0,1,0]); r/=np.linalg.norm(r); up=np.cross(r,fwd)
  d=p-cam; z=d@fwd; return (W/2+f*(d@r)/z, H/2-f*(d@up)/z, z)
pos=[C+u*(k*S-L/2) for k in range(N)]
# fit f and yaw so pile 0 left edge ~ 110 and pile 25 right edge ~ 1000; pitch so horizon at 520
for it in range(30):
  pass
best=None
for f in np.arange(3500,6500,10):
  pitch=math.atan((H/2-505)/f)
  for yaw in np.arange(-0.03,0.03,0.0005):
    x0=proj(pos[0]-0.35*np.cross(v,[0,1,0])*0,f,yaw,pitch)[0]
    x1=proj(pos[-1],f,yaw,pitch)[0]
    e=(x0-120)**2+(x1-990)**2
    if best is None or e<best[0]: best=(e,f,yaw,pitch)
e,f,yaw,pitch=best
print('cam',cam.round(3),'f',f,'vfov',round(2*math.degrees(math.atan(H/2/f)),3),'yaw',yaw,'pitch',round(math.degrees(pitch),3))
fwd=np.array([math.cos(va+yaw)*math.cos(pitch),-math.sin(pitch),-math.sin(va+yaw)*math.cos(pitch)])
print('look',(cam+140*fwd).round(3))
for k in [0,1,2,5,10,15,20,24,25]:
  h=K*PAY[k]/1e6; b=proj(pos[k],f,yaw,pitch); t=proj(pos[k]+[0,h,0],f,yaw,pitch)
  print(k,'x',round(b[0]),'base',round(b[1]),'top',round(t[1]),'hpx',round(b[1]-t[1]),'z',round(b[2],1),'w px',round(Wd*1.3*f/b[2],1),'step',round(S*0.906*f/b[2],1))
shore=proj(np.array([0,0,0.0]),f,yaw,pitch); print('shore y',round(shore[1]))
