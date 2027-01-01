cd /home/user/TexasAIDocket
python3 scripts/deck_reel.py --out out/2026-12-30/reel/build3/deck_reel.mp4 --pinterest-out out/2026-12-30/reel/build3/deck_reel_pinterest.mp4 --copy runs/carousel/2026-12-30/copy.json --plates-dir out/2026-12-30/reel/plates --date 2026-12-30 --plan out/2026-12-30/reel/room/scene_plan.json runs/carousel/2026-12-30/slide-0?.png > out/2026-12-30/reel/build3/reel.json 2> out/2026-12-30/reel/build3/err.log; echo rc $?
python3 scripts/video_fix.py check out/2026-12-30/reel/build3/deck_reel.mp4 --facts out/2026-12-30/reel/build3/reel.json --out out/2026-12-30/reel/build3/fix.json | tail -3
echo B3DONE
