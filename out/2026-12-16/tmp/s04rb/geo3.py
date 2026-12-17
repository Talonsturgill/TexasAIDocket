exec(open('geo2.py').read().split("for k,v in {")[0])
def run3(name,cam,tgt,vfov,car_u,fal):
    P=look(cam,tgt,vfov); im=Image.new('RGB',(1080,1350),(150,110,190)); g=ImageDraw.Draw(im)
    hz=P((cam[0]+1e4*(tgt[0]-cam[0]),0,cam[2]+1e4*(tgt[2]-cam[2])))
    g.rectangle([0,hz[1],1080,1350],fill=(110,80,130))
    def poly(c,col): g.polygon([P(p) for p in c],fill=col)
    for i in range(12):
        u=0.9+i*1.2; poly([(u-.3,0,-1.5),(u+.3,0,-1.5),(u+.3,0,1.5),(u-.3,0,1.5)],(245,240,235) if i<7 else (70,50,90))
    poly([(0,0,2.7),(7.2,0,2.7),(7.2,0,3.15),(0,0,3.15)],(230,230,230))
    v0=3.0; v1=7.7
    for y in (0,1.0,1.45):
        poly([(car_u-.92,y,v0),(car_u+.92,y,v0),(car_u+.92,y,v1),(car_u-.92,y,v1)],(120,140,200))
    tc=P((car_u-.8,0.33,3.9)); g.ellipse([tc[0]-12,tc[1]-12,tc[0]+12,tc[1]+12],fill=(0,0,0))
    a=P((fal[0],0,fal[1])); b=P((fal[0],4.6,fal[1])); g.line([a,b],fill=(0,0,0),width=4)
    g.line([(0,135),(1080,135)],fill=(255,0,0)); 
    im.resize((432,540)).save(name+'-s.png'); print(name,'hz',hz[1],'tyre',tc,'fal',a,b)
C={
 'l':((-2.5,1.0,-4.5),(4.5,0,0.4),56,1.9,(17.5,-2.6)),
 'm':((-2.0,0.8,-4.0),(4.8,0,0.8),60,1.9,(17.5,0.0)),
 'n':((-3.0,0.9,-5.5),(4.8,0,0.6),52,1.9,(13.0,-2.4)),
 'o':((-1.6,0.7,-4.4),(5.0,0,1.2),62,1.9,(17.5,-2.4)),
}
for k,v in C.items(): run3(k,*v)
W=Image.new('RGB',(442*4,540),'gray')
for i,k in enumerate(C): W.paste(Image.open(k+'-s.png'),(i*442,0))
W.save('sheet4.png')
