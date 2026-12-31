import json
W=json.load(open('out/2026-12-30/captions/winner.json'));cap=open('out/2026-12-30/caption.txt').read()
p='ledger/carousel/captions.json';d=json.load(open(p))
d['entries']=[e for e in d['entries'] if e['date']!='2026-12-30'];E=d['entries']
d['opening_moves_recent']=[e['opening_move'] for e in E[-6:]];d['structures_recent']=[e['structure'] for e in E[-3:]];d['closing_moves_recent']=[e['closing_move'] for e in E[-1:]]
b=cap.rsplit('\n',1);w=len(b[0].split());c=b[0].count(',')
E.append({'date':'2026-12-30','carousel_no':111,'opening_move':W['opening_move'],'structure':W['structure'],'closing_move':W['closing_move'],'first_line':W['first_line'],'words':w,'commas':c,'commas_per_100w':round(100*c/w,2),'chars':len(cap),'hashtags':b[1].split(),'critic_note':'Neither candidate shipped as written. The critic rewrote A and the showrunner replaced its first line, which no claim supported.','move_note':'Sets the warning ahead of the alarm, turns on the dropped model and closes on who outside the company grades it.'})
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False);open(p,'a').write('\n')
p='ledger/carousel/topics.json';d=json.load(open(p));k=[k for k in d if isinstance(d[k],list) and d[k] and 'carousel_no' in d[k][-1]][0]
d[k]=[e for e in d[k] if e['date']!='2026-12-30']
d[k].append({'date':'2026-12-30','carousel_no':111,'docket_item':'tx-2026-0458','related_items':[],'instrument':"TotalEnergies' release of November 11th, 2025 and Control Global's account of June 11th, 2026, labeled Sponsored, read on December 30th, 2026.",'topic':"TotalEnergies' Port Arthur refinery pilots a Honeywell AI that warns coker operators before an alarm. The company says it forecast five potential events an average of 12 minutes ahead. Operators acted on at least two alerts, a drum level model that scored 75 percent was dropped, and no outside test is reported."})
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False);open(p,'a').write('\n')
