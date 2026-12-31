import json,subprocess,datetime,concurrent.futures as cf
s=json.load(open('out/2026-12-30/tmp/state.json'))
L=[e for e in s if e['started_at']>'2026-12-28' and (e.get('result') or {}).get('state')=='SCHEDULED']
def f(e):
    r=subprocess.run(['python3','scripts/upload_post_rest.py','read','status','--query','job_id='+e['result']['job_id']],capture_output=True,text=True,timeout=60)
    try:d=json.loads(r.stdout)['response']
    except Exception:d={'err':(r.stdout+r.stderr)[:200]}
    return e,d
out=[]
with cf.ThreadPoolExecutor(4) as x:
    for e,d in x.map(f,L): out.append({'id':e['identity'],'result':e['result'],'status':d})
json.dump(out,open('out/2026-12-30/tmp/recon.json','w'),indent=1)
from collections import Counter
print(len(out),Counter(str(o['status'].get('status') or o['status'].get('err')) for o in out)); print(json.dumps(out[0])[:1500])
