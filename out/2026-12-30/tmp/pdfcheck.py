import json,re,subprocess,unicodedata
d=json.load(open('ledger/docket.json'));I=d['items'] if isinstance(d,dict) else d
by={x['id']:x for x in I}
def n(s):
    s=unicodedata.normalize('NFKC',s)
    for a,b in {'’':"'",'‘':"'",'“':'"','”':'"','–':'-','—':'-','\u00ad':'','…':'...'}.items(): s=s.replace(a,b)
    return re.sub(r'\s+','',s).lower()
urls={}
for t in ['tx-2026-0142']:
    for c in by[t]['claims']:
        u=c['source_url']
        if 'pdf' in u.lower() or 'DocumentCenter' in u: urls.setdefault(u,[]).append((t,c))
for u,cs in urls.items():
    r=subprocess.run(['python3','scripts/shared/fetch_doc.py',u],capture_output=True,text=True)
    m=re.search(r'(\S+\.txt)',r.stdout+r.stderr)
    print(r.returncode,u,m and m[1])
    if r.returncode or not m: print((r.stdout+r.stderr)[:300]); continue
    tx=n(open(m[1]).read())
    for t,c in cs: print('   ',c['id'],n(c['verbatim_quote']) in tx)
