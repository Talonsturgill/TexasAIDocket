import json, sys
sys.path.insert(0, 'scripts/carousel')
import layout_check as lc
from pathlib import Path
rd = Path('out/2026-12-16/work/render-03')
img = lc.load_frame(rd / 'slide-03.png')
tb = lc.text_boxes(json.loads((rd / 'render_report.json').read_text()))[3]
print('silhouette cover, one, pieces:', lc.silhouette(img, (0, 0, 1080, 1350), tb))
print('detail:', lc.detail_fraction(img, (0, 0, 1080, 1350), tb)[0])
