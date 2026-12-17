import math,sys
def run(h,cu,fov,hy):
    f=675/math.tan(math.radians(fov/2)); a=math.atan((675-hy)/f)
    out=[]
    for k in range(11):
        n=0.9+1.2*k-0.3-cu; fa=n+0.6
        y=lambda d:675+f*math.tan(math.atan(h/d)-a)
        out.append((k,round(y(n)),round(y(n)-y(fa)),round(f*3/math.hypot(n,h))))
    print(h,cu,fov,hy,out)
for h,cu,fov,hy in [(1.0,-2,60,260),(1.4,-2.5,58,240),(1.6,-3,52,200),(2.0,-3.5,50,180),(1.2,-1.5,64,200)]:
    run(h,cu,fov,hy)
