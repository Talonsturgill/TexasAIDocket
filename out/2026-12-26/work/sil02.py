import sys; sys.path.insert(0,'scripts/carousel')
from PIL import Image
import layout_check as L
im=Image.open(sys.argv[1]).convert('RGB')
if im.size[0]!=1080: im=im.resize((1080,1350),Image.LANCZOS)
r=[60,300,960,530]
print('ground',L.ground_colour(im,r))
print(L.silhouette(im,r,[]))
