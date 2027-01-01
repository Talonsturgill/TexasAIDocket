import json,re
P="ledger/docket.json"; D=json.load(open(P)); I={x["id"]:x for x in D["items"]}; T="2026-12-31"
notes={
"tx-2026-0001":"The commission's order replacing the four peak method reads as filed. The Texas Register still gives January 6th, 2027 as the day it takes effect.",
"tx-2026-0057":"The public meeting on the Fermi permits is still set for January 4th, 2027 at the Panhandle High School Auditorium.",
"tx-2026-0092":"Both awards for running language models on modest machines are still listed, one in San Antonio and one at Texas A&M.",
"tx-2026-0242":"ExxonMobil's account of robotic pipe handling in the Permian reads the same, with the fleet wide rollout still ahead.",
"tx-2026-0244":"The Texas A&M protein screen still reads as published and its list of likely partners is still free to use.",
"tx-2026-0265":"Zipline's account of Uber Eats drone deliveries around Houston reads the same as at launch.",
"tx-2026-0419":"The citation rule reads as signed. It takes effect on January 1st, 2027.",
"tx-2026-0438":"SEG Solar's Tomball announcement reads the same. No delivery has happened yet.",
"tx-2026-0451":"ERCOT's rule page reads the same. The limit still waits on the utility commission.",
}
for k,n in notes.items():
    h=I[k]["history"][-1]; assert h["date"]==T and h.get("checked"); h["note"]=n
def claim(i,text,q,src):
    x=I[i]; n=max(int(re.search(r"c(\d+)$",c["id"])[1]) for c in x["claims"])+1
    ref=[c for c in x["claims"] if c["source_url"]==src][-1]
    x["claims"].append({"id":f"{i}-c{n}","text":text,"verbatim_quote":q,"source_url":src,"source_title":ref["source_title"],"source_type":ref["source_type"],"fetched":T})
def mv(i,n): I[i]["history"].append({"date":T,"note":n}); I[i]["last_verified"]=T
q=lambda i,c:[x for x in I[i]["claims"] if x["id"].endswith(c)][0]["source_url"]
claim("tx-2026-0003","The commission's docket for the application now lists 5884 filings.","5884 filing(s).",q("tx-2026-0003","c25"))
mv("tx-2026-0003","The final order approving Oncor's 765 kV line still governs. Filings keep arriving after the decision and the docket index now lists 5884.")
claim("tx-2026-0076","The commission's docket for the application now lists 544 filings.","544 filing(s).",q("tx-2026-0076","c22"))
mv("tx-2026-0076","The order approving Oncor's second West Texas line still stands. Landowners keep writing to the docket, which now lists 544 filings.")
t=open("out/2026-12-31/tmp/src/nws_03cdfd30.txt").read(); u=q("tx-2026-0218","c46")
claim("tx-2026-0218","The commission now counts 43 Texas counties with a confirmed screwworm detection.","Total Texas counties with a confirmed NWS detection: 43",u)
claim("tx-2026-0218","The commission now counts 225 Texas premises with a confirmed screwworm detection.","Total Texas premises confirmed with at least one NWS detection: 225",u)
claim("tx-2026-0218","The infested zone now reaches parts of Bexar, Comal, Guadalupe, Hays, Nueces and Victoria counties among others.",re.search(r"NOTICE: (There are.*?Zavala\.)",t)[1],u)
mv("tx-2026-0218","The commission now counts 225 Texas premises in 43 counties with a confirmed screwworm detection, up from 115 premises in 30. The infested zone now takes in parts of Bexar, Comal, Guadalupe, Hays, Nueces and Victoria counties.")
s=I["tx-2026-0218"]; a="counts 77 premises in 25 Texas counties"; assert a in s["summary"]; s["summary"]=s["summary"].replace(a,"counts 225 premises in 43 Texas counties")
I["tx-2026-0437"]["history"].append({"date":T,"note":"The agency's release and its program sheet would not open today, so the February 2nd, 2027 close is unconfirmed since the last look."})
json.dump(D,open(P,"w"),indent=1,ensure_ascii=False); open(P,"a").write("\n")
