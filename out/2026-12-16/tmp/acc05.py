import sys; sys.path.insert(0,'/home/user/TexasAIDocket/scripts/carousel')
from PIL import Image
import layout_check as L
im=Image.open(sys.argv[1]).convert('RGB')
print('accent', round(L.accent_coverage(im,'#E0956A'),5))
