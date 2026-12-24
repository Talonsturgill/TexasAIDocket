import sys
sys.path.insert(0, 'scripts/carousel')
import numpy as np
from PIL import Image
import layout_check as L
img = Image.open(sys.argv[1]).convert('RGB')
a = np.asarray(img).astype(float)
d = L.lab_distance(L.lab(a), L.lab(np.array(L.hex_rgb('#E0956A'), float)))
for t in (12, 20, 30):
    print('full-res share within', t, round(float((d <= t).mean()), 5))
m = d < 30
print('mean rgb of near-gold', a[m].mean(0).round(1), 'median', np.median(a[m], 0))
