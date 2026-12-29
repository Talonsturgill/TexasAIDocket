import json,re,glob
d=json.load(open('ledger/docket.json')); items=d['items'] if isinstance(d,dict) else d
I={i['id']:i for i in items}
n=lambda s:re.sub(r'\W+',' ',s).lower().strip()
T={k:n(open(glob.glob(f'out/2026-12-28/tmp/src/{k}*.txt')[0]).read()) for k in('initiative-3','04272026','getmeetingfilestream_fileid_5915')}
for iid,key,u in (('tx-2026-0437','initiative-3','initiative-3.pdf'),('tx-2026-0032','04272026','1206'),('tx-2026-0027','getmeetingfilestream_fileid_5915','5915')):
    for c in I[iid]['claims']:
        if u in c['source_url']: print(iid,c['id'],n(c['verbatim_quote']) in T[key], '' if n(c['verbatim_quote']) in T[key] else c['verbatim_quote'][:150])
for iid in ('tx-2026-0027','tx-2026-0028','tx-2026-0203','tx-2026-0225','tx-2026-0032','tx-2026-0438','tx-2026-0042','tx-2026-0437'):
    i=I[iid]; print(iid,i['status'],i['last_verified'],'|',(i['history'][-1]['date'],i['history'][-1]['note'][:200])); 
    for c in i['claims']:
        if iid in('tx-2026-0225','tx-2026-0203','tx-2026-0028','tx-2026-0027'): print('    ',c['id'][-3:],c['source_url'][:110],'|',c['verbatim_quote'][:110])
