D=out/2026-12-27/reel; R=runs/carousel/2026-12-27
python3 scripts/carousel/reel_plates.py --slides-dir $R/slides --out-dir $D/plates > $D/reel_plates.log 2>&1; echo "stills $? $(date +%T)"
for i in 1 2 3 4 5 6 7 8 9; do python3 scripts/carousel/motion_plates.py --out-dir $D/plates --strict $R/slides/slide-0$i.html > $D/mp-0$i.log 2>&1; echo "slide $i exit $? $(date +%T)"; done
