exec(open('/home/user/TexasAIDocket/out/2026-12-31/work/tmp06/cam.py').read())
from PIL import Image, ImageDraw
def preview(name,yaw,H_,Dh,tz,tx=0.0,bot=1290,top=170):
    y=np.radians(yaw); F=np.array([Dh*np.sin(y),H_,Dh*np.cos(y)])
    s=solve(F,np.array([tx,0,tz]),bot=bot,top=top); m=metrics(s)
    px,py=proj(s,ALLP); off=top-py.min()
    im=Image.new('RGB',(W,H),(40,86,200)); g=ImageDraw.Draw(im)
    B=np.stack([P[:,0],np.full(len(P),BT),P[:,1]],-1); bx,by=proj(s,B); g.polygon(list(zip(bx,by+off)),fill=(243,181,96))
    # toys: draw top faces sorted far to near
    t0=C1; tx_,ty_=proj(s,t0.reshape(-1,3)); tx_=tx_.reshape(-1,4); ty_=(ty_+off).reshape(-1,4)
    b0x,b0y=proj(s,C0.reshape(-1,3)); b0x=b0x.reshape(-1,4); b0y=(b0y+off).reshape(-1,4)
    order=np.argsort(ty_.mean(1))
    for i in order:
        g.polygon(list(zip(b0x[i],b0y[i])),fill=(120,120,140))
        g.polygon(list(zip(tx_[i],ty_[i])),fill=(240,236,228),outline=(30,60,180))
    im.resize((432,540),Image.LANCZOS).save(name); print(name,m)
    return s
if __name__=='__main__':
    import sys
    a=[float(v) for v in sys.argv[2:]]
    preview(sys.argv[1],*a)
