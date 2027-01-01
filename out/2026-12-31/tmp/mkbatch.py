import json,datetime
T="2026-12-31"
def c(text,q,u,t,st="primary_official"): return dict(text=text,verbatim_quote=q,source_url=u,source_title=t,source_type=st,fetched=T)
A="https://stories.tamu.edu/news/2026/12/15/ai-powered-3d-printing-could-deliver-personalized-medications-for-children/"; At="Texas A&M Stories, AI-powered 3D printing could deliver personalized medications for children, December 15th, 2026"
P="https://europepmc.org/article/MED/40914557"; Pt="International Journal of Pharmaceutics, Real-time monitoring of selective laser sintering 3D printing process for lamivudine content, abstract at Europe PMC"
N="https://reporter.nih.gov/project-details/11365779"; Nt="NIH RePORTER, project 5R01HD112077-04, Texas A&M University Health Science Center"
N2="https://reporter.nih.gov/project-details/11377561"; N2t="NIH RePORTER, project 5R01HD110552-03, Texas A&M University Health Science Center"
U="https://www.usaspending.gov/award/ASST_NON_60NANB26D225_013"; Ut="USAspending.gov, NIST award 60NANB26D225"
B="https://www.sos.texas.gov/sites/default/files/register/issue-0d9df0f1-2027-01-01/html/January12027/"
E=B+"Proposed%20Rules/25.HEALTH%20SERVICES.html"; Et="Texas Register, January 1st, 2027 issue, proposed rules, Title 25 Health Services"
L=B+"Adopted%20Rules/16.ECONOMIC%20REGULATION.html"; Lt="Texas Register, January 1st, 2027 issue, adopted rules, Title 16 Economic Regulation"
H="https://houstontx.gov/council/2026/AI_at_Work_How_Houston_Compares-120726.pdf"; Ht="Office of Houston City Controller Chris Hollins, AI at Work, How Houston Compares, December 7th, 2026"
Z="https://www.utep.edu/aaii/news/ai-connect-2026-impact.html"; Zt="UTEP Institute for Applied AI Innovation, AI Connect 2026 Impact"
close=(datetime.date(2027,1,1)+datetime.timedelta(days=31)).isoformat()
geo=lambda co,st=False,er=None: dict(statewide=st,counties=co,on_ercot=er,metro=None)
adm=lambda n:[dict(date=T,note=n)]
b=[
dict(title="Texas A&M builds an AI-guided 3D printer that checks a child's tablet while it is being made",
 summary="Researchers at Texas A&M's Rangel College of Pharmacy are pairing a 3D printer with AI to make medicine in doses sized for children. Most medications come in standard adult doses. Pharmacists adapt them for a child by crushing tablets or changing a liquid's strength. In the new setup a near-infrared sensor on a robotic arm reads the tablet every three to six seconds as it builds. AI tools compare those readings with predictive models and the control system adjusts the print. The team's published test used the HIV drug lamivudine. The live model read 101.5% of the intended drug and the finished tablets measured 99.8%. The work is still in the laboratory. The federal grant records name support for using it at Driscoll Children's Hospital in South Texas. The sources report no child treated with a tablet from this system.",
 topic="health-and-education",decider=dict(name="Texas A&M University Irma Lerma Rangel College of Pharmacy",type="state-agency"),geography=geo(["Brazos"],er=True),status="pending",confidence="high",
 key_dates=[dict(date="2026-12-15",kind="reported",note="Texas A&M describes the printing system")],
 public_access=dict(room="contact_only",how="Texas A&M Health lists a media contact on its December 15th story. The team's published abstract is free to read at Europe PMC.",url=A,closes=None),
 claims=[c("Most medications are made in standard adult doses and pharmacists adapt them for children.","Most medications are designed and manufactured in standard adult doses, leaving pharmacists to adapt them for pediatric patients.",A,At),
 c("Adapting a dose can mean crushing tablets into liquids or changing concentrations.","This can involve crushing tablets and blending them into liquids or adjusting their concentrations to accommodate a child’s age, weight and ability to swallow pills.",A,At),
 c("The robotic arm captures near-infrared signals every three to six seconds as the tablet builds.","As the printer builds a tablet, the arm captures NIR signals every three to six seconds and transmits them to a computer.",A,At),
 c("AI guides a control system that changes printing variables until the readings return to normal.","Guided by AI, the control system automatically tweaks printing variables — such as temperature, humidity or probe positioning — until the irregular data sets return to normal and the finished pill retains its required properties.",A,At),
 c("The automated tools compare the readings with predictive models.","Working together, those automated tools process the continuous stream of readings and compare them against predictive models",A,At),
 c("Dean Mansoor Khan says a missing drug signal is caught and the process adjusted at once.","If a drug peak is missing, we immediately know and adjust the process, so the drug flows correctly",A,At),
 c("Khan says hospitals and pharmacies lack the costly equipment traditional testing needs.","Traditional testing requires a lot of equipment costing millions of dollars, which hospitals and pharmacies do not have",A,At),
 c("Khan says FDA has not seen this kind of monitoring applied to 3D printing.","Although the FDA understands PAT, they haven’t seen it applied to a 3D printing process, so there would be a lot of back-and-forth",A,At),
 c("State pharmacy boards regulate compounding.","Because state boards of pharmacy , rather than the FDA , regulate compounding, hospitals can adopt the technology without regulation delays associated with gaining federal approval for mass market drugs.",A,At),
 c("The university says the project has a $6 million NIH grant and a $1.3 million NIST grant.","Backed by a $6 million grant from the National Institutes of Health ( NIH ), a $1.3 million grant from the National Institute of Standards and Technology ( NIST )",A,At),
 c("Khan hopes Texas will be the first state to put it into practice.","we are hoping Texas will be the first state in the nation to implement this in practice",A,At),
 c("The published test read each printed layer with a near-infrared probe without interrupting the print.","During printing, the installed NIR probe was used to collect the NIR spectra of each printed layer without interfering during the printing process.",P,Pt),
 c("The live model predicted 101.5% lamivudine and the offline method 98%.","The real-time model predicted 101.5% lamivudine in the printlets, while the off-line method's prediction was 98%.",P,Pt),
 c("The laboratory assay of the finished tablets gave 99.8%.","when compared with the assay of the printlets, which yielded a 99.8% accuracy",P,Pt),
 c("The federal grant record cites support for using the tablets at Driscoll Children's Hospital in South Texas.","support for deployment at Driscoll Children’s Hospital in South Texas",N,Nt),
 c("The grant record says Khan led the FDA team that approved the first and only 3D printed drug product.","The PI led the FDA team of scientists and reviewers through the approval of the first and only 3D printed",N,Nt),
 c("A second NIH grant covers a three drug tablet for children with toxoplasmosis.","no pediatric formulation of pyrimethamine is commercially available",N2,N2t),
 c("NIST's award pays to study two ways of 3D printing medicine with live measurement.","SUPPORT THE PAY AND MATERIALS COSTS FOR INVESTIGATING TWO MODES OF 3D PRINTING PHARMACEUTICAL MEDICINES",U,Ut)],
 notes_for_editor="Brazos County rests on the authors' printed affiliation at College Station and on NIH's record of the grantee's city. The college also has a Kingsville campus and the Texas A&M story doesn't say which building holds the printer. The published test describes a chemometric model. Texas A&M's story is the source that calls the analysis AI. The full paper at PubMed Central would not open behind a browser check, so only the abstract is cited.",
 history=adm("Admitted on Texas A&M's own story, the team's published abstract and the federal grant records. No patient result is reported in any of them.")),
dict(title="State health agency proposes that ambulance crews tell patients when AI helped treat or diagnose them",
 summary="The Texas Department of State Health Services has proposed new rules for emergency medical services providers. One line would have a provider applying for a license show a policy for telling a patient when AI is used to treat or diagnose them. In an emergency the patient would have to be told as soon as possible after the response. The proposal carries out House Bill 149, the 2025 state AI law. The same package covers active shooter training, patient wristbands and human trafficking training. The agency counts about four million patients treated and transported by EMS each year. The comment window runs 31 days from the January 1st, 2027 issue of the Texas Register.",
 topic="state-policy",decider=dict(name="Texas Department of State Health Services",type="state-agency"),geography=geo([],True),status="pending",confidence="high",
 key_dates=[dict(date="2027-01-01",kind="comment_opens",note="Proposed rules published in the Texas Register"),dict(date=close,kind="comment_closes",note="Last day for written comments, counted 31 days from the issue date")],
 public_access=dict(room="open_comment",how="Mail written comments to the DSHS Rules Coordination Office at P.O. Box 13247, Mail Code 4102, Austin, Texas 78711-3247. The Texas Register notice also gives an email address. Write Comments on Proposed Rule 26R019 in the subject line.",url=E,closes=close),
 claims=[c("The proposed rule asks providers for a policy to disclose AI use to patients and sets the emergency timing.","a policy and process to disclose to a patient when artificial intelligence (AI) is used to provide treatment or diagnose a patient. This information must be provided to the patient in an emergency as soon as possible after the response.",E,Et),
 c("The agency's summary says EMS providers would have to inform patients.","requires EMS providers to inform patients when artificial intelligence is used in diagnosis or treatment",E,Et),
 c("The disclosure comes from House Bill 149.","HB 149 added Chapter 552, Texas Business & Commerce Code, to require certain disclosures when artificial intelligence is used in health care services.",E,Et),
 c("Comments are due no later than 31 days after the issue date.","To be considered, comments must be submitted no later than 31 days after the date of this issue of the Texas Register .",E,Et),
 c("Emailed comments should name proposed rule 26R019.","When emailing comments, please indicate \"Comments on Proposed Rule 26R019\" in the subject line.",E,Et),
 c("The agency counts about four million EMS patients a year.","approximately four million patients that are treated and transported by EMS annually",E,Et)],
 notes_for_editor="The Texas Register page masks the comment email address. The disclosure line sits in the paragraph on license applications, which the next paragraph says does not apply to renewals or to cities, counties, emergency services districts, hospitals and volunteer groups. The agency's own summary describes it more broadly as a duty on EMS providers.",
 history=adm("Admitted from the January 1st, 2027 Texas Register. The closing date is counted from the issue date by the notice's own rule.")),
dict(title="Texas bars behavior analysts from relying on AI alone and requires written consent before client data goes into it",
 summary="New state licensing rules for behavior analysts take effect January 15th, 2027. A license holder can't use AI as the only basis for treatment design, assessment or reports. They must personally review anything AI produced. They need written consent before putting a client's confidential or personal data into AI for treatment or for training a model. One commenter asked the state to accept a general notice instead. The Texas Department of Licensing and Regulation disagreed and called consent an ethical mandate. The rules also require analysts to explain any treatment change driven by AI in clear language.",
 topic="state-policy",decider=dict(name="Texas Commission of Licensing and Regulation",type="state-agency"),geography=geo([],True),status="decided",confidence="high",
 key_dates=[dict(date="2027-01-15",kind="effective",note="Adopted behavior analyst rules take effect")],
 public_access=dict(room="closed",how="The comment period on these rules has ended and they are adopted.",url=L,closes=None),
 claims=[c("AI can't be the sole basis for treatment design, assessment, implementation, reports or evaluations.","New subsection (a) prohibits license holders from using AI as the sole basis for treatment design, assessment, implementation, reports, or evaluations.",L,Lt),
 c("License holders must personally review AI treatment materials.","New subsection (b) requires license holders to personally review any AI-generated or AI-assisted treatment materials.",L,Lt),
 c("Written consent is required before client data is used for listed AI purposes.","obtain written consent from a client to use the client's confidential or personal data and/or information for any of the following purposes:",L,Lt),
 c("Training an AI on client data is one of those purposes.","providing the client's confidential or personal data for the purpose of training AI; or",L,Lt),
 c("The department called consent an ethical mandate and rejected a general notice.","the Department's position is that obtaining client consent for the use of AI is an ethical mandate for all licensees",L,Lt),
 c("Analysts must explain AI-driven changes in clear language.","New subsection (f) requires license holders to explain the evidence behind any AI-driven changes to a client's treatment plan to their client in clear, understandable language",L,Lt),
 c("The rules take effect January 15th, 2027.","Effective date: January 15, 2027",L,Lt)],
 history=adm("Admitted from the adopted rules printed in the January 1st, 2027 Texas Register.")),
dict(title="Houston's controller says the city gives full Copilot to 250 workers and has no documented way to judge the pilot",
 summary="Houston's city controller told a council committee on December 7th, 2026 how the city's use of AI compares with other governments. Every city employee has basic Copilot Chat. Only 250 hold the full Microsoft 365 Copilot license. The report says that is about 1% of staff. It says the pilot has no documented success metrics and no substantive AI training. A participant survey is planned for the second quarter of 2027. The controller's office says the report is not an audit and not a critique of the city's technology department. It says peer savings figures are self reported and were not independently audited.",
 topic="state-policy",decider=dict(name="City of Houston",type="city"),geography=geo(["Harris"],er=True),status="pending",confidence="high",
 key_dates=[dict(date="2026-12-07",kind="reported",note="Controller's office presents the comparison to the Budget and Fiscal Affairs Committee")],
 public_access=dict(room="contact_only",how="Houston City Council takes public comment at its regular meetings. The controller's slides are posted on the city's website.",url=H,closes=None),
 claims=[c("The pilot is in progress with no documented success metrics.","The City’s pilot is in progress but has no documented success metrics",H,Ht),
 c("Houston holds 250 full licenses, about 1% of employees.","250 licenses (~1% of employees)",H,Ht),
 c("All employees have basic access.","All employees have basic access",H,Ht),
 c("The pilot includes no substantive AI training.","The City’s pilot doesn't include substantive AI training for employees",H,Ht),
 c("The survey is planned for the second quarter of 2027.","The Q2 2027 survey will capture perceived value.",H,Ht),
 c("Peer figures were not independently audited.","All figures are self- or city-reported and not independently audited.",H,Ht)],
 history=adm("Admitted on the controller's own slides. The technology department's written response is cited on them and was not read.")),
dict(title="UTEP teaches El Paso residents over 50 to spot AI scams and use AI in city senior centers",
 summary="The University of Texas at El Paso runs a free AI literacy program for adults 50 and over. It meets at City of El Paso senior centers and at the Osher Lifelong Learning Institute in English and Spanish. Sessions cover how AI works, the mistakes it makes and how scammers use deepfakes. Participants practice telling real images from AI ones. UTEP reports total attendance of more than 450 since April 2026. Microsoft TechSpark and the El Paso Community Foundation sponsor it. Researchers also use the program to study how older adults see AI.",
 topic="health-and-education",decider=dict(name="University of Texas at El Paso",type="state-agency"),geography=geo(["El Paso"],er=False),status="decided",confidence="high",
 key_dates=[dict(date="2026-12-02",kind="reported",note="UTEP reports the program's first year attendance")],
 public_access=dict(room="contact_only",how="UTEP posts the schedule of free sessions and the registration steps on its AI Connect page.",url="https://www.utep.edu/aaii/news/ai-connect.html",closes=None),
 claims=[c("Total attendance passed 450 since April 2026.","has reached a total attendance of more than 450 since April 2026 with the AI Connect program",Z,Zt),
 c("The free program serves adults 50 and over.","AI Connect is a free artificial intelligence (AI) literacy program for older adults, aged 50 and over, thanks to the sponsorship of Microsoft TechSpark and El Paso Community Foundation .",Z,Zt),
 c("It is offered at city senior centers and at OLLI in English and Spanish.","This program is offered at City of El Paso senior centers and at the Osher Lifelong Learning Institute (OLLI) at UTEP in both, English and Spanish.",Z,Zt),
 c("Presentations cover mistakes, deepfake scams and personal data.","the mistakes it can make, how scammers use deepfakes, and what happens to personal information typed into AI tools",Z,Zt),
 c("Participants practice telling real images from generated ones.","practice telling real images and videos from AI-generated ones",Z,Zt),
 c("The program enables research on how older adults see AI.","AI Connect also enables research to better understand how older adults perceive AI",Z,Zt)],
 history=adm("Admitted on UTEP's own account. Attendance counts visits and not separate people."))]
json.dump(b,open("out/2026-12-31/research/batch.json","w"),indent=1,ensure_ascii=False)
# verify quotes against fetched text
import glob,re
norm=lambda s:re.sub(r'\s+',' ',s.replace('\u2019',"'").replace('\u2018',"'")).strip()
txt=norm(" ".join(open(f,errors="ignore").read() for f in glob.glob("out/2026-12-31/tmp/src/*.txt")+glob.glob("out/2026-12-31/tmp/src/tr/*.txt")))
txt+=" "+norm(" ".join(json.dumps(json.load(open(f)),ensure_ascii=False).replace("\\n"," ") for f in glob.glob("out/2026-12-31/tmp/src/*.json")))
for i in b:
  for k in i["claims"]:
    if norm(k["verbatim_quote"]).lower() not in txt.lower(): print("MISS",k["source_url"][:60],k["verbatim_quote"][:120])
print(close)
