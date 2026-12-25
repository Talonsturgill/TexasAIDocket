#!/bin/bash
# re-render and re-run the art gates on the working deck
cd /home/user/TexasAIDocket; D=out/2026-12-22; T=$D/tmp
E=.claude/skills/carousel-engine
python3 $E/render.py --slides-dir $D/slides --out-dir $D/render > $T/g_render.log 2>&1; echo render=$? $(grep -c OK $T/g_render.log)
python3 $E/qa.py --render-dir $D/render > $T/g_qa.log 2>&1; echo qa=$? $(grep -i -m1 verdict $T/g_qa.log | cut -c1-120)
python3 scripts/carousel/critic_brief.py --run-dir $D > /dev/null 2>&1; echo cb=$?
python3 scripts/carousel/copy_sync_check.py --date 2026-12-22 > $T/g_sync.log 2>&1; echo sync=$?
python3 scripts/carousel/value_register.py --render-dir $D/render --date 2026-12-22 > $T/g_vr.log 2>&1; echo vr=$? $(tail -1 $T/g_vr.log | cut -c1-160)
python3 scripts/carousel/distinct_check.py --render-dir $D/render > $T/g_dc.log 2>&1; echo distinct=$? $(tail -1 $T/g_dc.log | cut -c1-160)
python3 scripts/carousel/bespoke_check.py --slides-dir $D/slides > $T/g_bc.log 2>&1; echo bespoke=$?
python3 scripts/carousel/print_ban.py --date 2026-12-22 > $T/g_pb.log 2>&1; echo print_ban=$?
python3 scripts/carousel/layout_check.py --date 2026-12-22 > $T/g_lc.log 2>&1; echo layout=$?
python3 scripts/carousel/plan_render_check.py --date 2026-12-22 > $T/g_pr.log 2>&1; echo plan_render=$?
python3 scripts/carousel/aggregate_check.py --date 2026-12-22 > $T/g_ag.log 2>&1; echo aggregates=$?
python3 scripts/carousel/coherence_check.py --date 2026-12-22 > $T/g_co.log 2>&1; echo coherence=$?
python3 scripts/carousel/absence_check.py --date 2026-12-22 > $T/g_ab.log 2>&1; echo absence=$?
sha256sum $D/render/slide-0[19].png
