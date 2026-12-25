import re,json,yaml,sys
sb='out/2026-12-22/storyboard.md'
t=open(sb).read()
c=json.load(open('out/2026-12-22/copy.json'));S=c['slides'] if 'slides' in c else c
SUBJ={
1:("FULL_BLEED","Through a full height glass wall, the patient in a rust shirt sits alone on the exam table in a sun pool with his back three quarters to the corridor, the doctor's chair empty, while one bluebonnet role model walks out past the right edge"),
2:("FIGURE_SCALE","Four men of one height seen from behind in a corridor, the patient in rust and three role models in bluebonnet, throwing the same shadow on the plaster four times"),
3:("DIAGRAM","A sage loop pile clinic carpet relief with two doorways, pressed shoe prints fading into the pile and three walks stitched in bluebonnet thread arriving behind an empty pair of rust shoes"),
4:("OBJECT_AND_CAPTION","A surveyor's tape drawn across a studio floor in five equal bays, one doorway and a brass clamp on the end of the first bay, three bluebonnet role models at the hook end and the patient beyond the blade, cut by the right edge"),
5:("SPLIT_HORIZON","A hundred counted patients on a clinic forecourt, sixty loose in low sun beyond a seamed steel canopy roof and forty in its plum shade facing the one lit doorway"),
6:("CLOSE_CROP","From inside the shaded forty, a glazed door leaf stands ajar with the sunlit sixty soft through frosted glass and sharp only in the opening"),
7:("OBJECT_AND_CAPTION","An oak peg rail with one apricot shirt and one bluebonnet shirt of the same cut on neighbouring pegs and every other peg bare"),
8:("FULL_BLEED","One bound paper open on a long oak table in a window light pool, four pens at its four edges on four blank manila folders and a mug by each place"),
9:("FULL_BLEED","One eye height clinic corridor under a ceiling, closed four times by glazed partitions with four closed doors receding, the patient small beyond the last and the lit workstation cart at the first door"),
}
over=json.load(open('out/2026-12-22/tmp/dossier_over.json')) if len(sys.argv)>1 else {}
def fix(m):
    d=yaml.safe_load(m.group(1))
    if not isinstance(d,dict) or 'slide' not in d or 'primary_image' not in d: return m.group(0)
    n=d['slide'];s=S['S%d'%n];lay,subj=SUBJ[n]
    d['layout']=lay
    d['primary_image']['subject']=subj
    d['primary_image']['bleeds']=['top','left','right']
    d['claims']=list(s['claims'])
    d['type']['kicker']=s['kicker'];d['type']['hook']=s['headline'];d['type']['dek']=s['dek']
    if s.get('labels'): d['type']['labels']=list(s['labels'])
    else: d['type'].pop('labels',None)
    if 'composition' in d and 'focal' in d['composition']: d['composition']['focal']=subj
    acc=d.get('acceptance',[])
    d['acceptance']=["the subject is present and modelled with material and contact at 432 px: "+subj]+[a for a in acc[1:] if ('CH.seat' in a or 'no legible text' in a)]
    for k,v in over.get(str(n),{}).items():
        cur=d
        ks=k.split('.')
        for kk in ks[:-1]: cur=cur[kk]
        cur[ks[-1]]=v
    return "```yaml\n"+yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=10000)+"```"
t2=re.sub(r"```yaml\n(.*?)```",fix,t,flags=re.S)
open(sb,'w').write(t2)
print('ok')
