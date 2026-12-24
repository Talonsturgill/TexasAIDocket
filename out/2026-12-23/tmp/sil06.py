import sys, json
sys.path.insert(0, 'scripts/carousel')
import layout_check as L
from pathlib import Path
d = Path('out/2026-12-23/work/render-06')
img = L.load_frame(d / 'slide-06.png')
rep = json.loads((d / 'render_report.json').read_text())
tb = list(L.text_boxes(rep).values())[0]
rect = (0, 54, 1080, 1242)
c, one, p = L.silhouette(img, rect, tb)
det = L.detail_fraction(img, rect, tb)
print('cover %.3f one %.2f pieces %d detail %.2f' % (c, one, p, det[0]))
