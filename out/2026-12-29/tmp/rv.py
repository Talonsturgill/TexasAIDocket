import json,re,subprocess,html,sys,concurrent.futures as cf
sys.path.insert(0,'scripts/shared');sys.path.insert(0,'scripts/site');import fetch_doc
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/128 Safari/537.36"
l=json.load(open('ledger/docket.json'));li={x['id']:x for x in (l if isinstance(l,list) else l['items'])}
ids=sys.argv[1:]
urls={}
for i in ids:
    for c in li[i]['claims']: urls.setdefault(c['source_url'],[]).append((i,c['id'],c['verbatim_quote']))
def norm(s):
    s=s.replace('\\n',' ').replace('\\"','"').replace('\\/','/')
    s=html.unescape(s); s=re.sub(r'\\u([0-9a-fA-F]{4})',lambda m:chr(int(m[1],16)),s)
    for a,b in {'\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"','\u2013':'-','\u2014':'-','\xa0':' '}.items(): s=s.replace(a,b)
    return re.sub(r'[\s"]+','',s).lower()
def get(u):
    if u.lower().endswith('.pdf'):
        r=subprocess.run(['python3','scripts/shared/fetch_doc.py',u],capture_output=True,text=True)
        m=re.search(r'(out/\S+\.txt)',r.stdout+r.stderr)
        return u,'pdf%d'%r.returncode,(open(m[1]).read() if m and r.returncode==0 else r.stdout+r.stderr)[:4000000]
    import crawl_boundary
    r=subprocess.run(['python3','scripts/shared/crawl_boundary.py',u],capture_output=True,text=True)
    if r.returncode not in(0,): return u,'boundary%d'%r.returncode,(r.stdout+r.stderr)[:200]
    w=fetch_doc.robots_refusal(u)
    if w: return u,'robots',w
    r=subprocess.run(['curl','-sSL','-m','40','-A',UA,'-w','\n%{http_code}',u],capture_output=True,text=True,errors='replace')
    b,_,c=r.stdout.rpartition('\n'); return u,c,b
with cf.ThreadPoolExecutor(8) as ex: res=list(ex.map(get,urls))
for u,c,b in res:
    raw=norm(b); t=norm(re.sub(r'<[^>]+>',' ',b))
    miss=[q[1][-4:] for q in urls[u] if norm(q[2]) not in t and norm(q[2]) not in raw]
    print(urls[u][0][0],c,len(b),'ok',len(urls[u])-len(miss),'MISS',miss,u[:100], b[:150].replace('\n',' ') if not c.startswith(('200','pdf0')) else '')
