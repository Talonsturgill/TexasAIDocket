import sys
from PIL import Image
import numpy as np
def lab(a):
    a=a/255.0
    a=np.where(a>0.04045,((a+0.055)/1.055)**2.4,a/12.92)
    M=np.array([[0.4124,0.3576,0.1805],[0.2126,0.7152,0.0722],[0.0193,0.1192,0.9505]])
    xyz=a@M.T/np.array([0.95047,1.0,1.08883])
    f=np.where(xyz>0.008856,np.cbrt(xyz),7.787*xyz+16/116)
    return np.stack([116*f[...,1]-16,500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2])],-1)
im=np.asarray(Image.open(sys.argv[1]).convert('RGB').resize((1080,1350)),dtype=float)
L=lab(im); t=lab(np.array([[[0x4F,0xC7,0x9A]]],dtype=float))[0,0]
d=np.sqrt(((L-t)**2).sum(-1))
print('share<=12', (d<=12).mean(), 'count', int((d<=12).sum()), 'min', d.min())
m=(L[...,1]< -25)
if m.any(): print('green px', int(m.sum()),'mean rgb', im[m].mean(0).round(), 'mean lab', L[m].mean(0).round(1), 'target', t.round(1))
