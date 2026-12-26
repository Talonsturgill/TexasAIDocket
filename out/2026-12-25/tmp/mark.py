import json,sys
p="out/2026-12-25/run_state.json"; d=json.load(open(p))
for k in sys.argv[1].split(","): d["phases"][k]="done "+(sys.argv[2] if len(sys.argv)>2 else "")
json.dump(d,open(p,"w"),indent=1)
