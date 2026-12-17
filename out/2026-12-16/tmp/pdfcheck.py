import json,subprocess,re,glob,os,sys
d=json.load(open('ledger/docket.json'))
ids=sys.argv[1:]
norm=lambda s:re.sub(r'\s+',' ',re.sub(r'[\u2018\u2019]',"'",re.sub(r'[\u201c\u201d]','"',s))).strip().lower()
for it in d['items']:
    if it['id'] not in ids: continue
    for c in it['claims']:
        u=c.get('source_url','')
        r=subprocess.run(['python3','scripts/shared/fetch_doc.py','--date','2026-12-16','--chars','0',u],capture_output=True,text=True,timeout=180)
        m=re.search(r'(out/2026-12-16/tmp/src/\S+\.txt)',r.stdout+r.stderr)
        txt=open(m.group(1),errors='replace').read() if m and os.path.exists(m.group(1)) else ''
        q=norm(c.get('verbatim_quote',''))
        print(it['id'],c['id'],'exit',r.returncode,'found' if q and q[:120] in norm(txt) else 'NOT', u[:90])
