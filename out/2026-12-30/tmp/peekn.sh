cd /home/user/TexasAIDocket; R=out/2026-12-30; n=$1
timeout 110 python3 .claude/skills/carousel-engine/render.py --slides-dir $R/slides --out-dir $R/render --only $n 2>&1 | grep -E "OK|FAIL|rror" | cut -c1-400
python3 -c "
from PIL import Image
a=Image.open('$R/render/slide-0$n.png').convert('RGB');b=Image.open('runs/carousel/2026-12-30/round1/slide-0$n.png').convert('RGB')
c=Image.new('RGB',(1620,1000));c.paste(a.resize((800,1000)),(0,0));c.paste(b.resize((800,1000)),(810,0));c.save('$R/tmp/peek$n.png')"
