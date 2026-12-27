import json,re,subprocess,os,html
T='out/2026-12-26/tmp/'
TT='https://www.texastribune.org/2026/12/'
S={'P':TT+'22/texas-water-data-centers-permian-basin-waste-water/','F':TT+'22/texas-flock-law-enforcement-payment-extension-grant-freeze/','B':TT+'23/how-many-data-centers-are-coming-to-texas/',
'H3':'https://www.houstonpublicmedia.org/articles/news/public-safety/2026/12/23/569761/flock-will-allow-texas-cities-to-use-its-cameras-despite-state-funding-block/',
'H1':'https://www.houstonpublicmedia.org/articles/news/public-safety/2026/12/21/569579/texas-has-not-paid-19-million-in-promised-flock-grants-to-cities-counties/',
'J':'https://jpt.spe.org/comments-texas-explores-beneficial-reuse-as-produced-water-flows-top-24-million-b-d','I':'https://interestingengineering.com/energy/texas-oilfield-wastewater-data-center-cooling',
'U':'https://www.utilitydive.com/news/most-data-centers-planned-texas-no-end-use-customer-under-contract-ercot/877057/',
'E':'https://www.ercot.com/files/docs/2026/12/10/ERCOT-Data-Center-State-and-Community-Impact-Report-2026-.pdf'}
n=lambda s:re.sub(r'\s+',' ',s.replace('“','"').replace('”','"').replace('’',"'").replace('‘',"'").replace('\u2011','-')).strip()
X={}
for k,u in S.items():
  if k=='E': t=open(T+'ercot.txt').read().replace('all-\n','all-\n')
  else:
    h=subprocess.run(['curl','-sL','-m','40',u],capture_output=True,text=True).stdout
    t=html.unescape(re.sub(r'<[^>]+>','',re.sub(r'<(script|style)\b.*?</\1>','',h,flags=re.S)))
  X[k]=n(t)
