cd /home/user/TexasAIDocket
for n in 02 03 04 05 06 07 08 09; do
 echo "== $n $(date +%T)"
 while [ -e out/2026-12-31/tmp/HOLD ]; do sleep 5; done
 python3 scripts/carousel/motion_plates.py --out-dir out/2026-12-30/reel/plates --strict runs/carousel/2026-12-30/slides/slide-$n.html
 echo "rc $n $? $(date +%T)"
done
echo ALLDONE
