import json
def p(t,*c): return {"text":t,"claims":list(c)}
a={"_spec":{"version":1,"purpose":"A standalone web edition of the archived visual story.","law":"Facts resolve to the original verified claim record. A layout rebuild does not reverify reporting.","written_by":"daily"},
"section":"Rural health",
"dek":p("[Texas is offering {{money:c1}} to rural health networks](c1) for [AI paperwork tools](c2) and [telehealth](c3). [Applications close {{date:c12}}](c12).","c1","c2","c3","c12"),
"introduction":[
 p("[The Texas Health and Human Services Commission said on {{date:c1}} that it is making {{money:c1}} in federal funding available to eligible health care networks and cooperatives](c1). [The program carries the name Lone Star Advanced AI and Telehealth](c10). [Applications opened {{date:c11}}](c11) and [close {{date:c12}}](c12).","c1","c10","c11","c12"),
 p("This is an offer to apply. No award has been announced in the sources checked for this account, and they show no amount for any single network.","c1","c14")],
"sections":[
 {"heading":"What the grants can buy","paragraphs":[
  p("[HHSC says the grants will pay for AI tools that help with clinical documentation, billing, coding, prior authorization and care coordination](c2). [Selected networks will work on ambient tools aimed at providers for documentation, billing and prior authorization requests](c15).","c2","c15"),
  p("[The grants will also support telehealth for behavioral health, maternal health, radiology and chronic disease management](c3). [They can set up community access points for residents with limited broadband or cellular service](c4).","c3","c4")]},
 {"heading":"Who can apply","paragraphs":[
  p("[Clinically integrated networks, accountable care organizations and similar cooperatives qualify if at least {{number:c13}}% of their members are rural](c13). [HHSC plans to fund two or more of them through a competitive request for applications](c14). [It names rural hospitals, rural health clinics and emergency medical services providers among the key stakeholders](c22).","c13","c14","c22")]},
 {"heading":"The conditions","paragraphs":[
  p("[Software and hardware must fully comply with the CMS Health Tech Ecosystem criteria](c16), and [technology from companies identified as CMS Early Adopters gets priority](c17). [Each funded site will measure clinical quality, patient experience and cost reduction](c18).","c16","c17","c18"),
  p("[Recipients must plan how the tools will support the independence of rural providers](c21). [They must also give the providers who use them a way to share best practices and troubleshoot problems](c24).","c21","c24")]},
 {"heading":"Where the money comes from","paragraphs":[
  p("[Texas expects about {{money:c6}} over five years from the federal Rural Health Transformation Program](c6). [HHSC says the federal agency has awarded {{money:c7}} for the first two years](c7). [The state program is entirely federally funded](c5), and [the money depends on meeting program requirements](c8).","c5","c6","c7","c8"),
  p("Whether the tools save clinicians time or improve care in rural Texas is not yet known. The outcome measures are written into the program and results would come only after sites are funded.","c14","c18")]}],
"related":[{"id":"tx-2026-0437","label":"HHSC offers federal grants for rural AI and telehealth"}]}
json.dump(a,open("ledger/articles/2026-12-25.json","w"),indent=1)
