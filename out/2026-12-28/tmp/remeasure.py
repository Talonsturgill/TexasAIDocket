import json,subprocess,urllib.robotparser as rp,sys
from concurrent.futures import ThreadPoolExecutor
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36"
d=json.load(open('ledger/docket.json')); items=d['items'] if isinstance(d,dict) else d
U=[i for i in items if i.get('unreachable')]
print(len(U)); print(json.dumps(U[0]['unreachable'],indent=1))
def get(u,ua=UA):
    p=subprocess.run(['curl','-sL','-m','25','-A',ua,'-w','\n%{http_code}',u],capture_output=True,text=True,errors='replace')
    b,_,c=p.stdout.rpartition('\n'); return c,b
hosts={}
for i in U:
    for c in i['claims']:
        from urllib.parse import urlparse
        h=urlparse(c['source_url']).netloc
        if h in i['unreachable']['hosts']: hosts.setdefault(h,set()).add(c['source_url'])
    for h in i['unreachable']['hosts']: hosts.setdefault(h,set())
def m(h):
    c,b=get(f'https://{h}/robots.txt'); us=sorted(hosts[h]); r=None
    if c=='200' and 'user-agent' in b.lower():
        p=rp.RobotFileParser(); p.parse(b.splitlines())
        r={u:[p.can_fetch(a,u) for a in('ClaudeBot','anthropic-ai','*')] for u in us or [f'https://{h}/']}
    page=None
    if r is None or all(all(v) for v in r.values()):
        page=[(u,get(u)[0]) for u in us[:2]]
    return h,c,r,page
with ThreadPoolExecutor(8) as ex: R=list(ex.map(m,sorted(hosts)))
for h,c,r,p in R: print(h,c,'robots:',None if r is None else {tuple(v) for v in r.values()},'page:',p, '|', [ (i['id'],i['unreachable']['boundary'],i['unreachable']['checked']) for i in U if h in i['unreachable']['hosts']][:4])
json.dump([(h,c,(None if r is None else {k:v for k,v in r.items()}),p) for h,c,r,p in R],open('out/2026-12-28/tmp/remeasure.json','w'),indent=1)
