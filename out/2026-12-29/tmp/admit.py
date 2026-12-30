import json
D='2026-12-29'
def c(text,q,u,t,ty='primary_official'): return dict(text=text,verbatim_quote=q,source_url=u,source_title=t,source_type=ty,fetched=D)
A="https://stories.tamu.edu/news/2026/12/15/ai-powered-3d-printing-could-deliver-personalized-medications-for-children/"; At="Texas A&M Stories, AI-powered 3D printing could deliver personalized medications for children"
P="https://pmc.ncbi.nlm.nih.gov/articles/PMC13020463/"; Pt="International Journal of Pharmaceutics, real-time monitoring of selective laser sintering for lamivudine content, on PubMed Central"
T="https://stories.tamu.edu/news/2024/10/15/researchers-develop-3d-printed-medication-to-treat-deadly-infection-in-pediatric-patients/"
U="https://news.utexas.edu/2026/12/02/access-granted/"; Ut="UT News, Access Granted"
R="https://caldwellcounty.texas.gov/news/commissioners-court-recap-april-23-2026-2026-04-24"; M="https://www.co.caldwell.tx.us/upload/page/0252/docs/Minutes/4.23.26%20Sealed%20Minutes.pdf"; G="https://www.co.caldwell.tx.us/upload/page/0234/Prime%20Data%20Centers%20Dev%20Agreement.pdf"
items=[
dict(id="tx-2026-0453",title="Texas A&M builds an AI guided 3D printer that checks a child's tablet while it is being printed",
 summary="Texas A&M pharmacy researchers are pairing 3D printing with artificial intelligence to make tablets in doses sized for children. Sensors on a robotic arm read each tablet with near infrared light as it forms. The university says an AI guided control system then adjusts the print when a reading looks wrong. The team's published test covers the reading half. A probe read every layer of one printed tablet of lamivudine and the readings agreed with a laboratory assay. The university says the federal drug regulator has not seen this kind of monitoring applied to 3D printing. The team is aiming first at pharmacy compounding, which state pharmacy boards regulate.",
 topic="health",decider=dict(name="Texas A&M University Irma Lerma Rangel College of Pharmacy",type="public_university"),
 geography=dict(statewide=False,counties=["Brazos"],on_ercot=True,metro=None),status="pending",confidence="high",
 key_dates=[dict(date="2026-12-15",kind="announced",note="Texas A&M describes the AI guided printing work")],
 public_access=dict(room="contact_only",how="The work is described on the university's news page and the published test is free to read on PubMed Central.",url=A,closes=None),
 claims=[
 c("The arm captures readings every few seconds while the printer builds the tablet.","As the printer builds a tablet, the arm captures NIR signals every three to six seconds and transmits them to a computer.",A,At),
 c("The university says AI guides the control system that adjusts the print.","Guided by AI, the control system automatically tweaks printing variables",A,At),
 c("Khan says the FDA has not seen this monitoring applied to a 3D printing process.","Although the FDA understands PAT, they haven’t seen it applied to a 3D printing process, so there would be a lot of back-and-forth",A,At),
 c("Khan says the team hopes Texas will be first to use it.","we are hoping Texas will be the first state in the nation to implement this in practice",A,At),
 c("The published test read the drug content of every layer of one tablet.","3TC content in every layer of the printlet C was quantified which served as an external validation of the model.",P,Pt),
 c("The paper says its model was accurate at each printed layer.","The real-time model proved to be accurate in predicting the drug concentrations at each printed layer.",P,Pt),
 c("The paper gives the pharmacy college's College Station address.","Irma Lerma Rangel College of Pharmacy, Texas A&M Health Science Center, Texas A&M University, College Station, TX 77843, USA",P,Pt)],
 history=[dict(date=D,note="Admitted on the university's own account and the team's published test of the reading step.")],
 notes_for_editor="The paper measured in-line reading with a chemometric model. It did not test automatic correction, which only the university's account describes."),
dict(id="tx-2026-0454",title="Caldwell County approves a development agreement for the Prime Data Centers campus near Lockhart",
 summary="Caldwell County commissioners approved a development agreement with Lockhart Property, LLC for a data center campus to be known as Prime Data Centers AUS01. The minutes record four votes in favor and one against. The agreement says the cooling will recirculate water through a closed loop and is designed to use no water in operation. It also bars the county from applying later rules to the project without the developer's written consent, with listed exceptions. The text posted by the county sets no gallon limit.",
 topic="data-centers",decider=dict(name="Caldwell County Commissioners Court",type="county"),
 geography=dict(statewide=False,counties=["Caldwell"],on_ercot=True,metro=None),status="decided",confidence="high",
 key_dates=[dict(date="2026-04-23",kind="passed",note="Commissioners court approves the agreement")],
 public_access=dict(room="contact_only",how="The county posts the agreement and the minutes of the vote. The court meets in Lockhart.",url=R,closes=None),
 claims=[
 c("The county says the court approved the agreement.","Approved a development agreement for Lockhart Property, LLC regarding the future Prime Data Centers to be located on approximately 205 acres off FM 2720",R,"Caldwell County, Commissioners Court Recap"),
 c("The minutes record one commissioner opposed.","Commissioner Westmoreland \"Aye\", Commissioner Horne \"Nay\", Judge Haden \"Aye\"",M,"Caldwell County Commissioners Court minutes"),
 c("The agreement describes the cooling as closed loop.","The Project will utilize cooling systems designed to consume zero water during operation by recirculating non-potable water through a closed loop system.",G,"Caldwell County, Prime Data Centers development agreement"),
 c("Later county rules do not bind the project without consent.","No subsequent regulations, ordinances or other requirements may be imposed upon Developer, the Project, the Property or the Additional Property without the express written consent of Developer.",G,"Caldwell County, Prime Data Centers development agreement"),
 c("The agreement names the campus.","Developer desires to subdivide and develop the Property to be known as Prime Data Centers AUS01.",G,"Caldwell County, Prime Data Centers development agreement")],
 history=[dict(date=D,note="Admitted on the county's recap, its sealed minutes and the agreement text.")]),
dict(id="tx-2026-0455",title="UT Austin turns a doctoral student's own AI reading aid into a campus accessibility tool",
 summary="The University of Texas at Austin is building ClearDay, a tool that turns an inaccessible PDF or a photo of a whiteboard into something a screen reader can use. It grows out of the AI workflow doctoral student Jaxsen Day made for himself. Day has low vision and cerebral palsy. The university describes the tool as a work in progress and gives no release date or test results. It links the timing to a federal deadline for accessible digital content.",
 topic="schools",decider=dict(name="The University of Texas at Austin",type="public_university"),
 geography=dict(statewide=False,counties=["Travis"],on_ercot=True,metro=None),status="pending",confidence="high",
 key_dates=[dict(date="2026-12-02",kind="announced",note="UT Austin describes ClearDay")],
 public_access=dict(room="contact_only",how="UT Austin describes the tool on its news page.",url=U,closes=None),
 claims=[
 c("The team is scaling Day's workflow into ClearDay.","The team is scaling up Day’s workflow into a tool they’ve named ClearDay.",U,Ut),
 c("What the tool is meant to do.","a faculty member feeds ClearDay an inaccessible PDF — or even a smartphone photo of a whiteboard crowded with equations — and gets back something a screen reader, or any student, can use.",U,Ut),
 c("The university cites a federal date.","in April 2027 requires universities to make digital content accessible",U,Ut)],
 history=[dict(date=D,note="Admitted on the university's own account. No release date or test result is given.")])]
