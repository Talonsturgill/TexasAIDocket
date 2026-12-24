import sys; sys.path.insert(0,'scripts/carousel'); import layout_check as L
from PIL import Image
d=sys.argv[1] if len(sys.argv)>1 else 'out/2026-12-23/render'
for n in range(1,10):
    im=Image.open(f'{d}/slide-{n:02d}.png').convert('RGB')
    print(n, round(L.accent_coverage(im,'#E0956A'),5), L.accent_nearest(im,'#E0956A'))
