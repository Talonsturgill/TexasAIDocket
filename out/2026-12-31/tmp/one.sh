cd /home/user/TexasAIDocket; n=$1; T=out/2026-12-31/tmp
s=$(python3 -c "import json;h=json.load(open('$T/holds31.json'));print(round(h[int('$n')-1]+0.45,1))")
echo "start $n $s $(date +%T)" >> $T/par.log
python3 scripts/carousel/motion_plates.py --out-dir out/2026-12-31/reel/plates --strict --timeout-ms 400000 --seconds $s out/2026-12-31/reel/rigs/slide-$n.html > $T/plate-$n.log 2>&1
echo "rc $n $? $(date +%T)" >> $T/par.log