json.dump(items,open('out/research/'+D+'.json','w'),ensure_ascii=False,indent=1)
P='ledger/docket.json'; d=json.load(open(P)); by={i['id'][-4:]:i for i in d['items']}
i=by['0428']; i['history'][-1]['note']='The deepfake forensics request is still taking comments until February 16th.'
i=by['0144']; F="https://www.federalregister.gov/documents/2026/12/29/2026-26453/securing-the-united-states-bulk-power-system"
i['title']="Federal energy department proposes a rule on foreign equipment in the power grid, with comments open to March 1st, 2027"
i['summary']="The Department of Energy has proposed a rule for reviewing certain purchases of foreign made equipment used in the bulk power system. It follows an August 26th executive order. The department could prohibit a transaction or license it with conditions. Comments on the proposal are due March 1st, 2027. The rule grew out of a request for information published on September 9th, 2026. That earlier notice named advanced manufacturing and data centers and artificial intelligence and defense production as what increased the nation's dependence on reliable electricity."
i['status']='open'
i['key_dates'] += [dict(date='2026-12-29',kind='comment_opens',note='Proposed rule published'),dict(date='2027-03-01',kind='comment_closes',note='Written comments on the proposed rule due')]
i['public_access']=dict(room='open_comment',how='Written comments go to the Department of Energy by the method given in the Federal Register notice, under docket DOE-HQ-2026-1123.',url=F,closes='2027-03-01')
api="https://www.federalregister.gov/api/v1/documents/2026-26453.json"; n=len(i['claims'])
for k,(t,q) in enumerate([("The proposed rule's comment deadline.","Written comments must be received on or before March 1, 2027."),("What the proposed rule would do.","where warranted, prohibit a transaction or authorize it by license subject to mitigation"),("It follows the August executive order.","Pursuant to the Executive order of August 26, 2026, Declaring a National Emergency to Secure the United States Bulk-Power System")]):
    x=c(t,q,api,"Federal Register, proposed rule, docket DOE-HQ-2026-1123"); x['id']=f"tx-2026-0144-c{n+1+k}"; i['claims'].append(x)
i['history'][-1]=dict(date=D,note="The department published a proposed rule on December 29th and opened comments until March 1st, 2027.")
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1); 
