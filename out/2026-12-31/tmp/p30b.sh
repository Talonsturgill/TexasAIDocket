cd /home/user/TexasAIDocket
while pgrep -f acting_probe.py >/dev/null; do sleep 3; done
S=runs/carousel/2026-12-30/slides; G=out/2026-12-30/reel/rigs
for q in 03:7.2:$G 09:8.8:$G 05:10.4:$G 06:8.5:$S 07:7.6:$S 08:7.9:$S; do IFS=: read n s d <<<"$q"
 echo "== $n $(date +%T)"
 while [ -e out/2026-12-31/tmp/HOLD ]; do sleep 5; done
 python3 scripts/carousel/motion_plates.py --out-dir out/2026-12-30/reel/plates --strict --seconds $s $d/slide-$n.html
 echo "rc $n $? $(date +%T)"
done
echo ALLDONE
