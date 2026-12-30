import json,subprocess
from concurrent.futures import ThreadPoolExecutor as T
d={i['id'][-4:]:i for i in json.load(open('ledger/docket.json'))['items']}
t=json.load(open('ledger/carousel/topics.json')); t=t.get('topics') or t.get('entries') or next(v for v in t.values() if isinstance(v,list))
used={e.get('docket_item'):e['date'] for e in t}
def f(k):
    i=d[k]; r=subprocess.run(['python3','scripts/story_guard.py','check','--edition-id','2026-12-29','--text',i['title']+'. '+i['summary'].split('. ')[0]],capture_output=True,text=True,timeout=100)
    return k,r.returncode,[l.strip()[:150] for l in r.stdout.splitlines() if 'SKIP' in l][:2]
with T(2) as p:
    for k,rc,s in p.map(f,'0449 0418 0438 0426 0455 0446 0243 0416'.split()): print(k,rc,used.get('tx-2026-'+k),d[k]['title'][:80],s)
