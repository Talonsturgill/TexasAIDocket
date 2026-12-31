import json,re,html,sys
S='out/2026-12-30/tmp/src/'
def txt(f):
    s=open(S+f,encoding='utf8',errors='replace').read()
    s=re.sub(r'(?is)<(script|style).*?</\1>',' ',s); s=html.unescape(re.sub(r'<[^>]+>',' ',s))
    return re.sub(r'\s+',' ',s)
T={}
def c(f,url,title,typ,text,q):
    T.setdefault(f,txt(f)); 
    q=re.sub(r'\s+',' ',q)
    if q not in T[f]:
        a=lambda s:s.replace('’',"'").replace('“','"').replace('”','"')
        i=a(T[f]).find(a(q))
        if i<0: print('MISSING',f,q[:80]); return None
        q=T[f][i:i+len(q)]
    return dict(text=text,verbatim_quote=q,source_url=url,source_title=title,source_type=typ,fetched='2026-12-30')
D='2026-12-30'
KW=('kwtx.html','https://kwtx.com/2026/12/29/hubbard-residents-raise-concerns-over-data-center-permit','KWTX, Hubbard residents raise concerns over data center permit','journalism')
RL=('rel.html','https://www.tceq.texas.gov/news/releases/tceq-announces-full-restoration-of-external-applications-following-cyber-incident','TCEQ, Full Restoration of External Applications Following Cyber Incident','primary_official')
IO=('io.html','https://www.tceq.texas.gov/agency/cyber-incident',"TCEQ, Update on TCEQ's Cyber Incident",'primary_official')
NR=('nrg.html','https://www.sec.gov/Archives/edgar/data/1013871/000110465926141492/tm2632852d1_ex99-1.htm','NRG Energy release filed with the SEC, Exhibit 99.1','primary_corporate')
TE=('te.html','https://corporate.totalenergies.us/news/totalenergies-and-honeywell-pilot-ai-assisted-control-room-accelerated-shift-industrial','TotalEnergies USA, AI-Assisted Control Room pilot','primary_corporate')
CG=('total.html','https://www.controlglobal.com/show-coverage/honeywell-users-group/article/55383668/honeywell-ai-pilot-aids-coker-unit-operations-at-totalenergies-refinery','Control Global, Honeywell AI pilot aids coker unit operations','journalism')
TH=('thrips.html','https://agrilifetoday.tamu.edu/2026/12/21/texas-am-agrilife-receives-1-5-million-to-fight-invasive-thrips/','AgriLife Today, $1.5 million to fight invasive thrips','primary_official')
GT=('laredo.html','https://www.govtech.com/public-safety/laredo-texas-approves-39m-pact-to-modernize-police-tech','Laredo Morning Times via Government Technology, Laredo Axon agreement','journalism')
SB=('sbg.html','https://news4sanantonio.com/news/local/laredo-city-council-approves-nearly-39m-axon-deal-for-police-tech-upgrades','News 4 San Antonio, Laredo City Council approves Axon deal','journalism')
MQ=('mq.html','https://www.edweek.org/teaching-learning/how-ai-tools-halved-this-districts-iep-prep-time/2026/10',"Education Week, How AI Tools Halved This District's IEP Prep Time",'journalism')
CB=('cb.html','https://communityimpact.com/san-marcos-buda-kyle/government/residents-request-approval-of-gas-plant-to-power-cloudburst-data-center-in-new-braunfels-be-overturned/','Community Impact, residents ask TCEQ to overturn CloudBurst gas plant approval','journalism')
def g(cs,metro=None,erc=True,st=False): return dict(statewide=st,counties=cs,on_ercot=erc,metro=metro)
I=[]
I.append(dict(title="TCEQ takes comments until January 22nd on the air permit for Nexus Hubbard Power's data center gas plant",
 summary="Nexus Hubbard Power wants a state air quality permit for gas generation at 880 State Highway 171 in Hubbard, in Hill County, to run a data center. TCEQ held its public meeting at the Hubbard Civic Center on December 28th, 2026 and dozens of residents came. No decision was made that night. Written comments are open until January 22nd, 2027. That date is part of a statewide extension the agency made after a cyber incident took its public comment tools offline. After the window closes TCEQ says it will answer every comment in writing.",
 topic='land-water-and-permitting',decider=dict(name='Texas Commission on Environmental Quality',type='state-agency'),geography=g(['Hill']),status='pending',confidence='high',
 key_dates=[dict(date='2026-12-28',kind='hearing',note='TCEQ public meeting at the Hubbard Civic Center'),dict(date='2027-01-22',kind='comment_closes',note='extended close of the public comment period')],
 public_access=dict(room='open_comment',how="File a written comment through TCEQ's online comment page or by mail to the Office of the Chief Clerk before the window closes.",url='https://www.tceq.texas.gov/goto/comment',closes='2027-01-22'),
 claims=[c(*KW,"Nexus Hubbard Power is seeking an air quality permit from TCEQ for the site at 880 State Highway 171.","is now seeking an air quality permit from the Texas Commission on Environmental Quality"),
 c(*KW,"The comment period was extended to January 22nd, 2027.","The public comment period has now been extended until Jan. 22, 2027."),
 c(*KW,"No decision was made at the December 28th meeting.","While no decision was made at the hearing, it gave community members a chance to ask important questions"),
 c(*KW,"TCEQ will answer the comments in writing.","After the comment period ends, TCEQ says it will prepare a written response to all comments."),
 c(*RL,"TCEQ extended every comment period that was due to close between November 30th, 2026 and January 21st, 2027.","TCEQ is making a final comment extension for all public comment periods originally scheduled to close between Nov. 30, 2026, and Jan. 21, 2027."),
 c(*RL,"Why the agency extended them.","This extension will ensure that all comment periods have at least 30 days with full access to TCEQ’s public participation applications."),
 c(*IO,"Most of the agency's systems are back online.","Most TCEQ systems used to conduct business, file reports, submit comments, and apply for licenses and permits are now back online and available.")],
 history=[dict(date=D,note="Admitted on local reporting of the December 28th meeting and TCEQ's own December 23rd extension release. The permit file itself was not opened, so no emissions figure is carried.")]))
