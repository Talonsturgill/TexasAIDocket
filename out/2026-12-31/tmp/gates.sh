D=out/2026-12-31; cd /home/user/TexasAIDocket
run(){ echo "== $*"; python3 "$@" > $D/tmp/g_$$_$RANDOM 2>&1; :; }
g(){ n=$1; shift; python3 "$@" > $D/tmp/g.$n.log 2>&1; echo "$n rc $?"; }
g qa .claude/skills/carousel-engine/qa.py --render-dir $D/render
g chassis scripts/carousel/deck_chassis.py --slides-dir $D/slides &
g bespoke scripts/carousel/bespoke_check.py --slides-dir $D/slides &
g depth scripts/carousel/depth_floor.py --slides-dir $D/slides &
g layout scripts/carousel/layout_check.py --date 2026-12-31 --require &
wait
g value scripts/carousel/value_register.py --render-dir $D/render --date 2026-12-31 &
g distinct scripts/carousel/distinct_check.py --render-dir $D/render &
g copysync scripts/carousel/copy_sync_check.py --date 2026-12-31 &
g print scripts/carousel/print_ban.py --date 2026-12-31 &
wait
g fig scripts/carousel/figure_bearing.py --date 2026-12-31 &
g agg scripts/carousel/aggregate_check.py --date 2026-12-31 &
g abs scripts/carousel/absence_check.py --date 2026-12-31 &
g craft scripts/carousel/craft_floor.py --date 2026-12-31 &
wait
g coh scripts/carousel/coherence_check.py --date 2026-12-31 &
g texan scripts/carousel/texan_check.py --date 2026-12-31 &
g noun scripts/carousel/noun_trace.py --date 2026-12-31 &
g plan scripts/carousel/plan_render_check.py --date 2026-12-31 &
wait
