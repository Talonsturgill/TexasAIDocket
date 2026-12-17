import sys; sys.argv=['x']
exec(open('geo.py').read().split("# u,y,v")[0])
from PIL import ImageDraw
def run2(name,cam,tgt,vfov,car_u,car_dir):
    P=look(cam,tgt,vfov); im=Image.new('RGB',(1080,1350),(150,110,190)); g=ImageDraw.Draw(im)
    # ground big quad
    hz=P((cam[0]+1e4*(tgt[0]-cam[0]),0,cam[2]+1e4*(tgt[2]-cam[2])))
    g.rectangle([0,hz[1],1080,1350],fill=(110,80,130))
    def poly(c,col):
        pts=[P(p) for p in c]; g.polygon(pts,fill=col)
    for i in range(12):
        u=0.9+i*1.2; poly([(u-.3,0,-1.5),(u+.3,0,-1.5),(u+.3,0,1.5),(u-.3,0,1.5)],(245,240,235) if i<7 else (70,50,90))
    s=car_dir # stop bar side
    poly([(0,0,s*2.7),(7.2,0,s*2.7),(7.2,0,s*3.15),(0,0,s*3.15)],(230,230,230))
    # car footprint 1.85 x 4.7, front at s*3.0 going away
    v0=s*3.0; v1=s*(3.0+4.7)
    poly([(car_u-.92,0,v0),(car_u+.92,0,v0),(car_u+.92,0,v1),(car_u-.92,0,v1)],(120,140,200))
    # tyre centre
    tc=P((car_u+.8,0.33,s*3.9)); g.ellipse([tc[0]-20,tc[1]-20,tc[0]+20,tc[1]+20],fill=(0,0,0))
    # falcon at far side beyond ghosts
    a=P((0.9+12*1.2+1.0,0,-s*2.4)); b=P((0.9+12*1.2+1.0,4.6,-s*2.4)); g.line([a,b],fill=(0,0,0),width=4)
    im.resize((432,540)).save(name+'-s.png')
for k,v in {
 'h':((-1.4,0.8,4.2),(5.0,0,-0.2),64,4.4,1),
 'i':((-1.4,0.8,-4.2),(5.0,0,0.2),64,4.4,-1),
 'j':((-0.8,0.7,4.6),(4.5,0,-0.6),70,3.6,1),
 'k':((-0.8,0.7,-4.6),(4.5,0,0.6),70,3.6,-1),
}.items(): run2(k,*v)
W=Image.new('RGB',(442*4,540),'gray')
for i,k in enumerate('hijk'): W.paste(Image.open(k+'-s.png'),(i*442,0))
W.save('sheet3.png')
