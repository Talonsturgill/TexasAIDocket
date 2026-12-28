import json,re,glob
R=[("Parkland's innovation center told its board that 19 AI models are in use.","Parkland's board heard that 19 AI models are deployed."),
("Parkland suspended the tool, called in the developer and made a fix.","Parkland suspended the tool, consulted the developer and made a fix."),
("Another tool flags patients at risk of getting worse.","A tool flags patients at risk of getting worse."),
("They tested it on kids. It worked.","They rechecked it for kids. It worked."),]
def ap(s):
    n=0
    for a,b in R:
        for x,y in((a,b),(a.replace("'","&#39;"),b),(a.replace("'","&rsquo;"),b),(a.replace("'","\\'"),b.replace("'","\\'"))):
            n+=s.count(x); s=s.replace(x,y)
    return s,n
for p in ['out/2026-12-27/copy.json','out/2026-12-27/work/gen.py']+sorted(glob.glob('out/2026-12-27/slides/slide-0[157].html')):
    s,n=ap(open(p).read()); open(p,'w').write(s); print(p,n)
p='out/2026-12-27/copy.json';d=json.load(open(p))
d['first_comment']='\n'.join(l for l in d['first_comment'].split('\n') if '(c4)' not in l)
d['slides']['S1']['claims']=['c5','c26']; print(d['slides']['S1'],d['slides']['S4']['claims'])
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
