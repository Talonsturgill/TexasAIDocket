import json,re
fig=json.load(open('out/2026-12-26/figures.json')); C={c['id']:c for c in json.load(open('out/2026-12-26/claims.json'))['claims']}
def q(phrase,slide,kind,val,cid,sub):
    assert sub in C[cid]['quote'],(cid,sub); return dict(phrase=phrase,slide=slide,kind=kind,value=val,claim_ids=[cid],quoted_from=cid,quote=sub)
A=[q("500 jobs","slide-03.html","count",500,"c66","500 permanent jobs"),
 q("26 payments","slide-06.html","count",26,"c14","twenty-six scheduled payments to the City totaling $556,397,054"),
 q("6 months","slide-08.html","duration",6,"c20","six (6) month"),
 q("10 years","slide-05.html","duration",10,"c4","ten (10) consecutive years"),
 dict(phrase="15 years",slide="slide-05.html",kind="count",value=fig['grant_only_years']['value'],unit="years",from_date="2036-12-31",to_date="2051-12-31",claim_ids=["c4","c15"],computed_by="out/2026-12-26/compute.py grant_only_years, the last grant year 2051 in c15 minus the last abated year 2036 in c4"),
 q("500 permanent jobs","caption.txt","count",500,"c66","500 permanent jobs"),
 q("5,500 construction jobs","caption.txt","count",5500,"c67","5,500 construction jobs"),
 q("100 full-time equivalent jobs","caption.txt","count",100,"c17","minimum of 100 Full-Time Equivalent Jobs"),
 q("six months","caption.txt","duration",6,"c20","six (6) month"),
 q("26 scheduled payments","caption.txt","count",26,"c14","twenty-six scheduled payments to the City totaling $556,397,054")]
for p in ('out','runs/carousel'): json.dump({"date":"2026-12-26","aggregates":A},open(f'{p}/2026-12-26/aggregates.json','w'),indent=1)
# storyboard post-process
s=open('out/2026-12-26/storyboard.md').read()
s=re.sub(r'^claims:\n((?:- c\d+\n)+)',lambda m:'claims: ['+', '.join(re.findall(r'c\d+',m[1]))+']\n',s,flags=re.M)
cp=json.load(open('out/2026-12-26/copy.json'))['slides']; n=[0]
def acc(m):
    n[0]+=1; h=cp[f'S{n[0]}']['headline']
    return m[0]+f"- 'the headline reads \"{h.replace(chr(39),chr(39)*2)}\"'\n"
if 'the headline reads "' not in s: s=re.sub(r'^acceptance:\n',acc,s,flags=re.M)
open('out/2026-12-26/storyboard.md','w').write(s); open('runs/carousel/2026-12-26/storyboard.md','w').write(s)
