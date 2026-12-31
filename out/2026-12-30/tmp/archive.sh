# archive the finished deck beside its round1 backup
cd /home/user/TexasAIDocket; R=out/2026-12-30; A=runs/carousel/2026-12-30
mkdir -p $A/slides $A/critiques $A/briefs $A/thumbs
cp $R/render/slide-0?.png $A/; cp $R/slides/slide-*.html $A/slides/; cp $R/critiques/*.json $A/critiques/; cp $R/final/thumbs/* $A/thumbs/
for f in accent.json aggregates.json aggregate_report.json art_plan.json caption.txt claims.json compute.py copy.json figures.json slide_critics.json storyboard.md score.json score-craft.json score-integrity.json score-reader.json score-r1.json; do [ -f $R/$f ] && cp $R/$f $A/ || echo "missing $f"; done
cp $R/render/render_report.json $R/render/machine_qa.json $A/; cp $R/final/{assemble_report.json,carousel.pdf,contact_sheet.png} $A/
for f in label_report verbatim_report quantifier_report; do find $R -name "$f.json" -not -path "*/tmp/*" | head -1 | xargs -r -I{} cp {} $A/; done
ls $A
python3 - <<'P'
import json
d=json.load(open('out/2026-12-30/copy.json'));A='runs/carousel/2026-12-30/'
open(A+'first_comment.txt','w').write(d['first_comment'].rstrip()+'\n');open(A+'document_title.txt','w').write(d['document_title']+'\n')
P
