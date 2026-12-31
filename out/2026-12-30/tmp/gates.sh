D=2026-12-30; R=out/$D; L=$R/tmp/g; mkdir -p $L; C=scripts/carousel; E=.claude/skills/carousel-engine
run(){ n=$1; shift; timeout 110 "$@" > $L/$n.log 2>&1; c=$?; [ $c = 0 ] && echo "ok   $n" || { echo "FAIL $n $c"; tail -6 $L/$n.log | cut -c1-420; }; }
run qa python3 $E/qa.py --render-dir $R/render &
run chassis python3 $C/deck_chassis.py --slides-dir $R/slides &
run layout python3 $C/layout_check.py --date $D --require &
run bespoke python3 $C/bespoke_check.py --slides-dir $R/slides &
run value python3 $C/value_register.py --render-dir $R/render --date $D &
wait
run distinct python3 $C/distinct_check.py --render-dir $R/render &
run print python3 $C/print_ban.py --assets --date $D &
run depth python3 $C/depth_floor.py --date $D --slides-dir $R/slides &
run figb python3 $C/figure_bearing.py --date $D --out-root out &
run copysync python3 $C/copy_sync_check.py --date $D &
wait
for g in plan_render_check absence_check craft_floor coherence_check texan_check noun_trace aggregate_check claims_check dossier_check; do run $g python3 $C/$g.py --date $D & done; wait
