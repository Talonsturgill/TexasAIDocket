import json
p='ledger/docket.json'; raw=open(p,encoding='utf-8').read(); d=json.loads(raw)
fmt=None
for ind in (1,2,None):
    for asc in (False,True):
        s=json.dumps(d,indent=ind,ensure_ascii=asc)
        if s+"\n"==raw or s==raw: fmt=(ind,asc,raw.endswith("\n"))
assert fmt,"format unknown"
notes={
"tx-2026-0170":"Where Hays County's policy on AI in surveillance stands is still unconfirmed. The agenda archive remains closed to this project.",
"tx-2026-0042":"Young County's next step on the Project Saltworks application is not confirmed. The county weekly stays closed to this project.",
"tx-2026-0075":"The canvassed result of Pflugerville's charter election is still unconfirmed. The entry continues to rest on the early voting account.",
"tx-2026-0116":"Nothing new could be confirmed about the Dallas committee's police technology briefing because the city's legislative record turns this project away.",
"tx-2026-0053":"Whether Houston ISD's board adopted the artificial intelligence policy remains unconfirmed. No adopted copy was found and the district's agenda records stay closed to this project.",
"tx-2026-0088":"The Brazos County assignment of the RELLIS data center agreement could not be reread. The county site still refuses this project.",
"tx-2026-0036":"Guadalupe County's vote to end its plate reader contract stands on the last reading. The cited outlets remain closed to this project.",
"tx-2026-0043":"Archer County's denial of the tax abatement could not be reread because the cited station stays closed to this project.",
"tx-2026-0045":"The Lubbock County resolution is unconfirmed on this reading. The cited station's pages remain closed to this project.",
"tx-2026-0055":"Conroe's vote rests on the last confirmed account. No fresh reading of it was possible.",
"tx-2026-0073":"The House committee hearing on data centers could not be reread from the legislative library.",
"tx-2026-0097":"The state's AI training requirement was not reread. The capitol site's bill text stays closed to this project.",
"tx-2026-0113":"The technology agency's implementation page could not be reread on this pass.",
"tx-2026-0180":"Leander's notice ending its plate reader payments stays closed to this project, so the entry is unconfirmed on this reading.",
"tx-2026-0029":"The Williamson County grant to Compal could not be reread. The county notice still refuses this project.",
"tx-2026-0181":"The Battalion Oil announcement about Collide could not be reread from the wire service.",
}
n=0
for i in d['items']:
    if i['id'] in notes:
        h=i.setdefault('history',[])
        if not any(x.get('date')=='2026-12-25' for x in h):
            h.append({"date":"2026-12-25","note":notes[i['id']]}); n+=1
    if i['id']=="tx-2026-0092":
        for x in i['history']:
            if x.get('date')=='2026-12-25' and x.get('checked'):
                x['note']="Both National Science Foundation award records for UT San Antonio and Texas A&M still read as this entry quotes them."
open(p,'w',encoding='utf-8').write(json.dumps(d,indent=fmt[0],ensure_ascii=fmt[1])+("\n" if fmt[2] else ""))
print(n,fmt)
