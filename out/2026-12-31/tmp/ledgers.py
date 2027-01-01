import json,re
cap=open('out/2026-12-31/caption.txt').read().strip()
words=len(cap.split()); commas=cap.count(',')
def load(p): return json.load(open(p))
def save(p,d): open(p,'w').write(json.dumps(d,indent=1,ensure_ascii=False)+'\n')
p='ledger/carousel/topics.json'; d=load(p); k=[x for x in d if isinstance(d[x],list) and d[x] and isinstance(d[x][-1],dict)][0] if isinstance(d,dict) else None
L=d[k] if k else d; L[:]=[e for e in L if e['date']!='2026-12-31']
L.append({"date":"2026-12-31","carousel_no":112,"docket_item":"tx-2026-0464","related_items":[],
"instrument":"Texas Register of January 1st, 2027, Proposed Rules, 25 TAC Chapter 157, and Business and Commerce Code Chapter 552, read on January 1st, 2027.",
"topic":"Texas health officials proposed EMS license rules whose last of 31 application papers is a policy for telling patients when AI treats or diagnoses them. As printed, the next paragraph says the list doesn't apply to renewals, cities, counties, emergency services districts, hospitals or volunteer groups. State law already requires the provider to tell. Comments close February 1st."})
save(p,d)
p='ledger/carousel/captions.json'; d=load(p); L=d['entries']; L[:]=[e for e in L if e['date']!='2026-12-31']
w=load('out/2026-12-31/captions/winner.json')
L.append({"date":"2026-12-31","carousel_no":112,"opening_move":"the quiet decision","structure":"Ladder","closing_move":"name what happens next and when",
"first_line":cap.split('\n')[0],"words":words,"commas":commas,"commas_per_100w":round(commas/words*100,2),"chars":len(cap),"hashtags":re.findall(r'#\w+',cap),
"critic_note":"Neither candidate shipped as written. The critic rebuilt the caption on A's opening. The showrunner then cut it to the 900 character ceiling, because the caption brief had named a longer band, and dropped the year from dates in the post's own year.",
"move_note":"Stacks the filing and print dates, sets the printed exemption beside the agency's own summary, says the law stays and closes on whether the line still skips renewals at adoption."})
for key,val in(("opening_moves_recent","the quiet decision"),("structures_recent","Ladder"),("closing_moves_recent","name what happens next and when")):
    print(key,type(d.get(key)),json.dumps(d.get(key))[:300])
save(p,d); print(words,commas,len(cap)); print(d.get('_derived_note'))
import sys; sys.path.insert(0,'scripts/carousel')
import ledger_check as lc, inspect
