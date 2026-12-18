import json,subprocess,datetime,sys
st=json.load(open('out/2026-12-17/tmp/state_init.json'))
now=datetime.datetime.now(datetime.timezone.utc)
rows=[]
for e in st:
    r=e.get('result') or {}
    sf=r.get('scheduled_for')
    if not sf or r.get('state')!='SCHEDULED': continue
    t=datetime.datetime.fromisoformat(sf.replace('Z','+00:00'))
    if now-datetime.timedelta(hours=36) < t <= now:
        rows.append((e['identity'],r['job_id'],sf,e.get('state')))
out=[]
for ident,job,sf,s in rows:
    p=subprocess.run(['python3','scripts/upload_post_rest.py','read','status','--query',f'job_id={job}'],capture_output=True,text=True)
    try: resp=json.loads(p.stdout)['response']
    except Exception: resp={'raw':p.stdout[:300]+p.stderr[:300]}
    out.append({'identity':ident,'job_id':job,'slot':sf,'status':resp})
json.dump(out,open('out/2026-12-17/earlier_scheduled.json','w'),indent=1)
for o in out:
    r=o['status']; res=r.get('results') or r.get('result') or []
    summ=r.get('status')
    links=[]
    if isinstance(res,list):
        for x in res: links.append((x.get('platform'),x.get('success'),x.get('post_url') or x.get('url'),(x.get('error_message') or '')[:80]))
    print(o['identity']['edition_id'],o['identity']['platform'],o['identity']['placement'],o['slot'],summ,links)
print(len(out))
