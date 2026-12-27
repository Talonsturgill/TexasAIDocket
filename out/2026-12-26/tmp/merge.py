import json,sys
D='out/2026-12-26/'
r=json.load(open(D+'art_preflight.json')); a=json.load(open(sys.argv[1]))
keep={f['slide']:f for f in r['review']['frames']}
for f in a['frames']:
    if str(f['slide']) in r['frame_inputs'] and f['inputs']==r['frame_inputs'][str(f['slide'])]: keep[f['slide']]=f
r['review']['frames']=[keep[n] for n in r['selected'] if n in keep]
if len(sys.argv)>2: r['review']['decision']=sys.argv[2]
r['review']['inputs']=r['inputs']
json.dump(r,open(D+'art_preflight.json','w'),indent=2)
print('merged',sorted(keep))
