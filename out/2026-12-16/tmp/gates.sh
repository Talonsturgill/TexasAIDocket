cd /home/user/TexasAIDocket
run(){ "$@" > out/2026-12-16/tmp/g.log 2>&1; c=$?; echo "$c $2 $3"; [ $c -ne 0 ] && tail -5 out/2026-12-16/tmp/g.log; }
run python3 scripts/carousel/print_ban.py --date 2026-12-16
run python3 scripts/carousel/value_register.py --render-dir out/2026-12-16/render --look v2 --date 2026-12-16
run python3 scripts/carousel/layout_check.py --date 2026-12-16 --require
run python3 scripts/carousel/distinct_check.py --render-dir out/2026-12-16/render
run python3 scripts/carousel/deck_coherence.py --date 2026-12-16
run python3 scripts/carousel/copy_sync_check.py --date 2026-12-16
run python3 scripts/carousel/plan_render_check.py --date 2026-12-16
run python3 scripts/carousel/craft_floor.py --date 2026-12-16
run python3 scripts/carousel/deck_chassis.py --date 2026-12-16 --slides-dir out/2026-12-16/slides
run python3 scripts/carousel/bespoke_check.py --slides-dir out/2026-12-16/slides
run python3 scripts/carousel/aggregate_check.py --date 2026-12-16
run python3 scripts/carousel/accent_spine.py --run out/2026-12-16
run python3 scripts/carousel/word_ban.py --text out/2026-12-16/copy.json
run python3 scripts/carousel/absence_check.py --date 2026-12-16
run python3 scripts/carousel/coherence_check.py --date 2026-12-16
run python3 scripts/carousel/noun_trace.py --date 2026-12-16
run python3 scripts/carousel/texan_check.py --date 2026-12-16
