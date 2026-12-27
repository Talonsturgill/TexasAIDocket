import json
P="ledger/docket.json"; T="2026-12-26"
raw=open(P).read(); doc=json.loads(raw); D=doc["items"]; I={i["id"]:i for i in D}
def claim(it,text,q,url,title,st):
    n=max(int(c["id"].split("-c")[1]) for c in it["claims"])+1
    it["claims"].append({"id":f'{it["id"]}-c{n}',"text":text,"verbatim_quote":q,"source_url":url,"source_title":title,"source_type":st,"fetched":T})
def note(k,t,checked=True):
    h=I[k]["history"]; h[:]=[x for x in h if not(x.get("date")==T and x.get("checked"))]
    e={"date":T,"note":t}
    if checked:e["checked"]=True
    h.append(e)
def stamp(k): I[k]["last_verified"]=T
# Pflugerville
x=I["tx-2026-0075"]; u="https://communityimpact.com/pflugerville-hutto/voter-guide/november-2026-general-election/"; tt="Community Impact, Pflugerville and Hutto voter guide, November 2026 general election"
claim(x,"Proposition B asked voters to add a charter section requiring council protections for data, facial recognition and surveillance technology and a responsible artificial intelligence framework.","Shall the City of Pflugerville City Charter be amended to add a new section requiring the City Council to adopt protections governing the collection, use, retention, and oversight of data, facial recognition, and surveillance technologies, to establish transparent approval processes for such technologies, and to require a responsible artificial intelligence framework?",u,tt,"journalism")
claim(x,"Community Impact's results page shows 18,681 votes for Proposition B.","18,681 votes",u,tt,"journalism")
claim(x,"Community Impact's results page shows 5,916 votes against Proposition B.","5,916 votes",u,tt,"journalism")
x["title"]="Pflugerville voters add a section on the city's use of artificial intelligence to the city charter"
x["summary"]="Pflugerville voters approved Proposition B on November 3rd, 2026. It adds a charter section requiring the city council to adopt protections governing data, facial recognition and surveillance technology. The section also requires transparent approval processes for those technologies and a responsible artificial intelligence framework. Community Impact's results page shows 18,681 votes for it and 5,916 against. Those are the published election night returns and the city's canvass has not been read for this record. The 2026 Charter Review Commission wrote the section and the council ordered the election on August 11th, 2026. A charter section outlives the council that writes it, which an ordinary policy does not. The council still has to write the protections."
x["status"]="decided"
x["key_dates"].append({"date":"2026-11-03","kind":"passed","note":"Voters approve Proposition B, per published returns"})
x["public_access"]={"room":"contact_only","how":"The vote is over. The council must now write the protections the section requires, and residents can ask the city when that work will come to a public meeting.","url":u,"closes":None}
x["notes_for_editor"]=x["notes_for_editor"].split(" The ordinance submits the measures")[0]+" The proposition letter and wording now come from Community Impact's voter guide. The canvass was not read."
note("tx-2026-0075","The outcome is now on the record. Voters approved the artificial intelligence section as Proposition B on November 3rd, 2026. The council has yet to publish the protections it calls for."); stamp("tx-2026-0075")
# Dallas
x=I["tx-2026-0116"]; u="https://www.fox4news.com/news/dallas-police-department-extends-partnership-flock-camera"; tt="FOX 4 Dallas, Dallas Police Department extends partnership with Flock camera company"
claim(x,"Dallas police and Flock Safety agreed to keep 320 cameras running for another 90 days.","The Dallas Police Department and Flock Safety agreed to keep 320 Flock cameras in the City of Dallas operational for the next 90 days.",u,tt,"journalism")
claim(x,"In September the city council kept its own contract, which covers 300 city-funded cameras.","In September, Dallas City Council opted to keep their $1.5 million contract with Flock, ensuring 300 city-funded Flock cameras will remain operational.",u,tt,"journalism")
claim(x,"The 320 cameras had been set to shut down at the end of 2026.","Those 320 Flock cameras were set to shut down at the end of 2026 after a previous September shutdown date was pushed back by DPD and Flock during a funding search.",u,tt,"journalism")
x["title"]="Dallas police keep 320 grant-funded Flock plate readers running for another 90 days while they look for money"
x["summary"]="The Dallas Police Department and Flock Safety agreed to keep 320 license plate reader cameras running for the next 90 days, FOX 4 reported on December 22nd, 2026. State grants had paid for those cameras and they were set to shut down at the end of 2026. The department and the company say they are still looking for other funding. In September the Dallas City Council kept a separate $1.5 million contract that covers 300 cameras paid for by the city. The council's Public Safety Committee had put a briefing on the program on its September 8th, 2026 agenda, with the chief of police listed as a presenter."
x["status"]="pending"
x["key_dates"].append({"date":"2026-12-22","kind":"decided","note":"FOX 4 reports the police and Flock agreed to a 90 day extension"})
x["public_access"]["how"]="The committee briefing has passed. The Public Safety Committee meets in open session at Dallas City Hall and publishes its agendas in advance through the city's legislative portal. A resident can watch there for a funding item on the plate reader program."
x["public_access"]["room"]="contact_only"
note("tx-2026-0116","Dallas police and Flock agreed to keep the 320 grant-funded cameras running for another 90 days. The money for them after that is still being sought."); stamp("tx-2026-0116")
# Starbase
x=I["tx-2026-0246"]; u="https://cdn.prod.website-files.com/67fcab04e05680343de9ea4e/6b1a07d39fbc16232809e801_6b19caf9f4c4a7acc8b0e94b_Press%2520Release%2520-%2520SpaceX%2520Agreements%2520and%2520Intent%2520to%2520Eliminate%2520Property%2520Taxes%2520(12.09.26).pdf"; tt="City of Starbase, press release on the SpaceX agreements, December 9th, 2026"
claim(x,"Starbase says its commission approved both agreements.","On Wednesday the Starbase City Commission approved a property tax abatement agreement and a related economic development agreement with Space Exploration Technologies Corp. (SpaceX).",u,tt,"primary_official")
claim(x,"The tax abatement commits SpaceX to a minimum investment and job count by the end of 2030.","SpaceX has committed to invest at least $5 billion and create at least 100 full-time jobs by December 31, 2030, with hiring preference for Cameron County residents.",u,tt,"primary_official")
claim(x,"The commission also declared an intent to end the city's property taxes.","non-binding resolution declaring its intent to eliminate the City’s property taxes in fiscal year 2027.",u,tt,"primary_official")
claim(x,"The agreements schedule payments from SpaceX to the city through 2051.","The agreements provide for 26 scheduled payments to the City, totaling over $556 million through 2051.",u,tt,"primary_official")
x["title"]="Starbase approves a tax abatement for SpaceX's $24 billion gas-fired power plant and super-compute facility beside Brownsville"
s=x["summary"]; i=s.index("The site is an approximately")
x["summary"]="The Starbase City Commission approved a property tax abatement and a related economic development agreement with SpaceX on December 9th, 2026. The agreements cover a gas-fired power plant and super-compute facility. The city puts the capital investment for the initial phases at about $24 billion. SpaceX committed to invest at least $5 billion and create at least 100 full-time jobs by December 31st, 2030. The city says the agreements provide for 26 scheduled payments to it, totaling over $556 million through 2051. The commission also adopted a non-binding resolution on ending the city's property taxes in fiscal year 2027. "+s[i:]
x["status"]="decided"
x["key_dates"].append({"date":"2026-12-09","kind":"decided","note":"Starbase City Commission approves both agreements"})
x["public_access"]={"room":"contact_only","how":"The commission has voted. The city posts its notices and releases on its own site, where any amendment to the agreements would be noticed.","url":u,"closes":None}
note("tx-2026-0246","Starbase approved both SpaceX agreements at its December 9th, 2026 meeting. The record now carries the commitments the city says SpaceX made in return."); stamp("tx-2026-0246")
# San Antonio 0220
x=I["tx-2026-0220"]; r=I["tx-2026-0238"]; c4=r["claims"][3]
claim(x,"Texas Public Radio reports the council approved the new policy 9 to 2.",c4["verbatim_quote"],c4["source_url"],c4["source_title"],"journalism")
x["title"]="San Antonio took two data center zoning proposals to a public hearing and the council approved a new policy on October 29th"
x["summary"]=x["summary"].replace("The city says the proposals come before the Zoning Commission at a public hearing on October 20th, 2026. They go to a final City Council vote on October 29th, 2026. Residents can sign up to comment at both meetings.","The Zoning Commission hearing was set for October 20th, 2026. The council approved the new policy on October 29th, 2026 in a 9 to 2 vote, Texas Public Radio reports.").replace("who asked for the review, says every new","who asked for the review, said every new")
x["status"]="decided"; x["key_dates"].append({"date":"2026-10-29","kind":"decided","note":"City Council approves the new policy"})
x["public_access"]={"room":"contact_only","how":"The council has voted. New data centers now go to the council one at a time, so the next public step is the hearing on a specific application.","url":"https://www.sa.gov/Directory/Departments/DSD/Boards-Commissions/Public-Input","closes":None}
note("tx-2026-0220","This decision is closed. The council approved the policy on October 29th, 2026 and every new data center now needs its approval.")
# TSMC
x=I["tx-2026-0261"]; u="https://www.sec.gov/Archives/edgar/data/0001046179/000104617926000878/a20261217.htm"; tt="TSMC, Form 6-K furnished to the SEC, December 17th, 2026"
claim(x,"TSMC announced on December 17th, 2026 that it plans to build and operate a fab in Brazos County.","today announced its investment plan to build and operate an advanced semiconductor fab in Brazos County, Texas",u,tt,"primary_corporate")
claim(x,"TSMC estimates the project's total capital spending at about US$22.6 billion.","TSMC’s total capital expenditure on this project is estimated to reach approximately US$22.6 billion.",u,tt,"primary_corporate")
claim(x,"TSMC says it has started buying land in the county.","TSMC has initiated land purchases in Brazos County",u,tt,"primary_corporate")
x["summary"]=x["summary"].replace("The applicant says it is still weighing Brazos County against Arizona.","The application said the company was still weighing Brazos County against Arizona. On December 17th, 2026 TSMC told the SEC it plans to build and operate the fab in Brazos County, at an estimated cost of about US$22.6 billion, and that it has begun buying land there.").replace("Manufacturing Dive reports the College Station ISD board will hold a public meeting on December 10th. The board has not acted and no limitation agreement is signed.","Manufacturing Dive reported a College Station ISD board public meeting set for December 10th. Its outcome is not confirmed on this record.")
x["key_dates"].append({"date":"2026-12-17","kind":"filed","note":"TSMC announces the Brazos County fab in a Form 6-K"})
note("tx-2026-0261","TSMC has now said publicly that it plans to build the fab in Brazos County. The school board's action on the tax limit is not confirmed here.")
# reworded auto notes
N={
"0002":"The utility commission's large load demand management rule is still an open project. No new comment window has been set.",
"0008":"The conflicting versions of the state's artificial intelligence chapter all still stand in the code.",
"0009":"The sandbox statute still reads as it did, and the state has not named a first participant on this record.",
"0024":"The commission's open meeting calendar still publishes as a live feed.",
"0025":"The posting requirement is unchanged in the statute.",
"0026":"The comment window closed on August 17th. The Temple code change has no recorded outcome here.",
"0037":"Laredo's decision against a moratorium still stands. Some published accounts could not be reread.",
"0057":"No new date has been set for the Carson County public meeting on the Fermi permit.",
"0058":"No new date has been set for the San Antonio hearing that the state canceled.",
"0062":"Fort Worth's moratorium schedule has not changed. The next public hearing is still ahead and no pause is in force.",
"0064":"The state's preliminary decision on the Crusoe permit still stands and no final action is posted.",
"0068":"The Reeves County emergency district has recorded no vote on the item.",
"0077":"The comment window closed on August 25th. The hearing's subject carries into the next session with no bill cited here.",
"0078":"The interim hearing on data centers has been held and the committee has published no recommendation on this record.",
"0079":"The interim hearing on artificial intelligence in health has been held and no recommendation is recorded here.",
"0092":"The federal award still stands as announced.",
"0094":"The regents' item on the Galveston platform is unchanged.",
"0096":"Both sittings of the Senate water hearing have been held and no recommendation is recorded here.",
"0089":"The House efficiency committee's charge is unchanged and no report is recorded here.",
"0106":"The Austin resolution on data center standards reads as it did.",
"0107":"The comment window closed on September 17th. The commission has not posted a result of its review.",
"0109":"The Senate hearing's date has passed and no recommendation is recorded here.",
"0114":"The grid operator's question about cooling loads is still open.",
"0115":"The Austin land code resolution reads as it did. One published account could not be reread.",
"0118":"The comment window closed on October 20th. The commodities regulator has not published a next step on this record.",
"0136":"The federal defect evaluation is still open with no finding posted.",
"0138":"Lubbock's moratorium procedure is unchanged on the pages that could be reread.",
"0139":"The October workshop's date has passed and no final rule is recorded here.",
"0126":"The date of the Senate hearing on data center water use has passed and no recommendation is recorded here.",
"0140":"The federal audit of the Tesla certification is still open.",
"0143":"The grid operator's Batch Zero process page still describes the same steps.",
"0144":"The comment window closed on October 9th. The energy department has not published a next step on this record.",
"0145":"The comment window closed on November 9th. The survey office has not published its decision on this record.",
"0160":"The Houston physician group's plan reads as it did.",
"0169":"The Hays County request is unchanged on the pages that could be reread, and no purchase is confirmed.",
"0172":"The grid operator's answers to the water board stand as filed.",
"0177":"The Richardson district's legislative request reads as it did.",
"0186":"The comment window closed on October 11th. The aviation agency's final decision is not confirmed here.",
"0189":"The comment window closed on November 17th. The court has not entered a final judgment on this record.",
"0212":"The college's draft policy reads as it did and no adoption is recorded.",
"0219":"The commission's suit against the attorney general is still pending.",
"0232":"Round Rock's position on drone delivery hubs is unchanged.",
"0233":"The planned data center beside the wind farm has no new filing on this record.",
"0239":"Aurora's stated plan for driverless trucks is unchanged.",
"0255":"The comment window closed on December 20th. The comptroller has not adopted the rule on this record.",
"0262":"The grid operator's plan to publish the answers only with permission is unchanged.",
"0280":"The comptroller's recommendation still stands and the school district's vote is not confirmed here.",
"0283":"The state registration for Project Kati II is unchanged.",
"0293":"The transmission line application is still before the commission.",
"0295":"The CyrusOne registration is unchanged.","0296":"The Amazon registrations are unchanged.",
"0299":"The Coryell County resolution is still tabled.","0301":"The Freestone County registration is unchanged.",
"0302":"The Project Hyper registrations are unchanged.",
"0314":"The board's vote on the land sale is not confirmed.",
"0405":"The comment window is still open, closing January 19th.",
"0407":"The Commerce Department is still taking comments, closing January 19th.",
"0408":"The comment window closed on December 18th. The survey questions await a federal decision.",
"0411":"The Conroe ordinance is still a proposal.",
"0412":"The survey proposal is still open for comment, closing January 26th.",
"0419":"The court's rule still stands as adopted."}
for k,t in N.items(): note("tx-2026-"+k,t)
# read by hand tonight and confirmed on the source
C={"0159":"The grid operator's draft limit on how fast AI training loads can swing is still a draft.",
"0409":"The voltage ride-through findings still read as published and the affected loads still wait on their fixes.",
"0015":"The reactor licensing comment window is still closed and no final rule is recorded here.",
"0063":"The four air permit applications are still posted with no final action recorded here.",
"0406":"The standard interconnection contract is still a staff proposal. The commission has not adopted it on this record.",
"0428":"The deepfake forensics request is still open for comment, closing February 16th.",
"0069":"The executed agreement is still posted and unchanged.","0223":"The published findings read as they did.",
"0033":"El Paso's framework still stands as adopted.","0039":"The scholarship award still stands as announced.",
"0054":"The consulting contract is still listed in the purchasing catalog.","0056":"The water board's denial still stands.",
"0269":"The company's Jack County page still describes the request as under review. The county's decision is not confirmed.",
"0016":"The survey notice reads as it did and its comment window is still closed.",
"0072":"The grid operator's audit report still reads as quoted. The commission's next step on it is not recorded here."}
for k,t in C.items(): note("tx-2026-"+k,t); stamp("tx-2026-"+k)
U={"0053":"Whether Houston's school board adopted the artificial intelligence policy is still unconfirmed.",
"0042":"Young County's next step on the Project Saltworks application is still unconfirmed.",
"0170":"Whether Hays County adopted a policy on AI in surveillance is still unconfirmed.",
"0225":"Two published accounts of the machining cell still read as they did. The company's own page could not be confirmed."}
for k,t in U.items(): note("tx-2026-"+k,t,False)
json.dump(doc,open(P,"w"),ensure_ascii=False,indent=1); open(P,"a").write("\n")
