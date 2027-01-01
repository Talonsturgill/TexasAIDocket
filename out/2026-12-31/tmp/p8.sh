cd /home/user/TexasAIDocket
touch out/2026-12-31/tmp/HOLD
until grep -q PROBESDONE out/2026-12-31/tmp/probes31.log; do touch out/2026-12-31/tmp/HOLD; sleep 1; done
touch out/2026-12-31/tmp/HOLD
python3 out/2026-12-31/tmp/acting_probe.py 5.6 8 out/2026-12-31/reel/rigs/slide-08.html
rm -f out/2026-12-31/tmp/HOLD; echo P8DONE
