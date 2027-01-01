import sys, numpy as np
from PIL import Image
def lab(a):
    a=a/255.0; a=np.where(a>0.04045,((a+0.055)/1.055)**2.4,a/12.92)
    M=np.array([[0.4124,0.3576,0.1805],[0.2126,0.7152,0.0722],[0.0193,0.1192,0.9505]]); xyz=a@M.T/np.array([0.95047,1,1.08883])
    f=np.where(xyz>0.008856,np.cbrt(xyz),7.787*xyz+16/116)
    return np.stack([116*f[...,1]-16,500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2])],-1)
im=np.asarray(Image.open(sys.argv[1]).convert('RGB').resize((216,270),Image.LANCZOS)).astype(float)
L=lab(im); t=lab(np.array([[255,90,31]],float))[0]; d=np.linalg.norm(L-t,axis=-1)
print('share<12', (d<12).mean(), 'share<25', (d<25).mean(), 'min', d.min())
ys,xs=np.where(d<25); print('where<25 x',xs.min() if len(xs) else None, xs.max() if len(xs) else None,'y',ys.min() if len(ys) else None, ys.max() if len(ys) else None)
