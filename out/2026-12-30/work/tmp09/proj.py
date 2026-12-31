import numpy as np, sys
def cam(FROM,LOOK,fov,W=1080,H=1350):
    f=np.array(FROM,float); l=np.array(LOOK,float)
    z=f-l; z/=np.linalg.norm(z); x=np.cross([0,1,0],z); x/=np.linalg.norm(x); y=np.cross(z,x)
    t=np.tan(np.radians(fov)/2); a=W/H
    def p(P):
        d=np.array(P,float)-f; cx,cy,cz=d@x,d@y,d@z
        if cz>=0: return None
        nx=cx/(-cz)/(t*a); ny=cy/(-cz)/t
        return ((nx+1)/2*W,(1-ny)/2*H)
    return p
def run(FROM,LOOK,fov,WR,WC,NB,ROWS,BC,DPH,PH0,Y0,Y1,tilt=0.05):
    p=cam(FROM,LOOK,fov); rad=np.pi/180
    BR=WR-0.1; rowStep=(Y1-Y0)/(ROWS-1); YM=(Y0+Y1)/2
    BW=2*BR*np.sin(DPH*rad/2)*0.88; BH=(Y1-Y0)+rowStep+0.08
    colStep=(BW-0.1)/BC; winW=colStep*.88; winH=rowStep*.88
    xs=[];ys=[]
    for b in range(NB):
        ph=PH0-NB*DPH/2+DPH*(b+.5)
        c=np.array([BR*np.sin(ph*rad),YM,WC-BR*np.cos(ph*rad)])
        ry=-ph*rad
        # rotation YXZ: y then x
        cy_,sy_=np.cos(ry),np.sin(ry); cx_,sx_=np.cos(tilt),np.sin(tilt)
        Ry=np.array([[cy_,0,sy_],[0,1,0],[-sy_,0,cy_]]); Rx=np.array([[1,0,0],[0,cx_,-sx_],[0,sx_,cx_]])
        M=Ry@Rx
        bx=[];by=[]
        for i in range(ROWS):
            for j in range(BC):
                x=-BW/2+.05+colStep*(j+.5); y=-BH/2+.04+rowStep*(.5+i)
                for dx in(-winW/2,winW/2):
                    for dy in(-winH/2,winH/2):
                        q=p(c+M@np.array([x+dx,y+dy,.08]))
                        bx.append(q[0]);by.append(q[1])
        print('bank',b,'ph %.1f'%ph,'x %.0f..%.0f y %.0f..%.0f'%(min(bx),max(bx),min(by),max(by)),'winpx~%.0f'%((max(bx)-min(bx))/BC))
    print('BW %.2f BH %.2f winW %.3f winH %.3f'%(BW,BH,winW,winH))
    return p
if __name__=='__main__':
    exec(sys.argv[1])
