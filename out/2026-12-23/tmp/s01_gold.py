import sys
sys.path.insert(0, 'scripts/carousel')
from PIL import Image
import layout_check as L
img = Image.open(sys.argv[1]).convert('RGB')
print('coverage', round(L.accent_coverage(img, '#E0956A'), 5), 'need', L.ACCENT_PRESENT)
print('nearest', L.accent_nearest(img, '#E0956A'))
