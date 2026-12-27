import sys; sys.path.insert(0,'scripts/carousel')
from PIL import Image
import layout_check as L
img=Image.open(sys.argv[1]).convert('RGB').resize((1080,1350))
boxes=[tuple(map(int,b.split(','))) for b in sys.argv[2:]]
print(L.detail_fraction(img,(0,0,1080,1350),boxes))
# per band
import numpy as np
for y in range(0,1350,270):
    print(y, round(L.detail_fraction(img,(0,y,1080,270),boxes)[0],2))
