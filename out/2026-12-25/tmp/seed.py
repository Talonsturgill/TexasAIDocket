import json
C={c['id']:c for c in json.load(open('out/2026-12-25/claims.json'))['claims']}
titles={"hhsc":"Texas Health and Human Services Commission, HHSC Announces $37.5 Million in Federal Grants to Help Rural Providers Adopt AI, Expand Telehealth","sheet":"Texas Health and Human Services Commission, Rural Texas Strong initiative sheet","seg":"SEG Solar release, SEG Solar to Build AI-Powered Fully Automated 4 GW Module Factory in Texas","cald":"Caldwell County Commissioners Court, Resolution 29-2026"}
def cl(iid,ids):
    out=[]
    for n,k in enumerate(ids,1):
        c=C[k]; u=c['url']
        t=titles['seg'] if 'prnewswire' in u else titles['cald'] if 'caldwell' in u else titles['hhsc'] if '/news/2026/12/' in u else titles['sheet']
        out.append({"id":f"{iid}-c{n}","text":c['text'],"verbatim_quote":c['quote'],"source_url":u,"source_title":t,"source_type":c['source_type'],"fetched":"2026-12-25"})
    return out
rel=C['c1']['url']
items=[
{"id":"tx-2026-0437","title":"HHSC opens federal grants for rural health networks to put AI tools to work","summary":"The Texas Health and Human Services Commission is making $37.5 million in federal funding available to eligible health care networks and cooperatives. The money can pay for AI tools that help with clinical documentation, billing, coding, prior authorization and care coordination. It can also support telehealth and set up community access points for residents with limited broadband or cellular service. The program sheet calls this Initiative 3, Lone Star Advanced AI and Telehealth. Networks and cooperatives need at least 60% rural members to be eligible. Applications close February 2nd, 2027.",
 "topic":"health-and-education","decider":{"name":"Texas Health and Human Services Commission","type":"state-agency"},
 "geography":{"statewide":True,"counties":[],"on_ercot":None},"status":"open","confidence":"high",
 "key_dates":[{"date":"2026-12-17","kind":"filed","note":"Applications open for Initiative 3"},{"date":"2027-02-02","kind":"administrative_deadline","note":"Applications close for Initiative 3"}],
 "public_access":{"room":"contact_only","how":"Eligible rural networks and cooperatives apply through the HHSC Grants Portal by February 2nd, 2027. No public comment window or hearing is attached to the release.","url":rel,"closes":None},
 "history":[{"date":"2026-12-25","note":"HHSC's release and program sheet read as described. The request for application page itself did not open."}],
 "claims":cl("tx-2026-0437",["c1","c2","c3","c4","c5","c10","c11","c12","c13","c14","c15","c16","c18","c23"])},
{"id":"tx-2026-0438","title":"SEG Solar plans a fourth module factory in Tomball with AI inspection on its lines","summary":"SEG Solar announced Tomball #3, its fourth U.S. module factory. The company says the plant will produce heterojunction modules at 4 GW and estimates the investment at $350 million. It says four fully automated lines will run with AI inspection and electroluminescence testing at key stations. Delivery is scheduled for the end of 2027.",
 "topic":"power-and-the-grid","decider":{"name":"SEG Solar","type":"company"},
 "geography":{"statewide":False,"counties":["Harris"],"on_ercot":None},"status":"pending","confidence":"high",
 "key_dates":[{"date":"2026-12-21","kind":"decided","note":"SEG Solar announces the Tomball #3 factory"}],
 "public_access":{"room":"contact_only","how":"A company investment announcement carries no comment window or hearing. The release names the company and its chief executive.","url":C['c25']['url'],"closes":None},
 "history":[{"date":"2026-12-25","note":"The company release is the only account read. Delivery of the plant is still ahead."}],
 "claims":cl("tx-2026-0438",["c25","c26","c27","c28","c29","c30","c33"])},
{"id":"tx-2026-0439","title":"Caldwell County opposes high volume water cooling for large data centers","summary":"The Caldwell County Commissioners Court passed Resolution 29-2026 on May 14th, 2026. It opposes open-loop evaporative cooling and other high-volume potable water technologies in large data centers within water-constrained regions. It urges the state to require public reporting of expected electricity demand, water use and infrastructure effects. The resolution states that Texas counties lack general zoning authority.",
 "topic":"land-water-and-permitting","decider":{"name":"Caldwell County Commissioners Court","type":"county"},
 "geography":{"statewide":False,"counties":["Caldwell"],"on_ercot":None},"status":"decided","confidence":"high",
 "key_dates":[{"date":"2026-05-14","kind":"passed","note":"Commissioners court passes the resolution"}],
 "public_access":{"room":"contact_only","how":"The resolution is passed. Residents can reach the commissioners court about data centers proposed in the county.","url":C['c54']['url'],"closes":None},
 "history":[{"date":"2026-12-25","note":"The signed resolution reads as described on the county's own site."}],
 "claims":cl("tx-2026-0439",["c54","c55","c56","c57"])},
]
p='seed/docket_seed.json'; raw=open(p).read(); d=json.loads(raw)
L=d['items'] if isinstance(d,dict) else d
L.extend(x for x in items if x['id'] not in {y.get('id') for y in L})
for ind in (1,2):
    for asc in (False,True):
        if json.dumps(json.loads(raw),indent=ind,ensure_ascii=asc).strip()==raw.strip(): F=(ind,asc)
F=globals().get('F',(1,False))
open(p,'w').write(json.dumps(d,indent=F[0],ensure_ascii=F[1])+"\n")
