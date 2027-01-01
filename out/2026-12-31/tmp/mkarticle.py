import json
def p(t,*c): return {"text":t,"claims":list(c)}
d={"_spec":{"version":1,"purpose":"A standalone web edition of the archived visual story.","law":"Facts resolve to the original verified claim record. A layout rebuild does not reverify reporting.","written_by":"daily"},
"section":"Health care",
"dek":p("[Texas proposed adding an AI disclosure policy to ambulance license papers](c5). [As printed, the next paragraph excuses renewals, cities, counties and hospitals](c9).","c5","c9"),
"introduction":[
p("[State health officials filed a proposal on {{date:c50}}](c50) to rewrite the Texas rules for emergency medical services. One line in it is about artificial intelligence. [An EMS provider applying for a license would hand in a policy and process to tell a patient when AI is used to treat or diagnose them](c5).","c5","c50"),
p("The line comes at the end of [the list of documents that must accompany a license application](c7). [The paragraph right after it says that list does not apply to license renewals](c9). [It also leaves out cities, counties, emergency services districts, hospitals and volunteer groups](c9).","c7","c9"),
],
"sections":[
{"heading":"The law already asks for this","paragraphs":[
p("A patient's right to be told doesn't start with this rule. [When an AI system is used in a health care service or treatment, state law requires the provider to disclose it](c17). [The patient has to be told they are interacting with an AI system](c16) and [the notice has to be clear and in plain language](c49). [That took effect on {{date:c19}}](c19).","c16","c17","c19","c49"),
p("[The notice is normally due no later than the date the service is first provided](c18). [In an emergency the law allows it as soon as reasonably possible](c18). [The proposed line says as soon as possible after the response](c6).","c6","c18"),
p("[The attorney general has the authority to enforce the chapter, with one exception for licensing agencies](c20). [The law requires the attorney general to keep an online page where a consumer can submit a complaint](c21). [The chapter gives patients no right to sue on their own](c48).","c20","c21","c48"),
]},
{"heading":"Who the printed list leaves out","paragraphs":[
p("The agency describes the rule more broadly than the text reads. [Its summary says the rule requires EMS providers to inform patients when AI is used in diagnosis or treatment](c3). That sentence names no exception.","c3"),
p("[An earlier draft on the agency's website phrased the AI line as a duty for every EMS provider](c27). [The printed version makes it one of the papers in the application list](c5). [The draft had the same exemption paragraph, with a reference to a subsection that did not match](c29). The proposal doesn't explain the change or say whether renewals were meant to skip the AI policy.","c5","c27","c29"),
p("None of this changes the statute. [When AI is used in relation to a health care service or treatment, the provider of that service has to give the disclosure](c17). The statute doesn't name ambulance crews. What the exemption removes is the step where the state asks to see the policy.","c17"),
]},
{"heading":"What AI does in an ambulance","paragraphs":[
p("[One tool reads heart tracings for signs of a severe heart attack](c38). [UTHealth Houston reported that across more than {{number:c38}} patients at three major hospitals it raised sensitivity from {{number:c38:1}} to {{number:c38:2}}](c38). [Unneeded activations fell from {{number:c39}} to {{number:c39:1}}](c39). Those were hospital patients. [The school says the tool is also practical for ambulances](c40).","c38","c39","c40"),
p("[National guidance from state EMS officials says AI is still in an early stage of adoption in EMS](c41). The proposal gives no count of Texas ambulance services using it. [A state briefing from July counts {{number:c32}} EMS providers](c32) and doesn't say how many use AI.","c32","c41"),
]},
{"heading":"Another agency asks for consent first","paragraphs":[
p("[The Texas Department of Licensing and Regulation adopted a stricter rule for behavior analysts](c43). [They will need a client's written consent before client data is used by AI](c43). [It takes effect on {{date:c44}}](c44). [Those analysts also can't rely on AI as the sole basis for a treatment plan](c45).","c43","c44","c45"),
]},
{"heading":"How to comment","paragraphs":[
p("[Comments are due no later than 31 days after the Texas Register issue that printed the proposal](c10). That issue is dated January 1st, so the count ends on February 1st. The Register prints no calendar date for the close. [Emailed comments should carry the line Comments on Proposed Rule 26R019](c46).","c10","c46"),
p("[In July the agency planned to adopt the rules in March](c35). [Current EMS rules stay in effect until then](c37).","c35","c37"),
]},
],
"related":[{"id":"tx-2026-0464","label":"Texas EMS rules and the AI disclosure line"}]}
json.dump(d,open('ledger/articles/2026-12-31.json','w'),indent=1); open('ledger/articles/2026-12-31.json','a').write('\n')
