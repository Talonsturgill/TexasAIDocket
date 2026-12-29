"""Update topics, artwork and captions for no. 109. Run after measure_shipped."""
import json,sys,re
sys.path.insert(0,'scripts/carousel'); import ledger_check as L
D='2026-12-28';N=109;R=f'runs/carousel/{D}'
def up(name,e):
    p=f'ledger/carousel/{name}.json';d=json.load(open(p));d['entries']=[x for x in d['entries'] if x['date']!=D]+[e]
    return p,d
def wr(p,d): open(p,'w').write(json.dumps(d,indent=1,ensure_ascii=False)+'\n')
wr(*up('topics',{"date":D,"carousel_no":N,"docket_item":"tx-2026-0447","related_items":[],
"instrument":"TxDOT's Texas TIM newsletter for the 2nd Quarter of 2026, TxDOT's innovation catalog page and the Texas A&M Transportation Institute's January 2024 report 0-7119-R1, read on December 28th, 2026.",
"topic":"San Antonio's freeway ramp sensors took street sweepers for wrong-way drivers, and TxDOT added AI video processing to sort the alerts. A radar test from before the AI logged 97 detections on 10 ramps and 39 percent were real. No source gives a false alert rate or a ramp count since the AI went in."}))
m=json.load(open(f'{R}/measurements.json')); art=json.load(open(f'out/{D}/tmp/artwork_entry.json'))
print('measurement keys',list(m)[:12]); art['value']=json.load(open(f'out/{D}/tmp/value.json')) if False else art.get('value',{})
wr(*up('artwork',art))
cap=json.load(open(f'{R}/copy.json'))['caption'];words=len(cap.split());body=cap
p,d=up('captions',{"date":D,"carousel_no":N,"opening_move":"the place","structure":"Clock","closing_move":"ask the one question the decision leaves open","first_line":cap.split('\n')[0],"words":words,"commas":cap.count(','),"commas_per_100w":round(100*cap.count(',')/words,2),"chars":len(cap),"hashtags":re.findall(r'#\w+',cap),"critic_note":"Candidate b won with one rewrite of its close and its opening.","move_note":"Opens on the ramps, walks the dates from 2011 to now and closes on whether a person still checks each alert."})
wr(p,d)
