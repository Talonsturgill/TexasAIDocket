#!/bin/bash
# every measuring gate at once, each to its own log, exit codes printed
D=out/2026-12-27; G=scripts/carousel; L=$D/work/gl; mkdir -p $L
run(){ local n=$1; shift; "$@" >$L/$n.log 2>&1; echo "$n exit $?"; }
run qa python3 .claude/skills/carousel-engine/qa.py --render-dir $D/render &
run value python3 $G/value_register.py --render-dir $D/render --date 2026-12-27 &
run distinct python3 $G/distinct_check.py --render-dir $D/render &
run copysync python3 $G/copy_sync_check.py --date 2026-12-27 &
wait
run depth python3 $G/depth_floor.py --slides-dir $D/slides &
run printban python3 $G/print_ban.py --assets --date 2026-12-27 &
run layout python3 $G/layout_check.py --date 2026-12-27 --require &
run figure python3 $G/figure_bearing.py --date 2026-12-27 &
wait
run chassis python3 $G/deck_chassis.py --slides-dir $D/slides &
run plan python3 $G/plan_render_check.py --date 2026-12-27 &
run absence python3 $G/absence_check.py --date 2026-12-27 &
run craft python3 $G/craft_floor.py --date 2026-12-27 &
wait
run coherence python3 $G/coherence_check.py --date 2026-12-27 &
run noun python3 $G/noun_trace.py --date 2026-12-27 &
run texan python3 $G/texan_check.py --date 2026-12-27 &
run aggregate python3 $G/aggregate_check.py --date 2026-12-27 &
wait
