import json,sys,urllib.request,urllib.robotparser,urllib.parse,ssl
sys.path.insert(0,'scripts/site'); import reverify
UA=reverify.UA
d=json.load(open('ledger/docket.json'))
def get(url,ua=UA):
    try:
        r=urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":ua}),timeout=25); return r.status, r.read(400000).decode('utf-8','replace')
    except urllib.error.HTTPError as e: return e.code,''
    except Exception as e: return 'noanswer:'+type(e).__name__,''
out={}
for it in d['items']:
    u=it.get('unreachable')
    if not u: continue
    res={}
    for h in u['hosts']:
        st,txt=get(f"https://{h}/robots.txt")
        urls=[c.get('source_url') for c in it.get('claims',[]) if h in (c.get('source_url') or '')]
        allowed=None
        if st==200:
            rp=urllib.robotparser.RobotFileParser(); rp.parse(txt.splitlines())
            allowed=all(rp.can_fetch(UA,x) for x in urls) if urls else True
        page=None
        if allowed and urls:
            page=get(urls[0])[0]
        res[h]={'robots':st,'allowed':allowed,'page':page}
    out[it['id']]=res; print(it['id'],u['boundary'],res,flush=True)
json.dump(out,open('out/2026-12-16/tmp/remeasure.json','w'),indent=1)
