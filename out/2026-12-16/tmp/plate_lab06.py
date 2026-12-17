import sys
from PIL import Image
import numpy as np
im=Image.open(sys.argv[1]).convert('RGB'); s=im.width/1080
a=np.asarray(im).astype(float)/255
def lab(rgb):
    c=np.where(rgb>0.04045,((rgb+0.055)/1.055)**2.4,rgb/12.92)
    M=np.array([[0.4124,0.3576,0.1805],[0.2126,0.7152,0.0722],[0.0193,0.1192,0.9505]])
    xyz=c@M.T/np.array([0.95047,1,1.08883])
    f=np.where(xyz>0.008856,np.cbrt(xyz),7.787*xyz+16/116)
    return np.stack([116*f[...,1]-16,500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2])],-1)
acc=lab(np.array([0xE0,0x95,0x6A])/255)
# strips of each plate outside the pill (1080 coords): x0,x1,y0,y1
for box in [(520,900,201,206),(520,860,304,309),(520,780,403,408),(424,430,215,250),(425,431,320,350)]:
    x0,x1,y0,y1=[int(v*s) for v in box]
    L=lab(a[y0:y1,x0:x1]).reshape(-1,3); m=L.mean(0); d=np.sqrt(((L-acc)**2).sum(1))
    print(box,'mean Lab',m.round(1),'dE76 mean',d.mean().round(1),'min',d.min().round(1))
