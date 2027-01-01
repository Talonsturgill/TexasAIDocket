cd /home/user/TexasAIDocket
until grep -q ALLDONE out/2026-12-30/reel/mp2.log; do sleep 5; done
python3 scripts/carousel/reel_plates.py --slides-dir runs/carousel/2026-12-31/slides --out-dir out/2026-12-31/reel/plates > out/2026-12-31/reel/rp.log 2>&1; echo "rp $?"
for n in 01 02 03 04 05 06 07 08 09; do
 while [ -e out/2026-12-31/tmp/HOLD ]; do sleep 5; done
 echo "== $n $(date +%T)"
 python3 scripts/carousel/motion_plates.py --out-dir out/2026-12-31/reel/plates --strict runs/carousel/2026-12-31/slides/slide-$n.html
 echo "rc $n $? $(date +%T)"
done
echo ALLDONE
