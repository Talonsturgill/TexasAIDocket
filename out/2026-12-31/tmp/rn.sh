cd /home/user/TexasAIDocket; L=out/2026-12-31/tmp/$1.log; shift
python3 .claude/skills/carousel-engine/render.py --slides-dir out/2026-12-31/slides --out-dir out/2026-12-31/render "$@" > $L 2>&1; echo "RENDER DONE $?" >> $L
