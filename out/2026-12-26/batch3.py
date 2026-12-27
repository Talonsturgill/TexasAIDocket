import json,re
P="ledger/docket.json";T="2026-12-26";doc=json.load(open(P));x=[i for i in doc["items"] if i["id"]=="tx-2026-0246"][0]
B="https://cdn.prod.website-files.com/67fcab04e05680343de9ea4e/"
P9=(B+"6b19b0d79c165c214f12b4f2_Starbase%20City%20Commission-Packet-2026-12-09.pdf","City of Starbase, City Commission packet for December 9th, 2026, SpaceX agreements","out/2026-12-26/tmp/src/packet-1209.txt")
P14=(B+"6b2073c235d7fea3e3063e64_Starbase%20City%20Commission-Packet-2026-12-14.pdf","City of Starbase, City Commission minutes of December 9th, 2026, in the December 14th packet","out/2026-12-26/tmp/src/packet-1214.txt")
norm=lambda s:re.sub(r"\s+"," ",s)
def c(t,q,s):
    assert norm(q) in norm(open(s[2]).read()),q
    n=max(int(k["id"].split("-c")[1]) for k in x["claims"])+1
    x["claims"].append({"id":f'{x["id"]}-c{n}',"text":t,"verbatim_quote":q,"source_url":s[0],"source_title":s[1],"source_type":"primary_official","fetched":T})
c("The minutes record a 2 to 0 vote for both SpaceX agreements.","authorizing the City Administrator to execute the agreements, as presented. Mayor Peden seconded the motion. The motion passed 2–0.",P14)
c("Two of the three commission members were present for the vote.","Present: Mayor Peden and Commissioner Ruvalcaba. Absent: Commissioner Buss.",P14)
c("SpaceX's tax team presented 500 permanent jobs.","500 permanent jobs, with hiring preference for Cameron County residents,",P14)
c("The minutes say the plant would run on natural gas and make its own power.","The facility would generate its own natural gas power, limiting additional demand on the Texas electrical grid,",P14)
c("The first agreement abates all of the city's property tax on improvements.","an abatement of 100% of City ad valorem taxes on the Taxable Value of any Improvements",P9)
c("The minutes give the abatement years.","ten years of 100 percent City property tax abatement, from 2027 through 2036, with payments in lieu of taxes;",P14)
c("The agreement counts a transferred employee as a new job.","will be deemed to have been created and filled for purposes of this Agreement by the transfer of an employee from other facilities of Owner or an Owner Affiliate.",P9)
c("SpaceX may end the abatement agreement on six months' notice.","Owner shall have the right, at any time and for any reason, to terminate this Agreement upon six (6) month’s prior written notice to the City.",P9)
c("The property tax resolution is a statement of intent.","This Resolution is a statement of intent only. It does not adopt a",P9)
x["summary"]=x["summary"].replace("SpaceX committed to invest at least $5 billion and create at least 100 full-time jobs by December 31st, 2030.","The city's minutes record a 2 to 0 vote with one commissioner absent. The first agreement gives SpaceX a 100 percent abatement of the city's property tax from 2027 through 2036. SpaceX committed to invest at least $5 billion and create at least 100 full-time jobs by December 31st, 2030. It presented 500 permanent jobs to the commission. The agreement counts employees transferred from other SpaceX sites toward the 100. SpaceX may end the deal at any time on 6 months' notice.")
json.dump(doc,open(P,"w"),indent=json_indent,ensure_ascii=False) if 0 else None
raw=open(P).read(); ind=len(re.search(r'\n( +)"',raw).group(1)); asc=("\\u" in raw)
open(P,"w").write(json.dumps(doc,indent=ind,ensure_ascii=asc)+("\n" if raw.endswith("\n") else ""))
