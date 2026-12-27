import sys;sys.path.insert(0,'scripts/carousel')
import layout_check as L
from PIL import Image
for n in sys.argv[2:]:
  im=Image.open(f'{sys.argv[1]}/slide-0{n}.png').convert('RGB'); print(n,L.accent_coverage(im,'#FFCC00'),L.accent_nearest(im,'#FFCC00'))
