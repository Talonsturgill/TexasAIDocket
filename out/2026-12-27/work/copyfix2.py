import json,glob
D='out/2026-12-27/'
R=[("Somebody was on duty and saw it","Parkland's own checks caught it"),
("Parkland checks its AI after it goes live, and that is how the change was caught. Each lit window","Its monitoring flagged the shift and a review found a real problem. Each lit window"),
("Parkland suspended the tool, consulted the developer and made a fix.","Parkland temporarily suspended the tool, consulted the developer and made a fix."),
("a failure this quiet. Ask yours who checks its AI.","a failure this quiet. The public may speak at Parkland's board meetings. Ask who checks the AI."),
("Parkland suspended that tool and made a fix before turning it back on.","STAT reported that Parkland temporarily suspended that tool and made a fix before turning it back on."),
("because somebody checks its AI after it goes live","because it keeps checking its AI after it goes live"),
("c1 c6 c8","c1 c6 c8 c9"),("c6 c23","c6 c23 c27")]
def ap(s,esc=False):
    n={}
    for i,(a,b) in enumerate(R):
        for x,y in {(a,b),(a.replace("'","\\'"),b.replace("'","\\'"))}:
            k=s.count(x)
            if k and not(i>=6 and y in s): s=s.replace(x,y); n[i]=k
    return s,n
for p in ['copy.json','work/gen.py','caption.txt','reel/social.json']+['slides/slide-04.html','slides/slide-05.html','slides/slide-09.html']:
    s,n=ap(open(D+p).read()); open(D+p,'w').write(s); print(p,n)
c=json.load(open(D+'claims.json'))
if not any(x['id']=='c27' for x in c['claims']):
    c['claims'].append({"id":"c27","text":"Members of the public may speak at Parkland Board meetings.","quote":"Members of the public may speak at Parkland Board meetings.","url":"https://www.parklandhealth.org/board-of-managers","source_title":"Parkland Health, Board of Managers page","source_type":"primary_official","retrieved":"2026-12-28","confidence":"high","speaker":"Parkland, its board page","item_id":"tx-2026-0445"})
    json.dump(c,open(D+'claims.json','w'),indent=1,ensure_ascii=False)
d=json.load(open(D+'copy.json'))
d['slides']['S4'].update(claims=['c1','c6','c8','c9'],cite='c1 c6 c8 c9'); d['slides']['S9'].update(claims=['c6','c23','c27'],cite='c6 c23 c27')
f=d['first_comment'].replace("(c8 c10","(c8 c9 c10")
if 'c27' not in f:
    f=f.replace("The full record is at","Parkland's board page says members of the public may speak at its meetings (c27). https://www.parklandhealth.org/board-of-managers\nThe full record is at")
d['first_comment']=f
d['concerns']=[x for x in d.get('concerns',[]) if 'STAT' not in str(x) or 'arried' not in str(x)]
json.dump(d,open(D+'copy.json','w'),indent=1,ensure_ascii=False)
