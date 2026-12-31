cd /home/user/TexasAIDocket; R=out/2026-12-30
timeout 110 python3 .claude/skills/carousel-engine/render.py --slides-dir $R/slides --out-dir $R/render --only 1 2>&1 | grep -E "OK|FAIL|rror" | cut -c1-400
python3 -c "
from PIL import Image
a=Image.open('$R/render/slide-01.png').convert('RGB')
c=Image.new('RGB',(1840,800));c.paste(a.resize((640,800)),(0,0));c.paste(a.crop((1000,1900,2160,2700)),(660,0));c.save('$R/tmp/peek.png')"
