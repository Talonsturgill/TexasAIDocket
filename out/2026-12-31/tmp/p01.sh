cd /home/user/TexasAIDocket
while ! grep -q ALLDONE out/2026-12-31/tmp/p31b.out; do sleep 5; done
python3 scripts/carousel/motion_plates.py --out-dir out/2026-12-31/reel/plates --strict --timeout-ms 300000 --seconds 6.2 out/2026-12-31/reel/rigs/slide-01.html
echo "P01DONE $?"
