import sys
from PIL import Image
import numpy as np
im=np.asarray(Image.open(sys.argv[1]).convert('RGB').resize((1080,1350),Image.LANCZOS)).astype(float)/255
def lab(c):
    c=np.where(c>0.04045,((c+0.055)/1.055)**2.4,c/12.92)
    M=np.array([[0.4124,0.3576,0.1805],[0.2126,0.7152,0.0722],[0.0193,0.1192,0.9505]])
    xyz=c@M.T/np.array([0.95047,1,1.08883])
    f=np.where(xyz>0.008856,np.cbrt(xyz),7.787*xyz+16/116)
    return np.stack([116*f[...,1]-16,500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2])],-1)
L=lab(im); t=lab(np.array([[0x4f,0xc7,0x9a]])/255.)[0]
d=np.linalg.norm(L-t,axis=-1)
print('share<12', (d<12).mean()*100, '%  count', int((d<12).sum()), ' min', d.min())
i=np.unravel_index(d.argmin(),d.shape); print('nearest at',i, (im[i]*255).astype(int))
