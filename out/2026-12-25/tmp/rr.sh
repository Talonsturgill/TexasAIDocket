python3 .claude/skills/carousel-engine/render.py --slides-dir out/2026-12-25/slides --out-dir out/2026-12-25/render > out/2026-12-25/tmp/render.log 2>&1 && python3 .claude/skills/carousel-engine/qa.py --render-dir out/2026-12-25/render > out/2026-12-25/tmp/qa.log 2>&1
grep -E "verdict|fails=[1-9]|contrast" out/2026-12-25/tmp/qa.log
python3 scripts/carousel/value_register.py --render-dir out/2026-12-25/render --date 2026-12-25 2>&1 | tail -12
python3 -c "
from PIL import Image
im=Image.new('RGB',(432*5,540*2),'white')
for i in range(9):
    im.paste(Image.open(f'out/2026-12-25/render/slide-{i+1:02d}.png').convert('RGB').resize((432,540)),((i%5)*432,(i//5)*540))
im.save('out/2026-12-25/tmp/contact.png')
"
