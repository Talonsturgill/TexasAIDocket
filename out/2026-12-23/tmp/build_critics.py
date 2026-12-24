import json,hashlib,glob,re,sys
base='out/2026-12-23'
out=[]
for n in range(1,10):
    png=f'{base}/render/slide-{n:02d}.png'
    h=hashlib.sha256(open(png,'rb').read()).hexdigest()
    best=None
    for f in sorted(glob.glob(f'{base}/critiques/r*-slide-{n:02d}.json')):
        c=json.load(open(f))
        if c.get('render_sha256')==h:
            r=int(re.search(r'/r(\d+)-',f).group(1))
            if best is None or r>best[0]: best=(r,c)
    if not best: sys.exit(f'frame {n}: no critique bound to current png')
    r,c=best
    e={k:c[k] for k in ('slide','score','points','fixes','verdict')}
    e['render_sha256']=h; e['round']=r
    out.append(e); print(n,r,c['score'],c['verdict'])
json.dump(out,open(f'{base}/slide_critics.json','w'),indent=1)
