exec(open('geo3.py').read().split("C=" + "{")[0])
def run4(name,cam,tgt,vfov,car_u,fal,s=1):
    P=look(cam,tgt,vfov); im=Image.new('RGB',(1080,1350),(150,110,190)); g=ImageDraw.Draw(im)
    hz=P((cam[0]+1e4*(tgt[0]-cam[0]),0,cam[2]+1e4*(tgt[2]-cam[2])))
    g.rectangle([0,hz[1],1080,1350],fill=(110,80,130))
    def poly(c,col): g.polygon([P(p) for p in c],fill=col)
    ys=[]
    for i in range(12):
        u=0.9+i*1.2; poly([(u-.3,0,-1.5),(u+.3,0,-1.5),(u+.3,0,1.5),(u-.3,0,1.5)],(245,240,235) if i<7 else (70,50,90)); ys.append(round(P((u-.3,0,0))[1]-P((u+.3,0,0))[1],1))
    poly([(car_u-1.8,0,s*2.7),(car_u+1.8,0,s*2.7),(car_u+1.8,0,s*3.15),(car_u-1.8,0,s*3.15)],(230,230,230))
    v0=s*2.9; v1=s*(2.9+4.7)
    for y in (0,1.0,1.45):
        poly([(car_u-.92,y,v0),(car_u+.92,y,v0),(car_u+.92,y,v1),(car_u-.92,y,v1)],(120,140,200))
    tc=P((car_u-.8,0.33,s*3.8)); g.ellipse([tc[0]-12,tc[1]-12,tc[0]+12,tc[1]+12],fill=(0,0,0))
    a=P((fal[0],0,fal[1])); b=P((fal[0],4.6,fal[1])); g.line([a,b],fill=(0,0,0),width=4)
    im.resize((432,540)).save(name+'-s.png'); print(name,'hz',round(hz[1]),'tyre',[round(x) for x in tc],'fal',[round(x) for x in a+b],'barpx',ys[:8])
C={
 'p':((-0.6,0.9,-0.4),(6,0,0.5),58,9.1,(16.8,2.2)),
 'q':((-0.6,0.7,-0.6),(6,0,0.6),58,9.1,(16.8,2.2)),
 'r':((-0.5,0.8,-1.0),(6,0,0.9),60,5.5,(16.8,2.4)),
 's':((-0.5,0.8,-0.9),(6,0,0.9),62,9.1,(12.5,3.2)),
}
for k,v in C.items(): run4(k,*v)
W=Image.new('RGB',(442*4,540),'gray')
for i,k in enumerate(C): W.paste(Image.open(k+'-s.png'),(i*442,0))
W.save('sheet5.png')
