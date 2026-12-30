cd /home/user/TexasAIDocket; D=2026-12-29; T=out/$D/tmp; O=out/$D; S=scripts/carousel
rm -f $T/g_*.log
r(){ n=$1; shift; timeout 200 python3 "$@" > $T/g_$n.log 2>&1 </dev/null; echo "$n $?" >> $T/g_rc.log; }
python3 $O/plan.py >/dev/null && python3 $O/briefs.py >/dev/null && python3 $O/agg.py > /dev/null
r qa .claude/skills/carousel-engine/qa.py --render-dir $O/render
r vr $S/value_register.py --render-dir $O/render --date $D & r pb $S/print_ban.py --assets --date $D & r lay $S/layout_check.py --date $D --require & wait
r ch $S/deck_chassis.py --slides-dir $O/slides & r bes $S/bespoke_check.py --slides-dir $O/slides & r cs $S/copy_sync_check.py --date $D & r dis $S/distinct_check.py --render-dir $O/render & wait
r acc $S/accent_spine.py --render-dir $O/render --date $D & r agg $S/aggregate_check.py --date $D & r num $S/numeral_trace.py $O & r prc $S/plan_render_check.py --date $D & wait
r abs $S/absence_check.py --date $D & r coh $S/coherence_check.py --date $D & r qua $S/quantifier_check.py $O & r cra $S/craft_floor.py --date $D & wait
r tex $S/texan_check.py --date $D & r nou $S/noun_trace.py --date $D & r dos $S/dossier_check.py --date $D & wait
cat $T/g_rc.log | tr '\n' ';'; echo
for f in $(awk '$2!=0{print $1}' $T/g_rc.log) qa; do echo "== $f"; tail -14 $T/g_$f.log | cut -c1-330; done
