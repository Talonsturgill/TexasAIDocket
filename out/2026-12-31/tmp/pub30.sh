cd /home/user/TexasAIDocket
while kill -0 11742 2>/dev/null; do sleep 2; done
python3 scripts/deck_publish.py 2026-12-30 --dir out/2026-12-30/reel --reel out/2026-12-30/reel/build2; echo "PUBDONE $?"
