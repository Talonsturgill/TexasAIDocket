import json,re
def P(t): 
    return {"text":t,"claims":list(dict.fromkeys(re.findall(r"\((c\d+)\)",t)+re.findall(r"\{\{\w+:(c\d+)",t)))}
A={"_spec":{"version":1,"purpose":"A standalone web edition of the archived visual story.","law":"Facts resolve to the original verified claim record. A layout rebuild does not reverify reporting.","written_by":"daily"},
"section":"Hospital AI",
"dek":P("[Parkland's monitoring caught an AI tool that changed after a vendor's update](c6) and [another used on a patient too young for it](c14). [Its board backs a conservative approach](c2)."),
"introduction":[
P("[Parkland's oversight program detected that a vendor's software update had altered what an algorithm was putting out](c6). [The Dallas County hospital suspended the tool and consulted its developer](c7). [It made a fix before turning the tool back on](c10)."),
P("The account comes from Parkland's own chief health officer. [Brett Moran and Kedar Mate described it in JAMA Health Forum](c6), and [Moran told STAT that the review found a real problem](c9). Neither account names the tool, the vendor or the date. Neither says how many patients were involved or reports any harm.")],
"sections":[
{"heading":"A tool built for adults","paragraphs":[
P("[Moran described a second catch to STAT. It involved a tool that helps identify patients at risk of deterioration](c11). [The tool was validated and developed for adults](c12). [Monitoring showed it had been accessed on a patient younger than its validated age](c14)."),
P("[Parkland quickly stopped using the tool on children](c15). [It then revalidated the tool and found that it worked for them](c16). [Staff were trained again after that](c17).")]},
{"heading":"How much AI is running","paragraphs":[
P("[Parkland is an acute care hospital licensed for {{number:c1}} beds with {{number:c1:1}} community-based health centers](c1). [Its board heard on {{date:c5}} that {{number:c5}} AI models are deployed and that they have made about {{number:c5:1}} million clinical predictions](c5). The minutes do not say what period that total covers. They do not list the models either."),
P("[One use is a generative AI that reads radiologists' notes](c20) for [findings on a scan that need follow-up later](c19). [Staff then call those patients and get them the tests, with help getting an Uber ride if they need one](c21). [Parkland's innovation center also monitors the cadence and the content of AI-generated messages](c18).")]},
{"heading":"What the board accepted","paragraphs":[
P("[The board of managers voted unanimously on {{date:c3}} to accept a strategic plan](c3). [It covers fiscal years 2027 through 2031](c25). [The plan says the regulatory environment for AI is unclear and that Parkland will take a conservative approach to evaluating, deploying and monitoring it](c2). [Leaders had presented an AI strategy to the board on {{date:c4}} that favors proven technologies](c4).")]},
{"heading":"Who pays for the watching","paragraphs":[
P("[Philanthropic support helped build Parkland's oversight program](c6). [Moran and Mate wrote that Medicare payment models leave hospitals to absorb monitoring costs without dedicated funding](c22). [They say most peer institutions may lack the resources to catch a failure like the one Parkland found](c23)."),
P("[Their proposal is a monitoring commons run by federally funded coordination centers, which would track how algorithms perform across different hospitals](c24). It is a proposal in a journal and not a program that exists. How many other Texas hospitals check their AI tools after switching them on is not answered in these records.")]}],
"related":[{"id":"tx-2026-0445","label":"Parkland's strategic plan and its approach to AI"}]}
json.dump(A,open('ledger/articles/2026-12-27.json','w'),indent=1,ensure_ascii=False)
