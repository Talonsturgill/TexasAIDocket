import json,re
D='out/2026-12-25'
C=json.load(open(D+'/copy.json'))
if isinstance(C['slides'],list):
    S={}
    for s in C['slides']:
        n=s['n']
        S[f'S{n}']={'n':n,'counter':f'{n:02d} / 09','headline':s['headline'],'body':s['dek'],'claims':s['claim_ids'],'labels':s['labels'],'file':f'slide-{n:02d}.html','cite':' '.join(s['claim_ids'])}
    C['slides']=S
    json.dump(C,open(D+'/copy.json','w'),indent=1,ensure_ascii=False)
B={v['n']:v for v in C['slides'].values()}
def fix(m):
    body=m.group(0); n=int(m.group(1)); s=B[n]
    body=re.sub(r'^claims:\n(?:- .*\n)+',f"claims: [{', '.join(s['claims'])}]\n",body,flags=re.M)
    body=re.sub(r'^type:\n(?:[ \-].*\n)+',lambda _: 'type:\n  hook: '+json.dumps(s['headline'])+'\n  dek: '+json.dumps(s['body'])+'\n',body,flags=re.M)
    return body
t=open(D+'/storyboard.md').read()
t=re.sub(r'```yaml\s*\nslide:\s*(\d+)\s*\n.*?```',fix,t,flags=re.S)
if 'VALUE CUT: frame 6' not in t: t=t.replace('## SLIDE DOSSIERS','VALUE CUT: frame 6, the deck leaves the close dark visit for the bright open county.\n\n## SLIDE DOSSIERS')
open(D+'/storyboard.md','w').write(t)
G=[{"phrase":"five years","slide":"slide-02.html","kind":"duration","value":5,"claim_ids":["c6"],"quoted_from":"c6"},
   {"phrase":"two years","slide":"slide-02.html","kind":"duration","value":2,"claim_ids":["c7"],"quoted_from":"c7"}]
claims={c.get('id') or c.get('claim_id'):c for c in (lambda x: x.get('claims',x) if isinstance(x,dict) else x)(json.load(open(D+'/claims.json')))}
for g in G:
    c=claims[g['quoted_from']]; g['quote']=c.get('quote') or c.get('verbatim') or c.get('text')
G+=[dict(g,slide='caption.txt') for g in G]
json.dump({"date":"2026-12-25","aggregates":G},open(D+'/aggregates.json','w'),indent=1)
