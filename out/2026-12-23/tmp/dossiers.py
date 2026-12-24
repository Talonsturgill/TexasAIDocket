import json, re, yaml
D='out/2026-12-23'
copy=json.load(open(f'{D}/copy.json'))['slides']
fig=json.load(open(f'{D}/figures.json'))
acc=json.load(open(f'{D}/accent.json'))
RECTS=json.load(open(f'{D}/tmp/rects.json'))
def fmt(v):
    return f"{v:,}" if isinstance(v,int) else str(v)
valmap={}
for k,v in fig.items():
    if isinstance(v,dict) and 'value' in v: valmap.setdefault(fmt(v['value']),k)
S={
1:dict(layout="OBJECT_AND_CAPTION",subject="A microscope with a smartphone clipped to its eyepiece, the lit screen showing violet cells with the large ones boxed in gold, and a second phone lying lit on a blue bench",tech="txthree",cam="wide",eye=1.3,cues=["CAST_SHADOW","OCCLUSION","RELATIVE_SIZE"],data=("smartphones","count of smartphones modelled in the scene, one on the eyepiece and one on the bench")),
2:dict(layout="CLOSE_CROP",subject="A finished violet-to-rose smear on a frosted-end glass slide on a cerulean lab pad, a gloved fingertip steadying the frost and a bead of aspirate under a needle tip",tech="txthree",cam="macro",eye=0.16,cues=["CAST_SHADOW","OCCLUSION","LINEAR_PERSPECTIVE"],data=None),
3:dict(layout="CLOSE_CROP",subject="One phone photo's field built in 3D at cell scale, violet lymphocytes among pale red cells on lilac glass, each lymphocyte in a raised box, gold on the larger cells",tech="txthree",cam="macro",eye=0.0001,cues=["CAST_SHADOW","OCCLUSION","RELATIVE_SIZE"],data=("cells_per_image","instance count of boxed lymphocytes in the field, checked in code")),
4:dict(layout="FIGURE_SCALE",subject="A pathologist on a lab stool at the microscope, turned three quarters away, a chrome tally counter on the bench edge in front",tech="txthree",cam="interior",eye=1.13,cues=["CAST_SHADOW","OCCLUSION","LINEAR_PERSPECTIVE"],data=None),
5:dict(layout="FIGURE_SCALE",subject="A kraft ream tower of annotated-cell sheets on the studio sweep, far taller than the scientist standing at its foot, a glass slide on top and a phone at the base",tech="txthree",cam="low",eye=1.05,cues=["CAST_SHADOW","RELATIVE_SIZE","HEIGHT_IN_FIELD"],data=("cells_annotated","sheet count of the ream tower, one sheet per annotated cell, checked in code")),
6:dict(layout="DIAGRAM",subject="Two kraft slide folders on a cobalt bench, 11 and 34 glass slides at one pitch from one start line, so the counts read as two lengths",tech="txthree",cam="axonometric",eye=0.6,cues=["CAST_SHADOW","OCCLUSION","LINEAR_PERSPECTIVE"],data=("aspirates_lymphoma","slide count in the long folder, with aspirates_non_lymphoma setting the short folder")),
7:dict(layout="DIAGRAM",subject="A long-lens macro of a violet microscope stage, the aspirate slide ticked behind, a stage micrometer in front with two railed tracks of 100 marks filled by cyan rods",tech="txthree",cam="macro",eye=0.3,cues=["CAST_SHADOW","OCCLUSION","RELATIVE_SIZE"],data=("map50_pct","filled length of the first micrometer track, with f1_pct setting the second")),
8:dict(layout="OBJECT_AND_CAPTION",subject="A bank of violet enamel pathology slide cabinets, every drawer shut but one, pulled open on a tray of slides that all carry the same violet and rose smear",tech="txthree",cam="high",eye=1.9,cues=["CAST_SHADOW","OCCLUSION","LINEAR_PERSPECTIVE"],data=None),
9:dict(layout="OBJECT_AND_CAPTION",subject="A lab bench at last light, a cobalt slide box standing full beside an open milky box whose slots are bare, an idle microscope behind with no phone on it",tech="txthree",cam="interior",eye=1.2,cues=["CAST_SHADOW","OCCLUSION","RELATIVE_SIZE"],data=("aspirates_lymphoma","count of slides standing in the full box, checked in code")),
}
out=["","## SLIDE DOSSIERS","","Bespoke: each artist composed its own picture and placed its type. Subjects are what the artists built (out/2026-12-23/work/notes-NN.md).",""]
for n in range(1,10):
    c=copy[f'S{n}']; s=S[n]
    text=" ".join([c.get('kicker',''),c.get('headline',''),c.get('body','')])
    nums=[]
    for m in re.findall(r'\d[\d,]*(?:\.\d+)?',text):
        m=m.rstrip(',')
        if m in valmap and not any(x['value']==m for x in nums): nums.append({'value':m,'value_from':f'figures.{valmap[m]}'})
    d={'slide':n,'layout':s['layout'],'primary_image':{'subject':s['subject'],'rect':RECTS[str(n)],'bleeds':[e for e,ok in (('left',RECTS[str(n)][0]==0),('right',RECTS[str(n)][0]+RECTS[str(n)][2]>=1080),('top',RECTS[str(n)][1]==0),('bottom',RECTS[str(n)][1]+RECTS[str(n)][3]>=1350)) if ok]},
       'accent':acc['hex'] if n in acc['frames'] else 'none','claims':c['claims'],
       'type':{'kicker':c.get('kicker',''),'hook':c.get('headline',''),'dek':c.get('body','')},
       'numerals':nums,
       'composition':{'structure':'BESPOKE. The slide artist composes the picture and places the type where this picture leaves quiet (knowledge/carousel/BESPOKE.md).'},
       'art':{'technique':s['tech'],'palette':'explainer tone, violet and rose stain, cobalt and cerulean studio, dusk gold only on the intermediate-to-large lymphocyte','value_structure':'LOOK V2 explainer tone, shadows lean violet and navy, no near black field, subject at least half the frame.'},
       'verbatim':[],
       'acceptance':[f"the subject is present and modelled with material and contact at 432 px: {s['subject'].split(',')[0].lower()}",'the type is seated with CH.seat where the picture left quiet, never on a plate','no legible text, logo or brand mark is drawn in the art'],
       'depth':{'camera':s['cam'],'eye':s['eye'],'cues':s['cues']}}
    if s['data']: d['data_in_art']={'figure':s['data'][0],'drives':s['data'][1]}
    cl=d.pop('claims'); ty=d.pop('type')
    body=yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=200).rstrip()
    q=lambda t: '"'+t.replace('"','\\"')+'"'
    ins="claims: ["+", ".join(cl)+"]\ntype:\n  kicker: "+q(ty['kicker'])+"\n  hook: "+q(ty['hook'])+"\n  dek: "+q(ty['dek'])
    body=body.replace("\nnumerals:", "\n"+ins+"\nnumerals:",1)
    out.append("```yaml"); out.append(body); out.append("```"); out.append("")
sb=open(f'{D}/storyboard.md').read()
if '## SLIDE DOSSIERS' in sb: sb=sb[:sb.index('\n## SLIDE DOSSIERS')]
open(f'{D}/storyboard.md','w').write(sb.rstrip()+"\n"+"\n".join(out))
print('ok')