I.append(dict(title="NRG signs an unnamed AI hyperscaler and plans a 1.2 GW gas plant near Donie to power its data center",
 summary="NRG Energy said on December 30th, 2026 that it signed a long term power purchase agreement with a cloud and AI hyperscaler it doesn't name. The deal serves about one gigawatt of new data center load. NRG plans two combined cycle gas units totaling 1.2 gigawatts near Donie and says the extra 200 megawatts would be available to the ERCOT grid. It puts the generation project at about $3.2 billion with 30 permanent jobs. NRG says it and the customer expect to announce community details and events in January 2027. The release names no air permit and no local tax agreement.",
 topic='power-and-the-grid',decider=dict(name='NRG Energy, Inc.',type='company'),geography=g(['Freestone']),status='pending',confidence='high',
 key_dates=[dict(date='2026-12-30',kind='signed',note='NRG announces the signed power purchase agreement')],
 public_access=dict(room='contact_only',how="NRG says community details and events are expected in January 2027. Its filed release is the public account until then.",url=NR[1],closes=None),
 claims=[c(*NR,"NRG signed a power purchase agreement with an unnamed hyperscaler for about one gigawatt of data center load.","signed a long-term power purchase agreement (PPA) with a leading, investment-grade global cloud and AI hyperscaler to serve approximately one GW of new data center load"),
 c(*NR,"The plant is two combined cycle gas units near Donie.","NRG plans to develop, own and operate two combined-cycle natural gas units totaling 1.2 GW near Donie, Texas"),
 c(*NR,"What would reach the grid.","with the additional 200 MW available to support the ERCOT grid"),
 c(*NR,"The projected cost.","The total generation project is expected to be an approximately $3.2 billion investment in Texas"),
 c(*NR,"Construction and permanent jobs.","a total of 3,000 jobs over the course of three years, as well as 30 permanent jobs"),
 c(*NR,"Cooling.","The plant plans to use dry cooling technology, which uses up to 96% less water than traditional wet cooling."),
 c(*NR,"When the community hears more.","In January 2027, NRG and the customer expect to announce additional community details and upcoming community events.")],
 history=[dict(date=D,note="Admitted the day NRG announced it, on the release filed with the SEC. The release doesn't name the county. Donie sits in Freestone County.")]))
