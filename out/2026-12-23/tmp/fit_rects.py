import sys, json
sys.path.insert(0,'scripts/carousel')
import layout_check as L
from PIL import Image
rep=json.load(open('out/2026-12-23/render/render_report.json'))
B=L.text_boxes(rep)
out={}
step=54
for n in range(1,10):
    img=Image.open(f'out/2026-12-23/render/slide-{n:02d}.png').convert('RGB').resize((1080,1350))
    full=L.detail_fraction(img,(0,0,1080,1350),B.get(n,[]))[0]
    best=None
    if full>=0.28: best=(1080*1350,[0,0,1080,1350],full)
    else:
      for x in range(0,540,step):
        for y in range(0,675,step):
          for w in range(1080-x,300,-step):
            for h in range(1350-y,400,-step):
              a=w*h
              if best and a<=best[0]: break
              f=L.detail_fraction(img,(x,y,w,h),B.get(n,[]))[0]
              if f>=0.28: best=(a,[x,y,w,h],f); break
    out[n]=best[1]; print(n,round(full,2),best[1],round(best[2],2),round(best[0]/(1080*1350),2))
json.dump(out,open('out/2026-12-23/tmp/rects.json','w'))
