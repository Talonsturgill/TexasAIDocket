import subprocess,re,html,json,sys
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36"
n=lambda s:re.sub(r'\W+',' ',html.unescape(s)).lower().strip()
d=json.load(open('ledger/docket.json')); items=d['items'] if isinstance(d,dict) else d
I={i['id']:i for i in items}; cache={}
sys.path.insert(0,'scripts/shared')
import crawl_boundary as cb
for iid in sys.argv[1:]:
    for c in I[iid]['claims']:
        u=c['source_url']
        if cb.forbidden(u): print(iid,c['id'][-3:],'FORBIDDEN',u[:80]); continue
        if u not in cache:
            p=subprocess.run(['curl','-sL','-m','30','-A',UA,'-w','\n%{http_code}',u],capture_output=True); t=p.stdout.decode('utf8','replace'); b,_,code=t.rpartition('\n')
            cache[u]=(code,n(re.sub(r'<[^>]+>',' ',re.sub(r'(?is)<(script|style).*?</\1>',' ',b))))
        code,t=cache[u]; print(iid,c['id'][-3:],code,n(c['verbatim_quote']) in t, len(t), u[:90])
