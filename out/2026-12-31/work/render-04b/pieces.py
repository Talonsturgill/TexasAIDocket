import sys, json; sys.path.insert(0,'scripts/carousel')
import layout_check as L, numpy as np
from PIL import Image
from pathlib import Path
img=L.load_frame(Path(sys.argv[1]))
rep=json.load(open(sys.argv[2]))
tb=L.text_boxes(rep).get(4,[])
print('boxes',tb)
print('sil',L.silhouette(img,(0,0,1080,1350),tb))
g=L.ground_colour(img,(0,0,1080,1350)); print('ground',g)
small=np.asarray(img.resize((54,68),Image.BOX)).astype(float)
d=L.lab_distance(L.lab(small),L.lab(g))
for row in d[::2]: print(''.join('#' if v>12 else ('+' if v>6 else '.') for v in row))
