import re,json
sb='out/2026-12-22/storyboard.md'
L=open(sb).read().split('\n')
c=json.load(open('out/2026-12-22/copy.json'));S=c['slides'] if 'slides' in c else c
q=lambda s: json.dumps(s,ensure_ascii=False)
NEW={
1:dict(subject="Through a full height glass wall, the patient in a rust shirt sits alone on the exam table in a sun pool with his back three quarters to the corridor, the doctor's chair empty, while one bluebonnet role model walks out past the right edge",
   craft="| 01 | WIDE, from the corridor through a glass wall | the patient, kit person in a rust shirt seated on the exam table in a sun pool, plum corridor shade on the near side of the glass, contact shadows under him, the table and the empty chair |",
   floor="the patient stands at least 180 px tall at 432px"),
2:dict(subject="Four men of one height seen from behind in a corridor, the patient in rust and three role models in bluebonnet, throwing the same shadow on the plaster four times",
   craft="| 02 | WIDE, parallel camera down a corridor wall | the four men, kit person from behind on terrazzo, one low key throwing four matching cast shadows up the plaster, contact shadows under every shoe |",
   floor="the four men each stand at least 150 px tall at 432px"),
4:dict(layout="OBJECT_AND_CAPTION",subject="A surveyor's tape drawn across a studio floor in five equal bays, one doorway and a brass clamp on the end of the first bay, three bluebonnet role models at the hook end and the patient beyond the blade, cut by the right edge",
   craft="| 04 | WIDE, orthographic over a studio floor | the surveyor's tape, a steel blade drawn from its case across five equal bays with brass marks, a doorway and clamp closing the first bay, an apricot light pool with contact shadows under the case, the door and every figure |",
   floor="the surveyor's tape runs at least half of the frame width at 432px"),
5:dict(layout="SPLIT_HORIZON"),
7:dict(subject="An oak peg rail with one apricot shirt and one bluebonnet shirt of the same cut on neighbouring pegs and every other peg bare",
   craft="| 07 | CLOSE, parallel camera on a plaster wall | the two shirts, cloth models of one cut hung on neighbouring oak pegs, raking key with soft cast shadows on the plaster, a plum dado below and bare turned pegs along the rail |",
   floor="the two shirts own at least a third of the frame height"),
8:dict(subject="One bound paper open on a long oak table in a window light pool, four pens at its four edges on four blank manila folders and a mug by each place",
   craft="| 08 | MEDIUM, raking down a table top | the oak table, kit oak with grain under a window light pool, one open bound paper, four pens on four manila folders and four mugs, each with a contact shadow |",
   floor="the oak table owns at least half of the frame and the open paper spans at least 120 px at 432px"),
}
out=[];cur=None;i=0;inb=False
while i<len(L):
    ln=L[i]
    m=re.match(r"\| 0(\d) \|",ln)
    if m and int(m.group(1)) in NEW and 'craft' in NEW[int(m.group(1))]:
        out.append(NEW[int(m.group(1))]['craft']);i+=1;continue
    m=re.match(r"slide: (\d)$",ln)
    if m: cur=int(m.group(1))
    if ln.startswith('## ') and 'DOSSIER' not in ln and cur: pass
    if cur:
        s=S['S%d'%cur];nw=NEW.get(cur,{})
        if ln.startswith('layout: ') and 'layout' in nw: ln='layout: '+nw['layout']
        elif ln.startswith('  subject: ') and 'subject' in nw: ln='  subject: '+q(nw['subject'])
        elif ln.startswith('  focal: ') and 'subject' in nw: ln='  focal: '+q(nw['subject'])
        elif ln=='  bleeds:':
            out.append(ln);i+=1
            while L[i].startswith('  - '): i+=1
            out+=['  - top','  - left','  - right'];continue
        elif ln.startswith('claims: '): ln='claims: ['+', '.join(s['claims'])+']'
        elif ln.startswith('  kicker: '): ln='  kicker: '+q(s['kicker'])
        elif ln.startswith('  hook: '): ln='  hook: '+q(s['headline'])
        elif ln.startswith('  dek: '): ln='  dek: '+q(s['dek'])
        elif ln=='acceptance:' and 'floor' in nw:
            out.append(ln);i+=1;old=[]
            while L[i].startswith('- '): old.append(L[i]);i+=1
            out.append('- '+q("the subject is present and modelled with material and contact at 432 px: "+nw['subject']))
            out.append('- the type is seated with CH.seat where the picture left quiet, never on a plate')
            out.append('- '+nw['floor'])
            out.append('- no legible text, logo or brand mark is drawn in the art')
            out+=[o for o in old if 'window.FIG' in o]
            continue
    out.append(ln);i+=1
t='\n'.join(out)
t=t.replace("The type strings below are the directors' working lines until the copy chamber fixes them.","The type strings below are the copy of record from copy.json, and the subjects are the frames as built after the critic rounds.")
open(sb,'w').write(t)
