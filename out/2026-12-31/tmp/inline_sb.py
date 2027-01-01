import re,json
p='out/2026-12-31/storyboard.md'; s=open(p).read()
s=re.sub(r'^claims:\n((?:- .*\n)+)',lambda m:'claims: ['+', '.join(x[2:].strip() for x in m.group(1).strip().split('\n'))+']\n',s,flags=re.M)
s=re.sub(r'^(  (?:hook|dek)): (?!["\'])(.*)$',lambda m:m.group(1)+': '+json.dumps(m.group(2)),s,flags=re.M)
open(p,'w').write(s); open('runs/carousel/2026-12-31/storyboard.md','w').write(s)
