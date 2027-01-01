cd /home/user/TexasAIDocket
until grep -q "rc 09" out/2026-12-30/reel/mp3.log; do sleep 3; done
python3 scripts/carousel/reel_plates.py --slides-dir runs/carousel/2026-12-31/slides --out-dir out/2026-12-31/reel/plates > out/2026-12-31/reel/rp.log 2>&1; echo "rp $?"
rm -f out/2026-12-31/tmp/HOLD
D=out/2026-12-31/reel; R=runs/carousel/2026-12-31; mkdir -p $D/build1 $D/room
python3 scripts/deck_reel.py --out $D/build1/deck_reel.mp4 --pinterest-out $D/build1/deck_reel_pinterest.mp4 --copy $R/copy.json --plates-dir $D/plates --date 2026-12-31 $(ls $R/slide-0[1-9].* | sort) > $D/build1/reel.json 2> $D/build1/err.log
echo "build1 $? $(date +%T)"
