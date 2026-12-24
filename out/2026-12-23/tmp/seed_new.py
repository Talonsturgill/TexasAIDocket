import json
C={c['id']:c for c in json.load(open('out/2026-12-23/claims.json'))['claims']}
T={
 "stories.tamu.edu":"Texas A&M Stories, AI shows promise in diagnosing lymphoma in dogs",
 "eutils.ncbi":"PubMed abstract 42669833, Veterinary Pathology",
 "news.rice.edu":"Rice News, Teaching AI when not to trust its own readings",
 "api.crossref":"Crossref record, JACC Advances 10.1016/j.jacadv.2026.103333",
 "news.txst.edu":"Texas State University statement, TXST expands AI-enabled career readiness with Dell Technologies",
 "www.uta.edu":"UT Arlington News, Air Force funds UTA research into smarter sensors",
}
def cl(iid,n,cid,text=None):
    c=C[cid]; st=c['source_type']
    if st=='data': st='primary_official'
    if st=='secondary_reported': st='journalism'
    title=[v for k,v in T.items() if k in c['url']][0]
    return {"id":f"{iid}-c{n}","text":text or c['text'],"verbatim_quote":c['quote'],"source_url":c['url'],"source_title":title,"source_type":st,"fetched":"2026-12-23"}
def item(iid,title,summary,topic,dname,dtype,counties,ercot,status,kd,room,how,url,cids,note):
    return {"id":iid,"title":title,"summary":summary,"topic":topic,"decider":{"name":dname,"type":dtype},
     "geography":{"statewide":False,"counties":counties,"on_ercot":ercot},"status":status,"confidence":"high",
     "key_dates":kd,"public_access":{"room":room,"how":how,"url":url,"closes":None},
     "claims":[cl(iid,i+1,*(x if isinstance(x,tuple) else (x,))) for i,x in enumerate(cids)],
     "last_verified":"2026-12-23","notes_for_editor":note,
     "history":[{"date":"2026-12-23","note":"Admitted from the university release and the paper's indexed abstract."}]}
rows=[
item("tx-2026-0429","Texas A&M veterinary researchers train an AI to read smartphone microscope photos of dog lymph nodes for lymphoma",
 "Researchers at the Texas A&M College of Veterinary Medicine and Biomedical Sciences trained an AI system on smartphone pictures of lymph node samples taken through a microscope. The tool measures the share of small and larger lymphocytes in a sample, the count a pathologist may do by hand for a few hundred cells when a case is uncertain. The team annotated 25,761 cells across 680 images from 11 dogs without lymphoma and 34 dogs with it. On an independent test set it called every sample correctly as lymphoma or not, though it still misread some single cells. The study ran in Veterinary Pathology. The lead researcher says it does not show the tool can diagnose every form of lymphoma, and clinical use would need samples from more institutions.",
 "research-and-science","Texas A&M University College of Veterinary Medicine and Biomedical Sciences","state-agency",["Brazos"],None,"decided",
 [{"date":"2026-08-30","kind":"decided","note":"Study published online in Veterinary Pathology"},{"date":"2026-12-23","kind":"decided","note":"Texas A&M publishes the university's account of the study"}],
 "contact_only","A published study carries no comment window or hearing. The university story names the researchers and the paper is indexed on PubMed.","https://stories.tamu.edu/news/2026/12/23/ai-shows-promise-in-diagnosing-lymphoma-in-dogs/",
 ["c1","c2","c3","c4",("c5","In uncertain cases a pathologist may count a few hundred cells by hand and calculate the proportions."),"c6","c7",("c8","The study ran in the journal Veterinary Pathology."),("c9","The paper covers AI detection of small and intermediate-to-large lymphocytes for the cytologic diagnosis of canine lymphoma."),"c10","c11","c12","c13","c14","c15"],
 ""),
item("tx-2026-0430","Rice and Houston Methodist researchers map when heart ultrasound AI misreads how well the heart pumps",
 "Rice University engineers working with Houston Methodist studied where AI models that read heart ultrasound videos go wrong. They found the models erred most on cropped or zoomed views of the left ventricle and on videos enhanced with a contrast agent. When the models were wrong they tended to overestimate ejection fraction, a reading that could make a weakened heart look healthier. The team proposes selective estimation, where a model holds back a reading it is likely to get wrong. The paper ran in JACC Advances. The next step is to check whether the same errors show up across hospitals with different patients.",
 "health-and-education","Rice University","company",["Harris"],True,"decided",
 [{"date":"2026-12-21","kind":"decided","note":"Rice publishes the study's findings"}],
 "contact_only","A published study carries no comment window or hearing. The Rice release names the researchers and the paper is in JACC Advances.","https://news.rice.edu/news/2026/teaching-ai-when-not-trust-its-own-readings",
 [("c21","Rice University reported that AI models reading heart ultrasound videos erred most on cropped or zoomed-in views of the left ventricle and on videos enhanced using an ultrasound contrast agent."),"c22","c23","c24","c25",("c26","The work comes from a member of the Houston Methodist-Rice Digital Health Institute."),"c27",("c28","The paper is titled Algorithmic Guardrails for Echocardiography AI.")],
 ""),
item("tx-2026-0431","UT Arlington wins an Air Force research grant to build AI that helps sensors track moving targets",
 "The Air Force Office of Scientific Research awarded UT Arlington computer scientist Debashri Roy a grant of $460,593. The project builds AI that lets networks of sensors track several moving targets at once and keep working when some sensor data is missing or wrong. It draws on deep learning, active learning and reinforcement learning. The work is research still to be done, so no results exist yet.",
 "defense-and-federal","Air Force Office of Scientific Research","federal",["Tarrant"],True,"decided",
 [{"date":"2026-12-21","kind":"decided","note":"UT Arlington announces the Air Force grant"}],
 "contact_only","A federal research grant carries no public comment window. The university release names the researcher.","https://www.uta.edu/news/news-releases/2026/12/21/air-force-funds-uta-research-into-smarter-sensors",
 [("c32","UT Arlington computer scientist Debashri Roy will use a $460,593 grant from the Air Force Office of Scientific Research."),("c33","The project uses AI learning models such as deep learning, active learning and reinforcement learning."),"c34"],
 ""),
item("tx-2026-0432","Texas State sets up a Dell AI Innovation Lab at its Round Rock campus for AI coached interviews and teaching",
 "Texas State University is setting up a Dell AI Innovation Lab in the Avery Building at its Round Rock Campus. Students will do mock interviews with real time guidance and structured assessments. The university says the lab will widen workforce development, hands on learning and faculty experiments with AI in teaching. The statement gives no opening date and no cost.",
 "health-and-education","Texas State University","state-agency",["Williamson"],True,"decided",
 [{"date":"2026-12-22","kind":"decided","note":"Texas State announces the lab"}],
 "contact_only","A university lab carries no comment window. The Texas State statement is the public account.","https://news.txst.edu/university-statements/2026/txst-expands-ai-enabled-career-readiness-with-dell-technologies.html",
 ["c29","c30",("c31","Texas State says the lab will expand workforce development, experiential learning and faculty experimentation with AI-integrated instruction.")],
 ""),
]
S=json.load(open('seed/docket_seed.json'))
ids={r['id'] for r in S}
for r in rows:
    if r['id'] not in ids: S.append(r)
open('seed/docket_seed.json','w').write(json.dumps(S,indent=1,ensure_ascii=False)+"\n")
print([r['public_access']['url'] for r in rows])
