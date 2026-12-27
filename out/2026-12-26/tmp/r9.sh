D=out/2026-12-26; timeout 115 python3 .claude/skills/carousel-engine/render.py --slides-dir $D/slides --out-dir $D/render --only ${1:-9} 2>&1 | grep -v "^ *$" | tail -12 | cut -c1-600
python3 -c "
from PIL import Image
n='${1:-9}'.zfill(2);im=Image.open('$D/render/slide-'+n+'.png').convert('RGB');im.resize((820,1025)).save('$D/tmp/k9.jpg')"
