cd /home/user/TexasAIDocket/out/2026-12-28/work/kit
render(){ for n in "$@"; do timeout 200 python3 /home/user/TexasAIDocket/scripts/carousel/render_one.py --slides-dir slides --out-dir r --only 0$n > l$n.txt 2>&1; echo $n rc=$?; done; }
A=($@); i=0; for w in 0 1 2; do L=(); for((j=w;j<${#A[@]};j+=3)); do L+=(${A[j]}); done; [ ${#L[@]} -gt 0 ] && render ${L[@]} & done; wait
python3 - <<'P'
from PIL import Image;import glob
fs=sorted(glob.glob('r/slide-0?.png'));W=540;H=675
im=Image.new('RGB',(W*3,H*((len(fs)+2)//3)))
for i,f in enumerate(fs): im.paste(Image.open(f).convert('RGB').resize((W,H)),(i%3*W,i//3*H))
im.save('sheet.jpg',quality=88)
P
