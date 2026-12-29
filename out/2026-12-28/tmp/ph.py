import json,sys,subprocess
p='out/2026-12-28/run_state.json';s=json.load(open(p))
a,*paths=sys.argv[2:] or ['']
for ph in sys.argv[1].split(','): s['phases'][ph]={'status':'done','artifacts':sys.argv[2:]} 
json.dump(s,open(p,'w'),indent=1)
subprocess.run(['python3','scripts/shared/checkpoint.py','save','2026-12-28','--phase',sys.argv[1].split(',')[-1]])
