import sys
from PIL import Image
o=Image.new('RGB',(2160,900))
for i,n in enumerate(sys.argv[1:]): o.paste(Image.open(f'out/2026-12-28/work/render-0{n}/slide-0{n}.png').convert('RGB').resize((720,900)),(i*720,0))
o.save('out/2026-12-28/tmp/t.jpg',quality=90)
