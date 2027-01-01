import json,subprocess,concurrent.futures as f
s=json.load(open("out/2026-12-31/tmp/state.json"))
s=s if isinstance(s,list) else s.get("deliveries",s)
rows=[x for x in s if x.get("result") and "2026-12-30T12:00"<(x["result"].get("scheduled_for") or "")<"2027-01-01T05:20"]
def q(x):
    j=x["result"].get("job_id"); i=x["identity"]
    r=subprocess.run(["python3","scripts/upload_post_rest.py","read","status","--query","job_id="+j],capture_output=True,text=True)
    try:
        d=json.loads(r.stdout)["response"]; res=d.get("results") or []
        res=res if isinstance(res,list) else list(res.values())
        o=[(a.get("success"),a.get("post_url") or a.get("url") or a.get("platform_post_id"),(a.get("error") or a.get("error_message") or a.get("message") or "")[:200]) for a in res]
        return (i["edition_id"],i["platform"],i["segment_index"],d.get("status"),o)
    except Exception as e: return (i["edition_id"],i["platform"],i["segment_index"],"ERR",r.stdout[:200]+r.stderr[:200])
with f.ThreadPoolExecutor(5) as p: out=list(p.map(q,rows))
json.dump(sorted(out),open("out/2026-12-31/earlier_scheduled.json","w"),indent=1)
for o in sorted(out): print(*o)
