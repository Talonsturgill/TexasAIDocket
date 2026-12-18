import numpy as np, sys, json
MM=1e-3; SW=215.9*MM; SD=279.4*MM; TOP=44*MM; P=11.5*MM; U=0.52*MM
X0=-SW/2+18*MM
N=[2295,1535,344,91,85,64,47,38,36,32,31,22,13,13,12,12,7,1]
z=lambda i:-SD/2+TOP+i*P
def cam(psi,el,dist,tgt,fov):
    psi,el=np.radians(psi),np.radians(el)
    f=np.array([np.cos(psi)*np.cos(el),-np.sin(el),-np.sin(psi)*np.cos(el)])
    pos=np.array(tgt)-f*dist
    r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f)
    t=np.tan(np.radians(fov)/2)
    def pr(p):
        d=np.array(p)-pos; zc=d@f
        if zc<=0: return None
        x=(d@r)/zc/t*1350/2+540; y=1350/2-(d@u)/zc/t*1350/2
        return (round(x),round(y))
    return pr,pos
if __name__=="__main__":
  args=json.loads(sys.argv[1])
  pr,pos=cam(**args)
  print('cam pos mm',np.round(pos/MM))
  for nm,p in [('sheet TL',(-SW/2,0,-SD/2)),('TR',(SW/2,0,-SD/2)),('BL',(-SW/2,0,SD/2)),('BR',(SW/2,0,SD/2))]: print(nm,pr(p))
  for i,n in enumerate(N):
      print(i,n,'start',pr((X0,1.5*MM,z(i))),'end',pr((X0+n*U,1.5*MM,z(i))))
  print('empty metal centre',pr((X0+120*MM,0,z(12))))
