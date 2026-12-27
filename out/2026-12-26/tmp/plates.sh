cd /home/user/TexasAIDocket; D=out/2026-12-26; R=runs/carousel/2026-12-26
for n in 01 02 03 04 05 06 07 08 09; do echo "== $n $(date +%T)"; python3 scripts/carousel/motion_plates.py --out-dir $D/reel/plates --strict $R/slides/slide-$n.html; echo "rc $n $?"; done; echo PLATES DONE
