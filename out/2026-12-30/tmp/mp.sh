cd /home/user/TexasAIDocket; R=runs/carousel/2026-12-30; D=out/2026-12-30/reel
for n in $@; do echo "== $n $(date +%T)"; timeout 2400 python3 scripts/carousel/motion_plates.py --out-dir $D/plates --strict $R/slides/slide-0$n.html 2>&1 | tail -6; echo "rc $n ${PIPESTATUS[0]}"; done; echo ALLDONE