packs={
1:dict(story=dict(stakes=["West Texas oil towns depend on drilling, and drillers say they are running out of room for the salty water that comes up with the oil.","Data centers want water in a dry state. Treated oilfield water could spare fresh water, at two to four times the cost of dumping it."],who="Permian Basin drillers, water companies and the data center developers they are courting, around Midland and Reeves County",source_date="2026-12-22"),claims=[
("Oil and gas producers in the Permian Basin hope to sell their produced water to data centers.","P","Now, Permian producers are hoping they can quench their thirst, too. If they can sell their produced water to data centers and help them ease their reliance on local freshwater sources, they could solve two problems at once."),
("Each barrel of Permian oil brings up another three to five barrels of highly saline water.","P","Every barrel of oil that comes out of the ground also produces another three to five barrels of highly saline water"),
("Permian wastewater volume reaches up to 25 million barrels a day, about an Olympic pool every minute.","P","reaching up to 25 million barrels per day, or an Olympic-sized swimming pool every minute"),
("Railroad Commission data put Permian produced water at nearly 24 million barrels a day in 2025, more than double early 2017.","J","produced-water volumes more than doubled, rising from about 11.2 million B/D to nearly 24 million B/D in 2025, according to data from the Texas Railroad Commission"),
("Disposing of a barrel costs 75 cents on average. Treating it would cost $2 to $3.","P","Whereas it costs on average 75 cents to dispose of a barrel of produced water, it would cost $2 to $3 per barrel to treat."),
("Water data firm B3 Insights projects daily produced water in Texas will exceed disposal capacity in 2029 by about 1 million barrels a day.","P","the daily volume of produced water in Texas is projected to exceed disposal capacity in 2029 by about 1 million barrels per day, according to the water-data firm B3 Insights"),
("UT Austin engineering professor Vaibhav Bahadur also says space to bury the water could run out as early as 2030.","I","We're also running out of space to bury that water, by as early as 2030."),
("Injecting the wastewater underground has set off earthquakes in Texas.","P","Texas already has a history of earthquakes stemming from produced water injection, which acts like a lubricant between faults."),
("The Delaware Basin, half of the broader Permian, has recorded more than 8,000 earthquakes above magnitude 2.0 since 2017.","J","more than 8,000 earthquakes exceeding a magnitude level of 2.0 have been recorded since 2017"),
("Robert Crain of Texas Pacific Water Resources summed up the pitch at an event in Midland.","P","Our power problem is we have too much gas. Our water problem is we have too much water."),
("Chevron's Project Kilby, a 2.67 gigawatt gas plant in Reeves County, will power a Microsoft data center.","P","Project Kilby, a 2.67-gigawatt gas plant being developed by Chevron in Reeves County that will power a Microsoft data center"),
("Kilby will withdraw brackish groundwater. Its website says it is working to use treated produced water over the coming years.","P","it is working to use treated produced water from the Permian Basin \"over the coming years\" to reduce groundwater withdrawals"),
("The industry says Texas law must first say when treated produced water stops being waste.","P","\"We don't have that trigger for when it's not waste,\" said Crain."),
("Shane Walker, who directs the Texas Produced Water Consortium at Texas Tech, says big data center companies should hold back from buying fresh water.","P","Ethically, we need them to restrain themselves from buying up freshwater rights or drilling water wells just because they can."),
],cut=["8 billion gallons of Permian produced water a day (Interesting Engineering): conflicts with the 24 to 25 million barrel figures, about 1 billion gallons, so it is left out","That any data center in Texas already runs on treated oilfield water: no source read says so. This is a pitch, not a working system","Terms of any Aquafortus deal: only talks are reported","UT Austin release on EurekAlert: the site refused the fetch (403), not a source"]),
2:dict(story=dict(stakes=["Texas drivers pay a $1 fee on auto policies meant for catalytic converter theft. More than $30 million of it went toward Flock cameras.","More than 120 cities and counties are waiting on about $19 million the state promised, and small towns are among them."],who="Local police departments in Dallas, Temple, Laredo and more than 120 agencies, and every driver whose plate the cameras read",source_date="2026-12-23"),claims=[
("Flock will keep state grant funded cameras running for Texas agencies without payment until at least summer 2027.","F","won't require them to pay for the equipment until at least summer 2027, a spokesperson with the company said"),
("Agencies seeking other funding have until October 1st. Agencies that are not have until July 31st.","H3","That agreement has now been extended until Oct. 1 for all affected agencies statewide actively pursing alternative funding sources"),
("The July 31st, 2027 cutoff applies to agencies not pursuing alternative grants.","F","Local agencies that aren't pursuing alternative grants have until July 31, 2027, to continue using their surveillance cameras without paying Flock"),
("Gov. Greg Abbott paused state funds for the cameras in August amid scrutiny of the AI powered surveillance.","F","In August, Abbott paused state funds from being used for their vehicle-scanning cameras amid growing scrutiny over the AI-powered surveillance."),
("The block holds back $19.1 million in promised state grants to almost 130 cities and counties.","H1","Almost 130 Texas cities and counties face \"great financial hardship\" after Gov. Greg Abbott blocked $19.1 million in promised state grants for Flock cameras in August"),
("The order kept reimbursement from 127 grant recipients that had already paid for the devices.","H1","Abbott's order kept reimbursement money from 127 grant recipients that had already paid for the devices"),
("In 2023 lawmakers added a $1 fee to Texas auto insurance policies to fund grants against catalytic converter theft.","H1","In 2023, state lawmakers added a $1 fee to auto insurance policies sold in Texas, with the money intended to fund authority grants to help police combat catalytic converter theft."),
("A Texas Tribune investigation found more than $30 million of that money went toward at least 3,200 Flock cameras.","H1","more than $30 million of that money was directed toward installing at least 3,200 Flock cameras"),
("KERA reports Dallas owes Flock more than $1 million after buying more than 300 cameras expecting state reimbursement.","H3","Dallas owes more than $1 million to Flock after purchasing more than 300 of its cameras expecting state reimbursement."),
("Temple is owed more than $900,000, according to vehicle authority data.","H1","In Temple, which is owed more than $900,000 according to vehicle authority data"),
("Dallas Police Chief Daniel Comeaux spoke with Flock's CEO before the extension and calls the cameras invaluable.","F","\"This technology has proven to be an invaluable tool for law enforcement, not just in Dallas, but in communities across Texas,\" Comeaux said on X."),
("Critics in both parties say the cameras violate law abiding residents' privacy.","H3","The cameras have drawn bipartisan criticism from residents who say the level of surveillance violates law-abiding citizens' privacy."),
("Gov.-elect Gina Hinojosa takes office January 17th and is a vocal opponent of the cameras.","H1","Democratic Gov.-elect Gina Hinojosa, will take office Jan. 17 and is a vocal opponent of the devices"),
("The Legislature convenes January 12th with bills filed to restrict the cameras, one of them a ban.","H1","With the Texas Legislature set to convene Jan. 12, several bills have been filed to restrict the cameras' use, including one that would ban the devices."),
],cut=["What Laredo pays or plans: its police did not answer the reporters","How many crimes the cameras solved: no measured figure in any source read","Whether Abbott answered the agency's November 23rd letter: unconfirmed","Number of cameras covered by the extension: sources say both hundreds and thousands, so no count is given","Round Rock's shutoff: told in the December 16th deck, left out"]),
3:dict(story=dict(stakes=["Power lines and power plants get planned around this list, and Texans live beside whatever is built.","Developers told ERCOT they expect about 598,000 construction jobs at peak and about 74,000 permanent ones."],who="Texans on the ERCOT grid, construction workers, and communities next to 429 proposed data centers",source_date="2026-12-23"),claims=[
("Texas grid officials are still trying to find out how many proposed data centers will be built.","B","How many data centers will actually be built in Texas? Grid officials are still trying to find out."),
("ERCOT analyzed developers' answers for 429 facilities asking for 177.4 gigawatts from the grid.","E","429 of the 433 total responses received are analyzed here, representing 177.4 GW of requested grid demand"),
("Those facilities expect a combined 2032 peak of 184.3 gigawatts, about twice the 91.1 gigawatt record set July 22nd.","E","184.3 GW, roughly twice the highest demand the ERCOT grid has recorded (91.1 GW, July 22, 2026)"),
("Two-thirds of the facilities have no end-use customer under contract.","E","Two-thirds of facilities have no end-use customer under contract."),
("Utility Dive reported the same finding.","U","Most data centers planned in Texas \"have no end-use customer under contract\""),
("Developers expect about 598,000 peak construction jobs and about 74,000 permanent jobs, roughly eight to one.","E","respondents expect about 598,000 peak construction jobs but only about 74,000 permanent jobs once sites are built, roughly eight construction workers for every permanent hire"),
("A third of construction workers and 41% of permanent staff are expected to be local.","E","A third of construction workers are expected to be hired locally, while a higher percentage of permanent staff would be locally sourced (41%)."),
("The campuses would cover about 150,000 acres, about three-quarters the size of the city of Austin.","E","Campuses to support all 429 facilities would cover about 150,000 acres, about three- quarters the size of the city of Austin"),
("ERCOT did not independently verify the developers' answers.","E","All data in this report were provided by the responding data center developers and have not been independently verified by ERCOT."),
("ERCOT says it is highly unlikely every project will be built.","E","it is highly unlikely every project will be built"),
("In a separate audit of large projects, ERCOT disqualified 18 of 362 from its first group.","B","ERCOT released its audit results on Dec. 10, disqualifying 18 of 362 projects from the first grouping."),
("ERCOT now aims to know by October how much power the first batch may draw, six months behind the earlier schedule.","B","they now aim to know by October how much power a first batch of data centers would be allowed to draw from the Texas grid. That puts ERCOT six months behind a previous schedule"),
("The first batch includes 208 data centers earmarked for roughly 70 gigawatts ERCOT says it can already serve.","B","The first batch of projects includes 208 data centers that have been earmarked to use roughly 70 gigawatts of power"),
("All users on the Texas grid were drawing about 60 gigawatts on a recent December morning.","B","all users on the entire Texas grid were drawing about 60 gigawatts on a recent December morning"),
("Grid officials caution that developers often sign customers only after they know when power will come.","B","many developers don't sign customers at an early stage before they know when they will be connected to power"),
],cut=["How many of the projects will be built: nobody knows, ERCOT included","Utility Dive's 234 qualified projects and 155,555 MW: conflicts with the 344 qualified in ERCOT's audit table, left out","The $6.6 billion sales tax exemption estimate: told December 24th, left out","Any forecast of blackouts or higher bills from these projects: no source read measures it"])}
for k,p in packs.items():
  eid=f'velocity-2026-12-27-{k}';d=f'out/velocity/2026-12-27/{k}';os.makedirs(d,exist_ok=True)
  C=[]
  for i,(c,s,q) in enumerate(p['claims'],1):
    if n(q) not in X[s]: print('MISSING',k,i,q[:80])
    C.append(dict(id=f'c{i}',claim=c,source=S[s],quote=q.replace('three- quarters','three-quarters')))
  json.dump(dict(edition_id=eid,take="",story=p['story'],claims=C,cut=p['cut']),open(d+'/claims.json','w'),indent=2,ensure_ascii=False)
  open(T+f'story{k}.txt','w').write(' '.join(c['claim'] for c in C[:6]))
