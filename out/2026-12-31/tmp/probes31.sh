cd /home/user/TexasAIDocket; G=out/2026-12-31/reel/rigs; T=out/2026-12-31/tmp
until grep -q "rc 05" out/2026-12-30/reel/mp3.log; do sleep 3; done
python3 $T/acting_probe.py 7 6 $G/slide-08.html $G/slide-03.html $G/slide-05.html $G/slide-09.html $G/slide-06.html $G/slide-07.html
rm -f $T/HOLD; echo PROBESDONE
