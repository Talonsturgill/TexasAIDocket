import sys; sys.path.insert(0,'scripts/carousel')
from PIL import Image
import numpy as np, layout_check as L
im=Image.open(sys.argv[1]).convert('RGB').resize((1080,1350),Image.LANCZOS)
r=[60,300,960,530]; g=L.ground_colour(im,r)
x,y,w,h=r; s=min(54/w,68/h); tw,th=int(round(w*s)),int(round(h*s))
sm=np.asarray(im.crop((x,y,x+w,y+h)).resize((tw,th),Image.BOX)).astype(float)
d=L.lab_distance(L.lab(sm),L.lab(np.array(g,float)))
for row in d[::2]: print(''.join('#' if v>12 else ('+' if v>8 else '.') for v in row))
print(L.lab(np.array([g],float)), L.lab(sm[2:3,2:3]))