I.append(dict(title="TotalEnergies' Port Arthur refinery runs an AI pilot that warns coker operators before steam pressure drops",
 summary="Board operators on the delayed coking unit at the TotalEnergies refinery in Port Arthur are working with an AI assistant built with Honeywell. The pilot launched in October 2024. TotalEnergies says it forecast five potential events an average of 12 minutes ahead of an alarm. In June 2026 its process control engineer Thomas Klein told a Honeywell user meeting that the models saw steam pressure dips 10 to 18 minutes earlier than before and that operators had acted on at least two alerts. The refinery dropped the model that predicted drum levels. Klein said the tool is not plug and play and needs support.",
 topic='power-and-the-grid',decider=dict(name='TotalEnergies Port Arthur Platform',type='company'),geography=g(['Jefferson'],'Beaumont-Port Arthur, TX',False),status='decided',confidence='high',
 key_dates=[dict(date='2025-11-11',kind='decided',note='TotalEnergies and Honeywell announce the ongoing pilot')],
 public_access=dict(room='closed',how="A company decision with no public proceeding. The TotalEnergies release and the trade account of the engineer's talk are the public record of it.",url=TE[1],closes=None),
 claims=[c(*TE,"TotalEnergies announced the pilot at Port Arthur.","ongoing pilot of its AI-assisted Experion Operations Assistant at TotalEnergies’ Port Arthur Refinery in Texas"),
 c(*TE,"The pilot is on the delayed coking unit.","TotalEnergies has already implemented an initial pilot of Experion Operations Assistant at the Port Arthur site’s Delayed Coking Unit (DCU)."),
 c(*TE,"Preliminary results.","Preliminary results show the AI-assisted solution has successfully forecasted five potential events, helping to minimize downtime and reduce emissions from flaring."),
 c(*TE,"Average warning time in the first results.","The predictions were made an average of 12 minutes in advance of an alarm incident, enabling operators to quickly implement corrective actions before an event."),
 c(*CG,"When the pilot launched.","launching its pilot in October 2024"),
 c(*CG,"How much earlier the later models saw pressure dips.","able to predict pressure dips 10-18 minutes earlier than before"),
 c(*CG,"What a pressure dip can lead to.","Pressure dips caused by the disturbances, which lead to compressor trips, resulting in plant shutdowns, flaring and other disruptions"),
 c(*CG,"Operators have acted on alerts.","our operators have acted on at least two AI-based alerts since the model was implemented"),
 c(*CG,"The drum level model was not kept.","The drum-level prediction model achieved 75% prediction accuracy, but drum switching also depends on conditions beyond the model’s scope, so this use case wasn’t retained"),
 c(*CG,"The spalling model.","it achieved about 75% prediction accuracy with two-hour updates over a typical 28- to 30-day cycle"),
 c(*CG,"The alarm guidance tool's reach.","EADS was deployed on more than 300 coker tags, and subsequent alarm guidance was validated and approved by TotalEnergies subject matter experts."),
 c(*CG,"The engineer's caution.","it’s not plug-and-play and needs support"),
 c(*CG,"The engineer's advice.","Our advice is getting operators involved in with deploying AI from the beginning, so they succeed with it on their consoles.")],
 history=[dict(date=D,note="Admitted on the TotalEnergies release and a trade account of the engineer's June 2026 talk. The results are the companies' own. No outside test of them was found.")]))
I.append(dict(title="Texas A&M AgriLife in Dallas will build an AI phone app and a counting camera against an invasive thrips",
 summary="Two USDA funded projects led from the AgriLife center at Dallas take on the short-spined thrips, an insect about the size of a printed hyphen that scars and stunts peppers and ornamentals. The team first detected it in November 2025. One project will build a smartphone app with a clip-on lens and an AI identifier, with confirmed detections feeding a statewide map. The other will build an AI-assisted camera that counts the insects in greenhouses. Together they total almost $1.5 million. Both tools are still to be built and the release gives no accuracy figure.",
 topic='research-and-science',decider=dict(name='Texas A&M AgriLife Research',type='state-agency'),geography=g(['Dallas'],'Dallas-Fort Worth-Arlington, TX'),status='decided',confidence='high',
 key_dates=[dict(date='2026-12-21',kind='decided',note='AgriLife announces the two funded projects')],
 public_access=dict(room='contact_only',how="AgriLife's release names the project leads and the map where confirmed detections will appear.",url=TH[1],closes=None),
 claims=[c(*TH,"Two projects total almost $1.5 million.","leading two projects totaling almost $1.5 million to combat the short-spined thrips, a new invasive pest that threatens Texas vegetable and ornamental plant production"),
 c(*TH,"The app.","An artificial intelligence-enabled smartphone app with a clip-on lens will help users identify and report the pest."),
 c(*TH,"The camera.","Develop an AI-assisted camera system that automatically detects and counts short-spined thrips in greenhouses and high tunnels, reducing hand scouting."),
 c(*TH,"How big the insect is.","about the size and shape of a printed hyphen"),
 c(*TH,"Where confirmed detections go.","Confirmed detections will feed an interactive Texas map")],
 history=[dict(date=D,note="Admitted on AgriLife's own release. The grants fund work that has not been done yet.")]))
