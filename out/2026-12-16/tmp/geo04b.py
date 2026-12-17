import math
def run(h,cu,fov,y0):
    f=675/math.tan(math.radians(fov/2)); b0=math.atan(h/(0.6-cu)); a=b0-math.atan((y0-675)/f)
    hy=675-f*math.tan(a)
    Y=lambda d,z=0:675+f*math.tan(math.atan((h-z)/d)-a)
    bars=[(k,round(Y(0.6+1.2*k-cu)),round(Y(0.6+1.2*k-cu)-Y(1.2+1.2*k-cu))) for k in range(11)]
    falcon=round(Y(14.3-cu,4.35)); car=round(Y(10.3-cu,1.44))
    print(h,cu,fov,'horizon',round(hy),'falconTop',falcon,'carTop',car,bars)
for p in [(1.5,-3,54,840),(1.3,-2.6,56,850),(1.7,-3.4,52,830),(1.2,-2.2,60,860)]: run(*p)
print('---')
for p in [(1.5,-2.4,54,1230),(1.3,-2.2,58,1240),(1.8,-2.8,50,1230),(1.1,-1.8,60,1250)]: run(*p)
print('===')
for p in [(1.8,-4.5,50,1140),(2.0,-4.0,46,1150),(1.6,-4.0,48,1150)]: run(*p)
