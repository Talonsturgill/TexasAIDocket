import sys,numpy as np
exec(open('lib3.py').read())
P=2.4;cam=eval(sys.argv[1]);fov=float(sys.argv[2]);s=eval(sys.argv[3]);side=int(sys.argv[4])
look=aim(cam,(8*P,0,0),s[0],s[1],fov)
for i in range(17):print(2010+i,[round(v) for v in proj(cam,look,fov,(i*P,0.08,0))])
PK=side*(3.6+0.76+1.1)
print('pole',[round(v) for v in proj(cam,look,fov,(12*P,0,PK))],[round(v) for v in proj(cam,look,fov,(12*P,4.35,PK))])
for z in (-3.6,3.6,-5,5):print('edge',z,[round(v) for v in proj(cam,look,fov,(-300,0,z))],[round(v) for v in proj(cam,look,fov,(cam[0]-12,0,z))])
print('look',look)