I.append(dict(title="Laredo City Council approves a 10 year Axon police contract worth $38,971,632.90 that includes AI report writing",
 summary="Laredo's council approved the agreement on December 15th, 2026. It runs from February 1st, 2027 through January 31st, 2037 and covers Tasers, drones, cameras and a new records system. The package adds Draft One and Form One, which the police chief said can help officers with reports using calls, scanned identification and body camera audio. He said officers will review what the AI assists with. About 10 people spoke, raising privacy, surveillance, AI and cost. Funding has to be approved each year.",
 topic='surveillance-and-policing',decider=dict(name='Laredo City Council',type='city'),geography=g(['Webb'],'Laredo, TX'),status='decided',confidence='high',
 key_dates=[dict(date='2026-12-15',kind='decided',note='council approves the agreement'),dict(date='2027-02-01',kind='effective',note='the agreement begins')],
 public_access=dict(room='open_meeting',how="The agreement depends on the council approving the money each year, in public meetings.",url=GT[1],closes=None),
 claims=[c(*GT,"The value and term.","The agreement is valued at $38,971,632.90 and covers Feb. 1, 2027, through Jan. 31, 2037."),
 c(*GT,"The AI report tools.","Draft One and Form One, which Rodriguez said can assist officers with reports by using information from calls, scanned identification and body-camera audio"),
 c(*GT,"The chief's assurance.","maintaining human review of reports assisted by artificial intelligence"),
 c(*SB,"The date of the vote.","The agreement, approved Dec. 15, is valued at $38,971,632.90"),
 c(*SB,"Annual funding.","Its continuation depends on the city approving funding each year.")],
 history=[dict(date=D,note="Two news accounts agree. The city's own agenda or minutes have not been opened, so this waits for one.")]))
I.append(dict(title="Mesquite ISD special education teachers draft IEPs with a custom AI tool built with Panorama Education",
 summary="Mesquite ISD, with about 38,000 students east of Dallas, uses an AI tool that pulls data from district platforms to help special educators draft individualized education programs. Teachers reported the drafting fell from up to three hours to about 45 minutes per student. The district says it does not dictate what interventions a student might need. It did not send families a separate notice when the tool was introduced.",
 topic='health-and-education',decider=dict(name='Mesquite ISD',type='school-district'),geography=g(['Dallas'],'Dallas-Fort Worth-Arlington, TX'),status='decided',confidence='high',
 key_dates=[dict(date='2026-10-28',kind='decided',note='Education Week reports the tool in use')],
 public_access=dict(room='contact_only',how="The district's special education office answers questions about the tool.",url=MQ[1],closes=None),
 claims=[c(*MQ,"Reported time per student.","cut the time required to develop IEPs from up to three hours to about 45 minutes per student"),
 c(*MQ,"Families were not separately told.","send a separate notification to families when the platform was introduced")],
 history=[dict(date=D,note="Waiting for a district document. One news account so far.")]))
I.append(dict(title="Residents ask TCEQ to overturn its approval of the gas plant that would power the CloudBurst data center",
 summary="The Data Center Action Coalition and five Hays and Guadalupe County residents filed a motion on December 7th, 2026. It asks TCEQ to overturn its executive director's November 16th approval of the Evolve Energy gas plant, which would power the adjacent CloudBurst campus in New Braunfels. They argue the plant and the data center were split into two permits to avoid a full review with public notice.",
 topic='land-water-and-permitting',decider=dict(name='Texas Commission on Environmental Quality',type='state-agency'),geography=g(['Hays','Guadalupe'],'San Antonio-New Braunfels, TX'),status='pending',confidence='high',
 key_dates=[dict(date='2026-12-07',kind='filed',note='motion to overturn filed')],
 public_access=dict(room='contact_only',how="The motion is before TCEQ. The Office of the Chief Clerk takes questions about it.",url=CB[1],closes=None),
 claims=[c(*CB,"The motion.","The DCAC and residents filed the motion on Dec. 7, asking that the TCEQ executive director's Nov. 16 approval of the gas plant be overturned."),
 c(*CB,"What the plant powers.","The Evolve Energy plant will power the adjacent CloudBurst data center campus")],
 history=[dict(date=D,note="One news account so far. Waiting for the motion or a TCEQ document.")]))
for i in I: i['claims']=[x for x in i['claims'] if x]
json.dump(I,open('out/2026-12-30/research/batch.json','w'),indent=1,ensure_ascii=False)
