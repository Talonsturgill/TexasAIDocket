import sys, json
from pathlib import Path
sys.path.insert(0, 'scripts/carousel')
import layout_check as L
rd = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('out/2026-12-16/work/render-02')
img = L.load_frame(rd / 'slide-02.png')
boxes = L.text_boxes(json.loads((rd / 'render_report.json').read_text())).get(2, [])
d, kept, drop = L.detail_fraction(img, [0, 0, 1080, 1350], boxes)
print('detail', round(d, 4), 'kept', kept, 'dropped', drop)
print('accent', round(L.accent_coverage(img, '#E0956A'), 5), 'nearest', L.accent_nearest(img, '#E0956A'))
# detail map per row band
import numpy as np
from PIL import Image
small = np.asarray(img.resize(L.DETAIL_SCALE, Image.BOX)).astype(float); lu = L._luma(small)
r, c = lu.shape[0]//8, lu.shape[1]//8
s = lu[:r*8, :c*8].reshape(r, 8, c, 8).std(axis=(1, 3))
for i in range(0, r, 6): print(i*16*2, ''.join('#' if v > 6 else ('+' if v > 3 else '.') for v in s[i]))
