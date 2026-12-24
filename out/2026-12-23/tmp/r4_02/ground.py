import sys
from PIL import Image, ImageFilter
import numpy as np
im=Image.open(sys.argv[1]).convert("L")
if len(sys.argv)>2: im=im.resize((1080,1350),Image.LANCZOS)
w,h=im.size
for b in ((0.10,0.22,0.85,0.32),(0.10,0.46,0.85,0.56),(0.10,0.64,0.85,0.74)):
    c=im.crop((int(w*b[0]),int(h*b[1]),int(w*b[2]),int(h*b[3])))
    a=np.asarray(c,dtype=float); l=np.asarray(c.filter(ImageFilter.BoxBlur(16)),dtype=float)
    print(b, round(float((a-l).std()),2))
