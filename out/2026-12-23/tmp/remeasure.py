import json,sys,urllib.request,urllib.robotparser,urllib.parse,datetime
sys.path.insert(0,"scripts/shared"); import crawl_boundary as cb
TODAY="2026-12-23"
UA="TexasAIDocket/1.0 re-verification (+https://texasaidocket.com) one conditional request per source per two days"
d=json.load(open("ledger/docket.json")); items=d["items"] if isinstance(d,dict) else d
def get(url):
    try:
        r=urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":UA}),timeout=25); return r.status, r.read(400000)
    except urllib.error.HTTPError as e: return e.code,b""
    except Exception as e: return "no answer",b""
res={}
for it in items:
    u=it.get("unreachable")
    if not u: continue
    out=[]
    urls=[c.get("source_url") for c in it.get("claims",[]) if c.get("source_url")]
    for h in u.get("hosts",[]):
        hu=[x for x in urls if urllib.parse.urlparse(x).hostname==h]
        robots=f"https://{h}/robots.txt"
        if u.get("boundary")=="robots":
            st,body=get(robots) if not cb.forbidden(robots) else ("refused by registry",b"")
            dis=None
            if st==200:
                rp=urllib.robotparser.RobotFileParser(); rp.parse(body.decode("utf-8","replace").splitlines())
                dis=[x for x in hu if not rp.can_fetch("TexasAIDocket",x)]
            out.append(dict(host=h,kind="robots",robots_status=st,still_disallowed=(len(dis)>0 if dis is not None else None),n=len(hu)))
        else:
            tgt=hu[0] if hu else robots
            why=cb.forbidden(tgt)
            st=get(tgt)[0] if not why else "refused by registry"
            out.append(dict(host=h,kind="blocks",url=tgt,status=st))
    res[it["id"]]=out
json.dump(res,open("out/2026-12-23/tmp/remeasure.json","w"),indent=1)
for k,v in res.items(): print(k,v)
