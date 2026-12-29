import json
P=lambda t,*c:{"text":t,"claims":list(c)}
a={"_spec":{"version":1,"purpose":"A standalone web edition of the archived visual story.","law":"Facts resolve to the original verified claim record. A layout rebuild does not reverify reporting.","written_by":"daily"},
"section":"Roads and policing",
"dek":P("[San Antonio's ramp sensors kept mistaking street sweepers for wrong-way drivers](c26). [TxDOT now uses AI to sort the alerts](c10) and publishes no count of how well it works.","c26","c10"),
"introduction":[
P("[TxDOT has put warning equipment on {{number:c1}} freeway exit ramps around San Antonio](c1) to catch people driving the wrong way. [Within the past two years the program began using artificial intelligence in its video processing](c10). The aim is to set aside anything that isn't a wrong-way driver and send an alert only when the danger is real.","c1","c10"),
P("The change comes from TxDOT's own Texas TIM newsletter, in an article by a Texas A&M Transportation Institute researcher. [The state's innovation catalog says the AI improves reliability and reduces false alerts](c19). Neither page gives a false alert rate. Neither says how many ramps have the AI.","c10","c19")],
"sections":[
{"heading":"What the sensors were catching","paragraphs":[
P("A field test shows why the alerts needed sorting. [The institute studied radar detectors on Interstate 35 that were installed in fall 2019](c21), before the AI was added. [On ten exit ramps they logged {{number:c25:2}} events between March 2021 and June 2022](c25).","c21","c25"),
P("[Real wrong-way drivers made up {{number:c27}} percent of them](c27). [Another {{number:c26}} percent were vehicles moving toward the sensor that were not wrong-way drivers. They included maintenance vehicles, mainly street sweepers](c26). [False calls were {{number:c28}} percent](c28). [The last three percent were pedestrians and bicyclists and animals, mainly birds](c29).","c27","c26","c28","c29"),
P("Those ten ramps were the better behaved ones. [The researchers dropped any ramp where more than a quarter of the calls were false for no known reason](c23). They said recalibration could fix those sites. The test describes the older radar and says nothing about how the AI performs.","c23","c21")]},
{"heading":"Two kinds of ramp","paragraphs":[
P("[About {{number:c2}} ramps have WRONG WAY signs bordered with LED lights that flash all night](c2). [They cost about {{money:c3}} a ramp](c3). [The newsletter cites research finding that the signs alone cut wrong-way driving by about {{number:c4}} percent](c4).","c2","c3","c4"),
P("[Another {{number:c5}} ramps have radar, thermal or optical detectors](c5) at [about {{money:c6}} a ramp](c6). [When one goes off, the TransGuide traffic center alerts TxDOT operators and San Antonio police, who work together to find and stop the driver](c7). [The district has said its ramp detectors treat any vehicle coming at the sensor as a wrong-way driver, police and maintenance crews included](c17).","c5","c6","c7","c17")]},
{"heading":"Why the program exists","paragraphs":[
P("[San Antonio Police Officer Stephanie Brown was killed by an intoxicated wrong-way driver in March 2011 while answering a 911 call](c12). The multi-agency program began after that. [San Antonio's records show wrong-way events usually come at night, especially after bars close at 2:00 a.m.](c13)","c12","c13")]},
{"heading":"Who checks the machine","paragraphs":[
P("[The institute's January 2024 report concluded that staff must still review each event before a response can begin](c37), however accurate the detector. [A different camera system it tested used outside reviewers to screen alerts](c33) and [still produced false calls](c36).","c37","c33","c36"),
P("The newsletter doesn't say whether a person at TransGuide reviews what the AI lets through or what it sets aside. TxDOT's two pages print no count of the mistakes of either kind since the AI went in.","c10","c19")]}],
"related":[{"id":"tx-2026-0447","label":"San Antonio's AI screening of wrong-way driver alerts"}]}
json.dump(a,open('ledger/articles/2026-12-28.json','w'),indent=1)
