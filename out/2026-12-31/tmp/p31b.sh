cd /home/user/TexasAIDocket
until grep -q ALLDONE out/2026-12-30/reel/mp3.log; do sleep 5; done
S=runs/carousel/2026-12-31/slides; G=out/2026-12-31/reel/rigs; T=out/2026-12-31/tmp
while [ -e $T/HOLD ]; do sleep 5; done
[ -f out/2026-12-31/reel/plates/slide-09-plate.png ] || python3 scripts/carousel/reel_plates.py --slides-dir $S --out-dir out/2026-12-31/reel/plates > out/2026-12-31/reel/rp.log 2>&1
python3 $T/acting_probe.py 7.5 6 $G/slide-05.html > $T/rig5.log 2>&1
for n in 01 02 03 04 05 06 07 08 09; do
 while [ -e $T/HOLD ]; do sleep 5; done
 s=$(python3 -c "import json;h=json.load(open('$T/holds31.json'));print(round(h[int('$n')-1]+0.45,1))" 2>/dev/null || echo 9.5)
 d=$S; [ -f $G/slide-$n.html ] && d=$G
 echo "== $n $s $(date +%T)"
 python3 scripts/carousel/motion_plates.py --out-dir out/2026-12-31/reel/plates --strict --seconds $s $d/slide-$n.html
 echo "rc $n $? $(date +%T)"
done
echo ALLDONE
