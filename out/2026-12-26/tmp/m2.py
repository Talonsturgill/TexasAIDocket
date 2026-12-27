import sys;sys.path.insert(0,'/home/user/TexasAIDocket/scripts/carousel')
import layout_check as L
from PIL import Image
im=Image.open('/home/user/TexasAIDocket/out/2026-12-26/work/try/slide-02.png').convert('RGB'); im.resize((720,900)).save('/home/user/TexasAIDocket/out/2026-12-26/tmp/v2c.png')
i=im.resize((1080,1350)); print(L.silhouette(i,(60,300,960,530),[]),L.accent_coverage(im,'#FFCC00'))
