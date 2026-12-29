n=$1; python3 .claude/skills/carousel-engine/render.py --slides-dir out/2026-12-28/slides --out-dir out/2026-12-28/work/render-0$n --only $n 2>&1 | grep -v Warn | tail -4
