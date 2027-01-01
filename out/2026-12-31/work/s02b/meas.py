import sys; sys.path.insert(0,'scripts/carousel')
import layout_check as lc
from PIL import Image
img=Image.open(sys.argv[1]).convert('RGB')
print('accent cov',round(lc.accent_coverage(img,'#FF5A1F'),4),'nearest',lc.accent_nearest(img,'#FF5A1F'))
W,H=img.size
print('detail', lc.detail_fraction(img,(0,0,W,H),[]))
