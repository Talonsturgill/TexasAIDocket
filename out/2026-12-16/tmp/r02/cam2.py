import numpy as np,sys
exec(open('cam.py').read().split('P=float')[0])
P=float(sys.argv[1]);D=float(sys.argv[2]);az=np.radians(float(sys.argv[3]));el=np.radians(float(sys.argv[4]));fov=float(sys.argv[5]);mx=float(sys.argv[6])
look=(mx*16*P,0,0)
cam=(look[0]-D*np.cos(el)*np.cos(az),D*np.sin(el),D*np.cos(el)*np.sin(az))
print('cam',[round(c,1) for c in cam])
for i in range(0,17,1):
    a=proj(cam,look,fov,(i*P-1.1,0,0));b=proj(cam,look,fov,(i*P+1.1,0,0))
    print(2010+i,[round(v) for v in a],[round(v) for v in b])
PK=3.6+0.76+1.1
print('pole base',[round(v) for v in proj(cam,look,fov,(12*P,0,PK))],'top',[round(v) for v in proj(cam,look,fov,(12*P,4.35,PK))])
for z in(-3.6,3.6):print('edge',z,[round(v) for v in proj(cam,look,fov,(-15,0,z))],[round(v) for v in proj(cam,look,fov,(16*P+15,0,z))])
