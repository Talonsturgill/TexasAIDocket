import json
D='2026-12-29'; P='ledger/docket.json'
raw=open(P,encoding='utf-8').read(); d=json.loads(raw); I=d['items']; by={i['id'][-4:]:i for i in I}
N='''0002|The commission's rule on managing large load demand is still an open project, and no new comment window was found.
0008|The code still carries its competing versions of the artificial intelligence chapter.
0009|The sandbox law is unchanged. No first participant has been named that could be found.
0024|The commission is still publishing its meeting calendar as a live feed.
0025|The duty to post a notice of AI systems still reads the same in the statute.
0026|The Temple code change still has no confirmed outcome. Its comment window closed on August 17th.
0037|Laredo has not reversed its decision against a moratorium on the pages that could be reread. Some published accounts could not be opened.
0057|The canceled Carson County meeting on the Fermi permit has not been given a new date.
0058|The canceled San Antonio hearing has not been given a new date.
0062|Fort Worth's moratorium timetable reads as it did. One published account could not be reread.
0064|The Crusoe permit is still at the preliminary decision stage.
0068|No vote by the Reeves County emergency district could be found.
0077|No recommendation from the driverless vehicle hearing could be found. The comment window closed on August 25th.
0078|No recommendation from the House data center hearing could be found. One published account could not be reread.
0079|No recommendation from the House health hearing could be found. One published account could not be reread.
0092|The National Science Foundation still lists both awards, to UT San Antonio and to Texas A&M.
0094|The regents' item on the Galveston platform still reads as quoted.
0096|The Senate water committee has published no recommendation that could be found.
0089|The House efficiency committee has published no report that could be found.
0106|Austin's resolution on data center standards still reads as quoted, with no later vote confirmed.
0107|No result of the offer cap review could be found. The comment window closed on September 17th.
0109|The Senate workforce committee has published no recommendation that could be found.
0114|The grid operator's cooling equipment question has no posted resolution.
0115|Austin's land code resolution still reads as quoted. One published account could not be reread.
0116|The Dallas camera extension still reads as quoted, and no longer term funding is confirmed. One published account could not be reread.
0118|The commodities regulator has no next step that could be found. The comment window closed on October 20th.
0136|The federal defect evaluation still has no posted finding.
0138|Lubbock's moratorium procedure still reads as quoted. Some published accounts could not be reread.
0139|No final curtailment rule could be found after the grid operator's workshop.
0126|No recommendation from the Senate cooling water hearing could be found. One published account could not be reread.
0140|The federal audit of the Cybercab certification has no posted outcome.
0143|The Batch Zero process page still describes the questionnaire step as quoted.
0144|The energy department has no next step that could be found. The comment window closed on October 9th.
0145|No decision on the household internet survey could be found. The comment window closed on November 9th.
0160|The Houston physician group's documentation plan still reads as quoted.
0169|No purchase of the Hays County minutes software is confirmed. Some published accounts could not be reread.
0172|The grid operator's answers to the water board still read as filed.
0177|Richardson's legislative request still puts classroom guidance first.
0186|The aviation agency's decision on Zipline is still not confirmed. The comment window closed on October 11th, and some published accounts could not be reread.
0189|No final judgment in the Frisco case could be found. The comment window closed on November 17th.
0212|The college's AI policy is still a draft on the page that carries it.
0219|No ruling in the utility commission's suit could be found.
0232|Round Rock's zoning position on drone hubs still reads as quoted.
0233|No new filing on the data center beside the Briscoe wind farm could be found.
0239|Aurora's shareholder statement on customer site deliveries still reads as quoted.
0255|The comptroller's rule is still a proposal. The comment window closed on December 20th.
0261|The school board's action on the TSMC tax limit is still not confirmed. One published account could not be reread.
0262|The grid operator still plans to publish a developer's answers only with permission.
0280|The school district's vote on the Blue Energy tax limit is still not confirmed.
0283|The Project Kati II registration still reads as filed. One published account could not be reread.
0293|The Big Hill to Sand Lake line is still before the commission. One published account could not be reread.
0295|The CyrusOne tenant registration still reads as filed.
0296|The Amazon registrations near Floydada still read as filed.
0299|The Coryell County resolution has not been taken back up on any page that could be found.
0301|The Freestone County building registration still reads as filed.
0302|Both Project Hyper registrations still read as filed.
0405|Comments on the federal conference's proposal are still being taken, closing January 19th.
0407|Comments on the chip rental license rules are still being taken, closing January 19th.
0408|No federal decision on the survey questions could be found. The comment window closed on December 18th.
0411|The Conroe surveillance ordinance has not been adopted on any page that could be found.
0412|Comments on the data center survey are still being taken, closing January 26th.
0419|The court's order still reads as signed, and the citation duty starts with the new year.
0443|Comments on the driverless guidance are still being taken, closing July 31st.
0444|Comments on the driver readiness study are still being taken, closing January 25th.
0015|No final reactor licensing rule could be found. The comment window is closed.
0016|The time use survey notice still reads as quoted, and its comment window is closed.
0063|All of the listed air permit applications are still posted, with no final action found.
0159|The limit on fast swings in AI training loads is still a draft.
0269|The company's page still says Jack County is reviewing the request. No county decision is confirmed.
0406|The commission has not adopted the standard contract, which is still a staff proposal.
0428|The deepfake forensics request is still taking comments, closing February 16th.
0409|The voltage test findings still read as published.
0072|The grid operator's audit report still reads as quoted. No next step from the commission could be found.
0112|The approval of the Somervell County line still stands in the commission's filings. The utility's page was not reread.
0203|Taylor's project page still lists the water, noise and setback terms as quoted. The city's earlier notice is no longer posted.'''
for l in N.splitlines():
    k,t=l.split('|'); i=by[k]; h=i['history']
    cur=[x for x in h if x['date']==D and x.get('checked')]
    if cur: cur[0]['note']=t
    else: h.append({'date':D,'note':t,'checked':True})
    i['last_verified']=D
left=[i['id'] for i in I for x in i['history'] if x['date']==D and x.get('checked') and x['note'].startswith('Checked and')]
print('left',left)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=json.loads('1') if raw.startswith('{\n "') else 2)
new=open(P).read(); 
if raw.endswith('\n') and not new.endswith('\n'): open(P,'a').write('\n')
