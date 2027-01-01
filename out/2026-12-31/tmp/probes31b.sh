cd /home/user/TexasAIDocket; G=out/2026-12-31/reel/rigs; T=out/2026-12-31/tmp
until grep -q "rc 05" out/2026-12-30/reel/mp3.log; do sleep 3; done
set -- 01 5.8 03 5.3 08 5.6 09 6 04 10.9 07 11 02 7.5 05 9.3 06 9.4
while [ $# -gt 0 ]; do python3 $T/acting_probe.py $2 8 $G/slide-$1.html; shift 2; done
rm -f $T/HOLD; echo PROBESDONE
