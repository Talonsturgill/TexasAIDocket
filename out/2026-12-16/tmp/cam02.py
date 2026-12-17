import math, itertools
W,H=2160,2700; asp=W/H
best=[]
for P in [3.8,4.2,4.6]:
 for h in [1.6,2.2,3,4,5]:
  for V in range(16,46,2):
   t=math.tan(math.radians(V/2))
   # horizon at fraction f from top -> pitch angle a: tan(a)= (0.5-f)*2*t
   for f in [0.2,0.24,0.28]:
    a=math.atan((0.5-f)*2*t)
    for D in [2,4,6,8,10,14,18,24]:
     def y(dist,ht=0):
       ang=math.atan2(h-ht,dist)  # below horizon
       rel=ang-a  # below center
       return (0.5+math.tan(rel)/(2*t))*H  # approx (ignores pitch projection exactness)
     # proper projection
     def yp(dist,ht=0):
       dx=dist; dy=ht-h
       cz= dx*math.cos(a) - dy*math.sin(a)*-1  # rotate
       # camera forward f=(cos a, -sin a); up u=(sin a, cos a)
       fwd=dx*math.cos(a)+dy*(-math.sin(a)); up=dx*math.sin(a)+dy*math.cos(a)
       return (0.5-up/fwd/(2*t))*H
     y10=yp(D); y22=yp(D+12*P); top=yp(D+12*P,4.35); y25=yp(D+15*P); y26=yp(D+16*P)
     pf=(y22-top)/H
     if not (0.80*H<y10<0.97*H): continue
     g=y25-y26
     best.append((pf,g,P,h,V,f,D,round(y10),round(y22),round(top),round(y26)))
best=[r for r in best if r[0]>=0.17 and r[4]>=20]; best.sort(key=lambda r:-(r[0]*100+min(r[1],40)/4))
for r in best[:25]: print([round(x,3) if isinstance(x,float) else x for x in r])
