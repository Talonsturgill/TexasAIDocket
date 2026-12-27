cd /home/user/TexasAIDocket; D=2026-12-26; T=out/$D/tmp/g; mkdir -p $T; rm -f $T/*; S=scripts/carousel
r(){ n=$1; shift; ( timeout 280 "$@" > $T/$n.log 2>&1; echo $? > $T/$n.rc ) & }
r qa python3 .claude/skills/carousel-engine/qa.py --render-dir out/$D/render
r chassis python3 $S/deck_chassis.py --slides-dir out/$D/slides
r coherence python3 $S/deck_coherence.py --render-dir out/$D/render --storyboard out/$D/storyboard.md
r layout python3 $S/layout_check.py --date $D --require
r bespoke python3 $S/bespoke_check.py --slides-dir out/$D/slides
r value python3 $S/value_register.py --render-dir out/$D/render --date $D
wait
r distinct python3 $S/distinct_check.py --render-dir out/$D/render
r print python3 $S/print_ban.py --date $D
r sync python3 $S/copy_sync_check.py --date $D
r craft python3 $S/craft_floor.py --date $D
r dossier python3 $S/dossier_check.py --date $D
r absence python3 $S/absence_check.py --date $D
wait
for f in $T/*.rc; do echo "$(basename $f .rc) $(cat $f)"; done
