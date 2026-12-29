import json,subprocess,sys,datetime
from concurrent.futures import ThreadPoolExecutor
s=json.load(open('out/2026-12-28/tmp/state.json'))
now=datetime.datetime.now(datetime.timezone.utc)
jobs=[]
for e in s:
    r=e.get('result') or {}; i=e['identity']; sf=r.get('scheduled_for') or ''
    if 'SCHEDULED' in (r.get('state'),e.get('state')) and sf>='2026-12-28T04' : jobs.append((i,sf,r))
def q(x):
    i,sf,r=x
    t=datetime.datetime.fromisoformat(sf.replace('Z','+00:00'))
    if t>now: return i,sf,'STILL SCHEDULED',''
    p=subprocess.run(['python3','scripts/upload_post_rest.py','read','status','--query','job_id='+r['job_id']],capture_output=True,text=True)
    try: v=json.loads(p.stdout)['response']
    except Exception: return i,sf,'READ ERROR',p.stdout[-200:]+p.stderr[-200:]
    res=v.get('results') or []
    out=[(z.get('platform'),z.get('success'),z.get('post_url') or z.get('url') or z.get('error_message') or z.get('message')) for z in (res if isinstance(res,list) else [res])]
    return i,sf,v.get('status'),out
with ThreadPoolExecutor(4) as ex: R=list(ex.map(q,jobs))
R.sort(key=lambda x:x[1])
json.dump(R,open('out/2026-12-28/tmp/recon.json','w'),indent=1,default=str)
for i,sf,st,o in R: print(i['edition_id'],i['platform'],i['segment_index'],sf[5:16],st,str(o)[:170])
