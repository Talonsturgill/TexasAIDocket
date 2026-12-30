import json,copy
P='out/2026-12-29/claims.json'
d=json.load(open(P)); C={c['id']:c for c in d['claims']}
k='claim' if 'claim' in C['c33'] else 'text'
C['c33'][k]='634 papers, 3.2 percent, met all six criteria.'
C['c37'][k]='The authors observed a concerning drop in PDF accessibility since 2019, largely among open access papers.'
json.dump(d,open(P,'w'),indent=1,ensure_ascii=False)
u=C['c19'].get('source_url') or C['c19'].get('url'); print(u, C['c19'])
L=json.load(open('ledger/docket.json')); i=[x for x in L['items'] if x['id']=='tx-2026-0455'][0]
i['title']="UT Austin launches ClearDay, an AI tool that makes course materials readable by a screen reader"
i['summary']="ClearDay is available now to University of Texas at Austin faculty and staff with a UT EID. It turns PDF articles, handwritten notes and photos of whiteboards into versions a screen reader can use. It grows out of the AI workflow doctoral student Jaxsen Day made for himself. Day has low vision and cerebral palsy. The university tells users to review what comes back before they share it and says the tool works best with academic articles today. It links the timing to a federal deadline in April 2027. Neither UT page gives an accuracy figure or a launch date."
i['status']='decided'
i['key_dates']=[{"date":"2026-12-02","kind":"decided","note":"UT Austin describes ClearDay as available now"}]
i['public_access']={"room":"contact_only","how":"UT Austin's launch page says who can use the tool and how.","url":u,"closes":None}
have={c['verbatim_quote'] for c in i['claims']}
n=len(i['claims'])
for cid,t in (('c19','Who can use it.'),('c20','What the university tells users.'),('c21','The built-in report.'),('c23','What it handles best today.')):
  q=C[cid]['quote']
  if q in have: continue
  n+=1; i['claims'].append({"text":t,"verbatim_quote":q,"source_url":u,"source_title":"UT Austin Office of Academic Technology, ClearDay","source_type":"primary_official","fetched":"2026-12-29","id":f"tx-2026-0455-c{n}"})
i['history'][-1]['note']="Admitted on the university's own accounts, its news story and its launch page. Neither gives a launch date or a test result."
json.dump(L,open('ledger/docket.json','w'),indent=2 if open('ledger/docket.json').read(400).find('\n  "')>0 else 1,ensure_ascii=False)
