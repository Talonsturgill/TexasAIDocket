import sys, json
sys.path.insert(0,'scripts/carousel')
import layout_check as L
import numpy as np
from PIL import Image
rd='out/2026-12-22/work/render-05'
img=L.load_frame(__import__('pathlib').Path(rd+'/slide-05.png'))
rep=json.load(open(rd+'/render_report.json'))
tb=L.text_boxes(rep).get(5,[])
rect=tuple(json.loads(sys.argv[1]))
print('tb',tb, img.size)
print(L.silhouette(img,rect,tb), 'ground', L.ground_colour(img,rect))
x,y,w,h=rect
s=min(L.SIL_FIT[0]/w,L.SIL_FIT[1]/h); tw,th=max(1,int(round(w*s))),max(1,int(round(h*s)))
small=np.asarray(img.crop((x,y,x+w,y+h)).resize((tw,th),Image.BOX)).astype(float)
sub=L.lab_distance(L.lab(small),L.lab(L.ground_colour(img,rect)))>L.LAB_NEAR
for bx,by,bw,bh in tb:
    X0,Y0=max(0,int((bx-x)*s)),max(0,int((by-y)*s)); X1,Y1=min(tw,int(np.ceil((bx+bw-x)*s))),min(th,int(np.ceil((by+bh-y)*s)))
    if X1>X0 and Y1>Y0: sub[Y0:Y1,X0:X1]=False
for r in sub: print(''.join('#' if v else '.' for v in r))
