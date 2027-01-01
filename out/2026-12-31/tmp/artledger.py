import json,re,statistics as st
p='ledger/carousel/artwork.json'; d=json.load(open(p))
L=[float(x) for x in re.findall(r'slide-0\d\.png\s+median L\*\s+([\d.]+)',open('out/2026-12-31/tmp/g.value.log').read())]; assert len(L)==9
e={"date":"2026-12-31","carousel_no":112,"written_from":"the slide critics' scores, the panel's cards and the shipped renders.",
"register":"BESPOKE, LOOK V2 explainer tone in cobalt, cerulean, mint and peach with one ember orange line for being told. The open back of an ambulance at first light (1), a wristband coiled on linen with one tick a day (2), the patient's own view over their knees to the rear doors (3), an open book of heart monitor pads, clipped and bare (4), a fat license packet with one orange tab before a half raised bay door (5), toy ambulances parked on a plywood Texas (6), seven keys on a honey board with one orange tag (7), a consent form and a pen among wooden toys (8), a mailbox and a counted fence line (9).",
"structural_laws":[],
"techniques":["a closed underbody with a rubber bumper and a warm pool on the road","a ruler of 365 raised ticks along a coiled vinyl band","a wool throw draped over two knees","two hundred pads in one relief book, clips counted from FIG","31 index tabs stepped down a fanned packet","745 instanced toys on a wide low lens","a key board turned 32 degrees with raking shadows","painted wood grain blocks","31 fence posts on a curving road"],
"value":{"note":"Measured by value_register.py off the final renders.","per_frame_median_L":L,"deck_median_L":st.median(L),"max_adjacent_delta":round(max(abs(a-b) for a,b in zip(L,L[1:])),1)},
"accent":{"hex":"#FF5A1F","name":"ember orange","frames":[2,3,5,7],"note":"the line that says a patient must be told"},
"ground":{"hex":"#1E5FD6","note":"Cobalt and cerulean with warm wood and linen, no dark field."}}
d['entries']=[x for x in d['entries'] if x['date']!='2026-12-31']+[e]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
