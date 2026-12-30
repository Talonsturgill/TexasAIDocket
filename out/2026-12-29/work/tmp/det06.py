import sys, json
from pathlib import Path
sys.path.insert(0, 'scripts/carousel')
import layout_check as L
run = Path('out/2026-12-29')
board = None
import inspect
src = inspect.getsource(L.frame_detail_problems)
# reuse internals
rep = json.loads(Path('out/2026-12-29/work/render-06/render_report.json').read_text())
boxes = L.text_boxes(rep)
print('boxes keys', list(boxes.keys()))
ds = L._dossier_module().parse_dossiers((run/'storyboard.md').read_text())
p, _ = L.plan_of(6, ds[6]); print(p['rect'], p['layout'])
img = L.load_frame(Path(sys.argv[1]))
print(L.detail_fraction(img, p['rect'], boxes.get(6, []), count_text=p['layout']=='DOCUMENT'))
