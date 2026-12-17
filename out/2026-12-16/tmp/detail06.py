import json, sys
sys.path.insert(0, 'scripts/carousel')
import layout_check as L
rd = 'out/2026-12-16/work/render-06'
rep = json.load(open(rd + '/render_report.json'))
boxes = L.text_boxes(rep).get(6, [])
img = L.load_frame(rd + '/slide-06.png')
print('detail', L.detail_fraction(img, [0, 0, 1080, 1350], boxes))
