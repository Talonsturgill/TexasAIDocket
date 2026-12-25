import sys, json
sys.path.insert(0,'scripts/carousel')
import layout_check as L
from PIL import Image
img=Image.open('out/2026-12-22/work/render-07/slide-07.png').convert('RGB').resize((1080,1350), Image.BOX)
rect=json.loads(sys.argv[1])
qa=json.load(open('out/2026-12-22/work/render-07/render_report.json'))
print(L.detail_fraction(img, rect, []), L.DETAIL_STD, L.CELL, L.DETAIL_SCALE)
