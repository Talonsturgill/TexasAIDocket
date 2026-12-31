import json,re,subprocess,html,unicodedata,difflib,urllib.request
d=json.load(open('ledger/docket.json'));I=d['items'] if isinstance(d,dict) else d
by={x['id']:x for x in I}
def txt(u):
    r=subprocess.run(['curl','-sSL','-m','30','-A','TexasAIDocket/1.0 (+https://texasaidocket.com)',u],capture_output=True)
    b=r.stdout.decode('utf8','ignore'); b=re.sub(r'(?s)<(script|style).*?</\1>',' ',b)
    return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',b)))
def n(s):
    s=unicodedata.normalize('NFKC',s)
    for a,b in {'’':"'",'‘':"'",'“':'"','”':'"','–':'-','—':'-'}.items(): s=s.replace(a,b)
    return re.sub(r'[\s\u200b]+','',s).lower()
for t in ['tx-2026-0142','tx-2026-0157','tx-2026-0253']:
    cache={}
    for c in by[t]['claims']:
        u=c['source_url']; cache.setdefault(u,txt(u)) 
        ok=n(c['verbatim_quote']) in n(cache[u])
        if not ok:
            print(c['id'],u,len(cache[u])); print('  Q:',c['verbatim_quote'][:400])
            w=c['verbatim_quote'].split()[0:4]; 
            i=cache[u].find(' '.join(c['verbatim_quote'].split()[1:4])); print('  P:',cache[u][max(0,i-60):i+420] if i>0 else 'no anchor')
t=txt('https://www.tceq.texas.gov/permitting/stormwater'); print(t[:3500])
