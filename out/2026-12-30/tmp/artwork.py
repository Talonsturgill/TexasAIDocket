import json
D='2026-12-30';m=json.load(open(f'runs/carousel/{D}/measurements.json'))
L=[round(float(f.get('median_L') if isinstance(f,dict) else f),1) for f in (m['per_frame'] if isinstance(m['per_frame'],list) else m['per_frame'].values())]
import statistics
e={"date":D,"carousel_no":111,"written_from":"the slide critics' scores, the panel's cards and the shipped renders.",
"register":"BESPOKE, LOOK V2 win tone, a warning before the alarm in butter, turquoise, red oxide and cobalt. A chrome kettle on a gas range with a pink curl before the steam (1), a lit flare over a bayou marsh at dusk (2), a strip chart recorder with a pink pennant pinned before the dip (3), a rail crossing with lit ties counted to the horizon (4), a silver pipe folded over a marsh with pink bays (5), a worn red valve wheel with two pink tags (6), two coke drums cut open beside a bar of lamps (7), a blank school slate with five ruled rows on a bayou porch, a far flare behind it (8), an empty operator's chair before a curved wall of cream alarm windows (9).",
"structural_laws":[],
"techniques":["chrome that reflects a kitchen built only for its cube camera","a flare flame on a spine with its own light on the water","chart paper cut with sprocket holes in its alpha","railroad ties lit one a minute from FIG","pipe bays sleeved from the tenth on","worn paint patches cut to bare iron with rust edges","coke cut open to show a drill channel","empty slate rows counted from FIG.events","a kettle seated on raised grate fingers over blue flame cones","instanced alarm windows on a curved wall"],
"value":{"note":"Measured by measure_shipped.py into measurements.json off the shipped renders.","per_frame_median_L":L,"deck_median_L":round(statistics.median(L),1),"max_adjacent_delta":round(max(abs(a-b) for a,b in zip(L,L[1:])),1)},
"accent":{"hex":"#FF2E88","name":"signal pink","frames":[1,3,4,5,6],"note":"a warning raised before the alarm"},
"ground":{"hex":"#0E8FA8","note":"Turquoise, cobalt and warm brick, no dark field."}}
p='ledger/carousel/artwork.json';d=json.load(open(p));d['entries']=[x for x in d['entries'] if x['date']!=D]+[e]
raw=open(p).read();ind=len(raw.split('\n')[1])-len(raw.split('\n')[1].lstrip())
open(p,'w').write(json.dumps(d,indent=ind,ensure_ascii=False)+'\n');print(L,e['value'])
