set -e
cd /home/user/TexasAIDocket; D=2026-12-29; O=out/$D; R=runs/carousel/$D
mkdir -p $R/slides $R/thumbs $R/critiques
for f in accent.json aggregate_report.json aggregates.json art_plan.json caption.txt claims.json compute.py copy.json figures.json first_comment.txt quantifier_report.json storyboard.md studio_clock.json; do [ -f $O/$f ] && cp $O/$f $R/; done
python3 - <<'P'
import json
c=json.load(open('out/2026-12-29/copy.json'))
open('runs/carousel/2026-12-29/first_comment.txt','w').write(c['first_comment'].strip()+'\n')
open('runs/carousel/2026-12-29/document_title.txt','w').write(c['document_title'].strip()+'\n')
open('runs/carousel/2026-12-29/social_feedback.json','w').write('[]\n')
P
cp $O/slides/*.html $R/slides/; cp $O/critiques/*.json $R/critiques/
cp $O/render/render_report.json $O/render/machine_qa.json $R/; cp $O/render/slide-0*.png $R/
cp $O/score*.json $R/ 2>/dev/null || true
ls $O/final; cp $O/final/contact_sheet.png $R/; cp $O/final/*.pdf $R/carousel.pdf; cp $O/final/assemble_report.json $R/ 2>/dev/null || true; cp -r $O/final/thumbs/. $R/thumbs/ 2>/dev/null || true
