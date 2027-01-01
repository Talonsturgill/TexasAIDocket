import json,re,html
S='out/2026-12-31/tmp/src/'
def load(p): return open(S+p,errors='replace').read()
TR='https://www.texastribune.org/2026/12/31/granbury-city-council-mayor-resignations-recall-data-center/'
TJ='https://www.texastribune.org/2026/06/02/texas-data-centers-hood-county-local-control-rural-water-power/'
SD='https://signaldata.org/tx/data-centers/projects/project-patriot-granbury/'
ND='https://nearbydatacenters.org/projects/tx-granbury-bilateral-project-patriot/'
PO='https://interchange.puc.texas.gov/Documents/58000_89_1711275.PDF'
KW='https://kwhbill.com/texas-tariff-watch/alert-004-project-58000-12cp-large-load/'
EP='https://electricityplans.com/texas-4cp-to-12cp/'
CL='https://datacenters.cutrerlabs.com/reports/puct-open-meeting-2026-12-17/'
ML='https://mlq.ai/news/texas-makes-data-centers-pay-for-85-of-reserved-grid-capacity-for-15-years/'
RG='https://www.sos.texas.gov/sites/default/files/register/issue-0d9df0f1-2027-01-01/html/January12027/Adopted%20Rules/16.ECONOMIC%20REGULATION.html'
TD='https://www.tdlr.texas.gov/bhv/bhv.htm'
CD='https://www.cdc.gov/autism/treatment/index.html'
F={TR:'gran.html',TJ:'texas-data-centers-hood-county-local-control-rural-water-pow_7039b748.txt',SD:'project-patriot-granbury_3d9ac60f.txt',ND:'tx-granbury-bilateral-project-patriot_18bda544.txt',PO:'58000_89_1711275_ffaaca0d.txt',KW:'alert-004-project-58000-12cp-large-load_a6360418.txt',EP:'texas-4cp-to-12cp_159d2519.txt',CL:'puct-open-meeting-2026-12-17_e36562b8.txt',ML:'texas-makes-data-centers-pay-for-85-of-reserved-grid-capacit_6c711c34.txt',RG:'reg16.txt',TD:'bhv_d5c3ea57.txt',CD:'index_fd9897a1.txt'}
n=lambda t:re.sub(r'\s+',' ',html.unescape(re.sub(r'</?[a-z][^>]*>','',t))).replace('’',"'").replace('“','"').replace('”','"')
P={
1:dict(stakes=['local_fight','land_water'],who="Granbury voters in Hood County, who petitioned to recall their mayor and council members over a data center campus and may now fill three seats at a May election.",source_date='2026-12-31',claims=[
("Granbury's mayor and two council members are expected to resign ahead of a scheduled recall election.",TR,"Granbury’s mayor and two city council members are expected to resign ahead of a scheduled recall election after they approved a proposed data center development."),
("Mayor Jim Jarratt, Mayor Pro Tem Bruce Wadley and Council Member Zeb Ullom are set to ask the council to accept their resignations on January 5th. It has not happened yet.",TR,"are scheduled to ask the council to accept their resignations during its Jan. 5 meeting, according to the meeting agenda."),
("In September the mayor said he would serve his whole term.",TR,"“I intend to serve my entire term. I will not resign.”"),
("Residents submitted the recall petitions in July over the city's handling of Project Patriot, a proposed data center campus.",TR,"Residents submitted petitions to initiate the recall in July."),
("The city secretary certified the petitions on September 8th after residents filed an emergency motion.",TR,"the city secretary certified them Sept. 8 following an emergency motion filed by residents."),
("Jarratt, Wadley and then Council Member Gary Overdier sued the city and alleged the petitions were fraudulent.",TR,"subsequently sued the city, alleging the petitions were fraudulent."),
("A Hood County district judge ruled the petitions valid and ordered recall elections for the three in May 2027.",TR,"A Hood County district judge later ruled the petitions were valid and ordered recall elections for Jarratt, Wadley and Ullom to take place in May 2027."),
("Overdier lost in November to Janet Logsdon, who took part in the recall effort.",TR,"was defeated in the November election by Janet Logsdon, who participated in the recall effort."),
("The council will consider ordering special elections for May 1st, 2027 to fill the vacancies.",TR,"the council will consider accepting the three resignations and ordering special elections to fill the vacancies on May 1, 2027."),
("The city charter bars an official removed by recall from running for that vacancy. It does not expressly say the same about one who resigns.",TR,"The provision does not expressly impose the same restriction on an official who resigns."),
("The charter alone does not appear to stop the three from running again for the seats they leave.",TR,"the charter alone does not appear to prevent the three officials from seeking election to fill vacancies created by their resignations."),
("Jacob Herbold of Granbury Grassroots asked whether the resignations are a way around the recall.",TR,"Are they really resigning, or is this maybe a way to avoid the recall that the district judge ordered them to call?"),
("The meeting is January 5th at 6 p.m. at Granbury City Hall.",TR,"The Jan. 5 meeting is scheduled for 6 p.m. at Granbury City Hall."),
("KERA News reached out to all three officials and had no response in the story.",TR,"KERA News reached out to Jarratt, Wadley and Ullom and will update this story with any response."),
("On April 7th, 2026 Granbury rezoned a 2,084 acre tract to industrial.",SD,"Granbury adopted an ordinance rezoning a 2,084-acre tract from interim holding to industrial."),
("The site is the former Knox Ranch, south of U.S. 377 along Meadow Wood Road.",ND,"on about 2,000 acres of former ranch land along Meadow Wood Road, south of U.S. 377."),
("Project Patriot was pitched to Hood County in July 2025 as a large capital investment with 60 permanent jobs and was never called a data center at that meeting.",TJ,"that came with the creation of 60 “high-wage permanent” jobs."),
("A Granbury economic development official told commissioners a nondisclosure agreement kept her from answering questions about the company.",TJ,"told commissioners that she was under a nondisclosure agreement and could not answer their questions about the company."),
],cut=["The number of petition signatures: search results and trackers give 1,300 and 1,450, no readable primary.","Who the data center tenant is and how much water it will use: no source answers it.","The 1,200 megawatt figure: one tracker gives it and another says no megawatt figure was found.","Any statement that the three have resigned: they are scheduled to ask on January 5th.","The January 5th agenda itself was not read, since granbury.org disallows the fetch. The agenda facts are the Tribune's and KERA's reading of it.","KERA's own pages and the Fort Worth Report refused the fetch and are not sources."]),
2:dict(stakes=['money','power'],who="Texas households and small businesses on the ERCOT grid, who pay for transmission lines through their power bills alongside the data centers those lines are built to serve.",source_date='2026-12-30',claims=[
("On December 17th, 2026 the Public Utility Commission of Texas filed its order adopting new transmission cost rules.",PO,"The Public Utility Commission of Texas (commission) adopts amendments to 16 Texas Administrative Code (TAC) §25.192 and §25.193 and adopts new 16 TAC §25.252"),
("The rule takes effect January 6th, 2027.",KW,"The rule's effective date is January 6, 2027"),
("New and expanding loads of 75 megawatts or more face a minimum transmission bill of 85% of contracted peak for 15 years.",EP,"New/expanding loads ≥ 75 MW face an 85% contracted peak minimum for 15 years"),
("A worked example from the source. A data center that asks for 100 megawatts pays for 85 megawatts of transmission each month even if it uses none.",EP,"the data center must pay for 85 MW of electricity transmission each month, even if they use 0."),
("The customer must make 180 consecutive payments over the first 15 years.",KW,"the customer must complete 180 consecutive payments over the first 15 years"),
("Leaving early triggers a fee equal to what is left of the 180 payments.",KW,"triggers a fee equal to the remaining balance of the 180 payments, due within 90 days"),
("Billing starts when the lines or upgrades are energized whether or not the data center is running.",PO,"irrespective of whether the large load customer has energized, is capable of energizing, or is fully using available capacity"),
("The commission says the 15 year minimum protects other ratepayers from stranded infrastructure costs.",PO,"to protect other ratepayers from stranded infrastructure costs."),
("Under the old method a customer could avoid transmission costs altogether by cutting its demand during four peaks.",PO,"it is possible for an entity to avoid transmission costs altogether if the entity manages to cut its demand during the 4CP."),
("The old method counted one peak in each of June, July, August and September. The new one counts one in every month.",EP,"12 intervals total (1 in every calendar month, Oct.–Sept.)"),
("When large users cut their share, families and small businesses paid the rest.",EP,"Other customers, like families and small businesses, paid the rest."),
("Staff had recommended 100%. The commission approved 85%.",CL,"at 85% of contracted peak demand for 15 years, below staff's 100%"),
("Staff's version also ran 20 years.",KW,"which proposed 100% of contracted peak for 240 payments over 20 years."),
("Large customers' bills reflect the new method from January 1st, 2028.",EP,"January 1, 2028: Large commercial customer bills reflect the updated 12CP for their facility."),
("The chairman said he planned to reopen the rule in the first quarter of 2027 for a few issues.",CL,"The chairman said he planned to reopen the rule in the first quarter of 2027 for a few issues, including co-location and the move from 4CP to 12CP"),
("The commission says the minimum bill is there so large customers pay for the transmission built to serve them. It confirms the 85% basis.",PO,"The purpose of the LLMBD is to ensure that large load customers pay for the transmission facilities that are necessary to serve them"),
("The rule carries out Section 6 of Senate Bill 6.",PO,"amendments implement Section 6 of Senate Bill (SB) 6"),
],cut=["Any dollar saving on a household bill: no source read today gives one. Say the saving is not stated.","That household bills will fall: one source says only that some consumer advocates expect small customers' costs to fall.","That the minimum covers data centers already running: the sources describe new and expanded interconnections.","That data centers pay for 85% of their electricity: the minimum is on transmission charges, not on energy.","The Gleeson quote on striking a balance: read only second hand, and the NBC 5 page refuses the fetch.","The rule text past page 99 of the 207 page order: the copy the commission's site served ends there, so the 180 payment and termination terms and the effective date rest on the secondary sources cited."]),
3:dict(stakes=['jobs'],who="Texas families whose children or relatives see a licensed behavior analyst, and the Texas analysts who must get written consent before AI touches a client's data.",source_date='2027-01-01',claims=[
("The adopted rules were published in the January 1st, 2027 Texas Register and take effect January 15th, 2027.",RG,"Effective date: January 15, 2027"),
("The Texas Commission of Licensing and Regulation adopted them on December 8th, 2026.",RG,"At its meeting on December 8, 2026, the Commission adopted the proposed rules with changes to §121.75"),
("A behavior analyst must get a client's written consent before using the client's confidential or personal data for listed purposes.",RG,"obtain written consent from a client to use the client's confidential or personal data and/or information for any of the following purposes:"),
("The listed purposes include using AI for treatment design, assessment and reports that directly affect treatment.",RG,"using AI for client treatment design, assessment, treatment implementation, report generation directly impacting client treatment and assessment"),
("Training an AI on a client's data also needs written consent.",RG,"providing the client's confidential or personal data for the purpose of training AI; or"),
("AI can't be the only basis for treatment design, assessment, reports or evaluations.",RG,"prohibits license holders from using AI as the sole basis for treatment design, assessment, implementation, reports, or evaluations."),
("The analyst must personally review anything AI made or helped make for treatment.",RG,"requires license holders to personally review any AI-generated or AI-assisted treatment materials."),
("If AI suggests a restrictive or punishment based procedure the analyst must make sure less intrusive methods are not viable and write down why.",RG,"requires that any restrictive or punishment-based procedures suggested by AI require the license holder to ensure that less intrusive methods are not viable"),
("The analyst must explain the evidence behind an AI driven treatment change in clear language.",RG,"to explain the evidence behind any AI-driven changes to a client's treatment plan to their client in clear, understandable language"),
("One commenter asked for a general notice in place of individual consent and said AI is now in virtually all software.",RG,"AI services are incorporated into virtually all software platforms now"),
("The department refused and called consent an ethical mandate.",RG,"obtaining client consent for the use of AI is an ethical mandate for all licensees"),
("The department said a general disclosure would weaken a client's control of their own health information.",RG,"to require only a general disclosure about the use of AI would weaken client's right to control access to and use of their personal PHI."),
("A Texas behavior analysts' group supported the AI rules.",RG,"TxABA PPG expressed support of the new AI provisions in Subchapter H."),
("The state says behavior analysts also train parents and teachers on support plans.",TD,"They also train parents, teachers, and other professionals on how to implement support plans for challenging behavior."),
("Applied behavior analysis is a notable behavioral treatment for people with autism.",CD,"A notable behavioral treatment for people with ASD is called applied behavior analysis (ABA)"),
],cut=["How many Texans see a behavior analyst and how many analysts are licensed: not read in a source today.","That AI has harmed a client: no source says so.","That the rule covers every therapist or doctor: it covers behavior analyst license holders only.","That the rule bans AI: it allows AI with consent and personal review.","The penalty for breaking the AI rules: not read in a source today."]),
}
for k,p in P.items():
  cl=[]
  for i,(c,u,q) in enumerate(p['claims'],1):
    t=n(load(F[u])).replace('ofwhether','of whether').replace('12 coincidentpeak','12 coincident peak')
    if n(q) not in t: print('QUOTE MISS',k,i,q[:90])
    cl.append(dict(id=f'c{i}',claim=c,source=u,quote=q))
  json.dump(dict(edition_id=f'velocity-2027-01-01-{k}',take='',story=dict(stakes=p['stakes'],who=p['who'],source_date=p['source_date']),claims=cl,cut=p['cut']),open(f'out/velocity/2027-01-01/{k}/claims.json','w'),indent=1,ensure_ascii=False)
