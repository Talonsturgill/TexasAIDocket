D=2026-12-28; O=out/$D
r(){ n=$1; shift; "$@" > $O/tmp/g_$n.log 2>&1; c=$?; echo "$n rc $c"; [ $c -ne 0 ] && tail -${T:-8} $O/tmp/g_$n.log | cut -c1-300; }
r qa python3 .claude/skills/carousel-engine/qa.py --render-dir $O/render
r chassis python3 scripts/carousel/deck_chassis.py --slides-dir $O/slides
r coherence python3 scripts/carousel/deck_coherence.py --date $D
r layout python3 scripts/carousel/layout_check.py --date $D --require
r bespoke python3 scripts/carousel/bespoke_check.py --slides-dir $O/slides
r value python3 scripts/carousel/value_register.py --render-dir $O/render --date $D
r copysync python3 scripts/carousel/copy_sync_check.py --date $D
r distinct python3 scripts/carousel/distinct_check.py --render-dir $O/render
r plan python3 scripts/carousel/plan_render_check.py --date $D
r absence python3 scripts/carousel/absence_check.py --date $D
r craftfloor python3 scripts/carousel/craft_floor.py --date $D
r cohere python3 scripts/carousel/coherence_check.py --date $D
r texan python3 scripts/carousel/texan_check.py --date $D
r noun python3 scripts/carousel/noun_trace.py --date $D
r printban python3 scripts/carousel/print_ban.py --assets
r printban2 python3 scripts/carousel/print_ban.py --date $D
r aggregate python3 scripts/carousel/aggregate_check.py --date $D
r depth python3 scripts/carousel/depth_floor.py --slides-dir $O/slides
r figure python3 scripts/carousel/figure_bearing.py --date $D
r figinject python3 scripts/carousel/fig_inject.py --run $O --check
r locator python3 scripts/carousel/locator_trace.py --date $D
r sources python3 scripts/carousel/sources_block.py --date $D --check
r quant python3 scripts/carousel/quantifier_check.py $O
