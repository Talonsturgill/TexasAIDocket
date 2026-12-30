import json
j={"x":[
{"text":"Jaxsen Day has low vision and reads research papers by listening. UT Austin is scaling the AI workflow he built into a tool named ClearDay for faculty and staff.\n\nThe ClearDay page gives no accuracy figure and tells users to review what comes back."},
{"text":"Of 19,997 research PDFs a University of Washington study tested, 74.9 percent met none of six accessibility criteria.\n\nThat's the pile a screen reader has to get through. A UT Austin tool now tries to fix those papers one upload at a time."},
{"text":"What does a screen reader hear when it reaches a chart? Often just the word figure.\n\nAmong the PDFs whose descriptions researchers could read, 95 percent used labels like Image, Figure or Logo.","slide":6}],
"telegram":"UT Austin turns a student's AI reading workflow into a campus tool\nJaxsen Day has low vision and reads papers by listening. UT is scaling his workflow into ClearDay, open now to UT Austin faculty and staff.\nThe ClearDay page gives no accuracy figure and tells users to review what comes back.",
"bluesky":"Jaxsen Day once needed an oversized desk to read enlarged print. Now UT Austin is scaling his AI reading workflow into ClearDay, a tool for faculty and staff.\n\nThe ClearDay page gives no accuracy figure. Would you check every page it returns?",
"tiktok_title":"He built an AI way to read papers and UT is scaling it",
"pinterest":{"title":"The UT Austin student whose AI workflow makes research papers readable","description":"Jaxsen Day has low vision and relies largely on screen readers. UT Austin is scaling his AI workflow into ClearDay, a tool that turns an academic PDF into a page a screen reader can use. See what it returns and what UT has not published yet.","alt_text":"An enormous school reading desk with one huge sheet of enlarged print pouring over its front edge in a sunlit classroom","pin_title":"Whose reading needed a desk this big?","subtitle":"A UT Austin student's AI workflow is becoming a campus tool"},
"youtube":{"youtube_title":"UT Austin is scaling a student's AI workflow for reading papers","youtube_description":"Jaxsen Day has low vision and relies largely on screen readers. He built an AI workflow that finds a research paper and hands him a link. UT's team is scaling it into ClearDay, available now to UT Austin faculty and staff with a UT EID. The ClearDay page gives no accuracy figure and tells users to review what comes back."}}
json.dump(j,open("out/2026-12-29/reel/social.json","w"),indent=1)
for x in j["x"]: print(len(x["text"]))
print(len(j["bluesky"]))
