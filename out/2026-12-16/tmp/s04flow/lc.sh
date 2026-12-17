set -e
cd /home/user/TexasAIDocket
D=out/2026-12-16/tmp/s04flow/lcrun; rm -rf $D; mkdir -p $D/render
cp out/2026-12-16/storyboard.md $D/
cp out/2026-12-16/render/slide-*.png $D/render/ 2>/dev/null || true
cp out/2026-12-16/work/flow-04/slide-04.png $D/render/slide-04.png
python3 - <<'PY'
import json
a=json.load(open('out/2026-12-16/render/render_report.json')); b=json.load(open('out/2026-12-16/work/flow-04/render_report.json'))
new=[x for x in b['slides'] if '04' in str(x.get('file') or x.get('slide') or x.get('name'))]
assert new, b['slides'][0].keys()
a['slides']=[new[0] if '04' in str(x.get('file') or x.get('slide') or x.get('name')) else x for x in a['slides']]
json.dump(a,open('out/2026-12-16/tmp/s04flow/lcrun/render/render_report.json','w'))
PY
python3 scripts/carousel/layout_check.py --run-dir $D --require; echo EXIT $?
