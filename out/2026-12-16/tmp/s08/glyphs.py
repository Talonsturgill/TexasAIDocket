import sys, json
sys.path.insert(0, 'scripts/site')
import truetype as T
f = T.load('Fraunces-Var.ttf')
out = {}
for d in '0123456789':
    gid = f.cmap[ord(d)]
    polys = T.flatten(f.contours(gid), steps=10)
    out[d] = {'adv': f.advance(gid), 'polys': [[[round(x,1), round(y,1)] for x,y in p] for p in polys]}
print(json.dumps({'units': f.units, 'font': 'Fraunces-Var.ttf', 'digits': out}, separators=(',',':')))
