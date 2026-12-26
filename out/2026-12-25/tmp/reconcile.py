import json,subprocess,datetime,sys
s=json.load(open("out/2026-12-25/tmp/state.json"))
now=datetime.datetime.now(datetime.timezone.utc)
eds={"2026-12-22","2026-12-23","velocity-2026-12-24-1","velocity-2026-12-24-2","velocity-2026-12-24-3","velocity-2026-12-25-1","velocity-2026-12-25-2","velocity-2026-12-25-3"}
def get(q):
    p=subprocess.run(["python3","scripts/upload_post_rest.py","read"]+q,capture_output=True,text=True)
    try: return json.loads(p.stdout)["response"]
    except Exception: return {"err":p.stdout[-200:]+p.stderr[-200:]}
hist={}
for pg in range(1,5):
    for h in get(["history","--query",f"page={pg}","--query","limit=100"]).get("history",[]):
        hist.setdefault(h.get("request_id"),[]).append(h)
    
out=[]
for e in s:
    i=e["identity"]; r=e.get("result") or {}
    if i["edition_id"] not in eds: continue
    hs=hist.get(r.get("request_id"),[])
    if not hs and r.get("job_id"):
        hs=[h for v in hist.values() for h in v if h.get("job_id")==r.get("job_id")]
    when=r.get("scheduled_for")
    if hs: st="PUBLISHED" if any(h.get("success") for h in hs) else "FAILED "+str(hs[0].get("error_message"))[:160]
    elif when and when>now.strftime("%Y-%m-%dT%H:%M"): st="SCHEDULED"
    else: st="NOHIST "+str(r.get("state"))
    out.append((i["edition_id"],i["platform"],i["placement"],i["segment_index"],st,when,(hs[0].get("post_url") if hs else None)))
import collections
print(collections.Counter(o[4].split()[0] for o in out))
for o in out:
    if o[4].split()[0]!="PUBLISHED": print(o[:6])
json.dump(out,open("out/2026-12-25/tmp/earlier_posts.json","w"),indent=1)
