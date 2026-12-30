import json
P=lambda t,*c:{"text":t,"claims":list(c)}
a={"_spec":{"version":1,"purpose":"A standalone web edition of the archived visual story.","law":"Facts resolve to the original verified claim record. A layout rebuild does not reverify reporting.","written_by":"daily"},
"section":"Universities and access",
"dek":P("[A UT Austin doctoral student built an AI workflow so research papers could be read to him](c5). [The university is scaling it into a tool](c13) and tells users to check the results.","c5","c13","c20"),
"introduction":[
P("[Jaxsen Day is {{number:c2}}](c2) and [relies largely on screen readers to get through academic articles](c1). [He was born with cerebral palsy and has low vision](c1). [In middle school his readings came as enlarged print on sheets so big he needed an oversized desk](c10).","c1","c2","c10"),
P("[UT News reports that a university team is now scaling Day's own AI workflow into a tool named ClearDay](c13). [It is available to UT Austin faculty and staff with a UT EID](c19). The launch page doesn't name students as users and gives no accuracy figure.","c13","c19","c20")],
"sections":[
{"heading":"Finding the paper, then hearing it","paragraphs":[
P("Day showed UT News the old way first. [He searched a library database with his nose nearly on the screen](c6). [The top result for a paper he knows by heart was someone else's, in Korean](c7). [His AI workflow finds the paper, routes it through the library's proxy and hands him a link](c5).","c5","c6","c7"),
P("[OpenAI's own page on Day says Texas State's disability office had sent him scanned pages with no text recognition](c27). [He learned the software himself and saw the reading order scramble until two columns merged into nonsense](c27). OpenAI makes the model he uses, so that account comes from an interested party.","c27","c4"),
P("Figures were another blank. [His screen reader would just say image](c12). Running an assigned paper through his tool told him what a figure showed.","c12")]},
{"heading":"The trouble is in the papers","paragraphs":[
P("[University of Washington researchers](c29) [tested {{number:c30}} research PDFs](c30) on [six accessibility criteria](c31). [{{number:c32:1}} percent met none of them](c32). [{{number:c33}} papers met all six, or {{number:c33:1}} percent](c33). It is a sample of published papers and not a survey of UT's library.","c29","c30","c31","c32","c33"),
P("[{{number:c35:1}} percent passed the check for figure descriptions](c35). [Of the passing papers whose descriptions the authors could read, {{number:c36}} percent used labels such as Image, Figure or Logo](c36). [The authors believe real accessibility is even lower than they report](c38).","c35","c36","c38")]},
{"heading":"What ClearDay gives back","paragraphs":[
P("[ClearDay takes PDF academic articles, lecture notes, worksheets and photos of whiteboards](c22). [It returns HTML, an Easy-Read PDF or a PDF that keeps the original layout](c24). [UT says it works best with academic articles today](c23). [A built-in report flags content that may be beyond the tool](c21).","c21","c22","c23","c24")]},
{"heading":"April's deadline","paragraphs":[
P("[UT News says a federal deadline in April {{number:c14}} requires universities to make digital content accessible](c14). [A Justice Department interim rule moved the date for governments serving {{number:c28}} or more people back by a year](c28).","c14","c28")]},
{"heading":"Who checks the result","paragraphs":[
P("[UT tells users that AI output isn't always perfect and to review it for accuracy and accessibility before sharing it](c20). [The manager of its Digital Accessibility Center says she doesn't see this level of accuracy in other tools](c16). That is her opinion and no test result comes with it.","c16","c20"),
P("[For his dissertation Day interviewed {{number:c11}} academic librarians and is now interviewing visually impaired students](c11). UT hasn't said on that page how often ClearDay gets a page wrong or who answers for it when it does.","c11","c20")]}],
"related":[{"id":"tx-2026-0455","label":"UT Austin's ClearDay document accessibility tool"},{"id":"tx-2026-0117","label":"UT Austin's rule that every syllabus state its AI policy"}]}
json.dump(a,open("ledger/articles/2026-12-29.json","w"),indent=1)
