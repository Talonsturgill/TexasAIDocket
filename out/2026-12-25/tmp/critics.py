import json,hashlib,glob
base='out/2026-12-25'; out=[]
for n in range(1,10):
    h=hashlib.sha256(open(f'{base}/render/slide-{n:02}.png','rb').read()).hexdigest()
    m=[json.load(open(f)) for f in sorted(glob.glob(f'{base}/critiques/r*-slide-{n:02}.json'))]
    m=[d for d in m if d.get('render_sha256')==h]
    if not m: print('NO MATCH',n); continue
    d=m[-1]; out.append(d); print(n,d.get('round'),d['score'])
json.dump(out,open(f'{base}/slide_critics.json','w'),indent=1)
import statistics
s=[d['score'] for d in out]; print('median',statistics.median(s),'mean',round(sum(s)/len(s),2))
