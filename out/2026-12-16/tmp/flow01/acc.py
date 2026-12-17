import sys, numpy as np
sys.path.insert(0,'scripts/carousel')
from PIL import Image
import layout_check as L
img=Image.open(sys.argv[1]).convert('RGB')
th=np.asarray(img.resize(L.THUMB, Image.BOX)).astype(float)
m=L.lab_distance(L.lab(th), L.lab(np.array(L.hex_rgb('#E0956A'),float)))<=L.LAB_NEAR
ys,xs=np.nonzero(m); lens=np.hypot(xs-72,ys-90)<20
print('total',m.mean().round(4),'lens',lens.sum(),'other',(~lens).sum())
import collections; print(collections.Counter(zip(ys[~lens]//10*10,xs[~lens]//10*10)).most_common(10))
