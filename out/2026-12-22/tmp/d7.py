import sys
sys.path.insert(0,'/home/user/TexasAIDocket/scripts/carousel')
import layout_check as L
from PIL import Image
img=Image.open('/home/user/TexasAIDocket/out/2026-12-22/work/render-07/slide-07.png').convert('RGB').resize((1080,1350), Image.BOX)
boxes=[[80,84,150,28],[884,84,116,28],[80,128,920,112],[82,254,916,96],[449,400,260,46],[724,414,274,46]]
print(L.detail_fraction(img,[0,0,1080,1242],boxes))
