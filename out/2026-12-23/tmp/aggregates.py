import json, re, subprocess
D='out/2026-12-23'
claims={c['id']:c for c in json.load(open(f'{D}/claims.json'))['claims']}
fig=json.load(open(f'{D}/figures.json'))
def quote(cid):
    c=claims[cid]; return c.get('verbatim_quote') or c.get('quote') or c.get('text')
r=subprocess.run(['python3','scripts/carousel/aggregate_check.py','--date','2026-12-23'],capture_output=True,text=True).stdout
items=re.findall(r'- (\S+): "([^"]+)" is a computed', r)
try: prev=json.load(open(f'{D}/aggregates.json'))['aggregates']
except Exception: prev=[]
have={(a['slide'],a['phrase']) for a in prev}
WORD={'two':2,'three':3}
def entry(slide,phrase):
    m=re.match(r'([\d,]+|two|three)\b',phrase); v=WORD.get(m.group(1)) or int(m.group(1).replace(',',''))
    if v==38: return dict(kind='count',value=38,computed_by='compute.py cells_per_image, c10\'s 25,761 annotated cells divided by its 680 images, rounded half up to a whole cell')
    if v==2 and 'measure' in phrase: return dict(kind='count',value=2,computed_by='count of the measures c13 names, mAP50 and F1')
    for k,f in fig.items():
        if isinstance(f,dict) and f.get('value')==v and f.get('from'):
            cid=f['from'][0]; return dict(kind='count',value=v,quoted_from=cid,quote=quote(cid))
    raise SystemExit(f'unmapped {slide} {phrase}')
for s,p in items:
    if (s,p) not in have: prev.append(dict(phrase=p,slide=s,**entry(s,p)))
json.dump({'date':'2026-12-23','_note':'Every count the deck states that aggregate_check flagged, with the claim it was quoted from or the code that computed it.','aggregates':prev},open(f'{D}/aggregates.json','w'),indent=1)
print(len(prev))
