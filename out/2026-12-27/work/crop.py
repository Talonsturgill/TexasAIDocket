from PIL import Image
D='out/2026-12-27/work/'
a=Image.open(D+'render-09/slide-09.png').convert('RGB').crop((560,1900,1300,2560)).resize((740,660))
b=Image.open(D+'render-02/slide-02.png').convert('RGB').crop((300,1050,2160,1900)).resize((1116,510))
c=Image.open(D+'render-09/slide-09.png').convert('RGB').resize((528,660))
s=Image.new('RGB',(1280,1170));s.paste(a,(0,0));s.paste(c,(745,0));s.paste(b,(0,660));s.save(D+'c.png')
