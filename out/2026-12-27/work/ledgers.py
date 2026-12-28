"""Appends the December 27th entries to the three carousel ledgers. Counts are measured here."""
import json,re,sys
sys.path.insert(0,'scripts/carousel')
D='2026-12-27'; cap=open(f'out/{D}/caption.txt').read()
def load(n): return json.load(open(f'ledger/carousel/{n}.json'))
def save(n,d): open(f'ledger/carousel/{n}.json','w').write(json.dumps(d,indent=1,ensure_ascii=False)+"\n")
t=load('topics'); no=max(e['carousel_no'] for e in t['entries'] if e['date']!=D)+1
def put(d,e): d['entries']=[x for x in d['entries'] if x['date']!=D]+[e]
put(t,{"date":D,"carousel_no":no,"docket_item":"tx-2026-0445","related_items":[],
"instrument":"Parkland Health Strategic Plan for fiscal years 2027 to 2031, the Dallas County Hospital District board minutes of September 23rd and October 28th, 2026, a JAMA Health Forum viewpoint and a STAT report of December 14th, 2026, read on December 27th, 2026.",
"topic":"Parkland Health in Dallas checks its AI after it goes live. It caught a vendor update that altered an algorithm's outputs and an adult deterioration tool used on a child. Its board accepted a plan with a conservative approach to AI. The accounts name no tool, vendor or date and report no harm."})
save('topics',t)
m=json.load(open(f'runs/carousel/{D}/measurements.json')) if len(sys.argv)>1 else {}
a=load('artwork'); print(json.dumps(m)[:600])
V={"note":"Measured by measure_shipped.py into measurements.json off the shipped renders."}
if m: V.update(per_frame_median_L=m['arc'],deck_median_L=m['deck_median_L'],max_adjacent_delta=m['max_adjacent_step_L'])
e={"date":D,"carousel_no":no,"written_from":"the slide critics' bound scores, the panel's cards and the shipped renders.","register":open(f'out/{D}/work/register.txt').read().strip(),"structural_laws":[],
"techniques":json.load(open(f'out/{D}/work/techniques.json')),"value":V,
"accent":{"hex":"#4FC79A","name":"signal_open","frames":[3,5,6],"note":"an AI tool that Parkland's monitoring caught"},"ground":{"hex":"#6B2FA0","note":"Dallas at dusk, violet sky over coral and turquoise."}}
put(a,e); save('artwork',a)
c=load('captions'); w=len(cap.split()); cm=cap.count(',')
put(c,{"date":D,"carousel_no":no,"opening_move":"the two things","structure":"Ladder","closing_move":"name what is still not public, and how big that is","first_line":cap.split('\n')[0],"words":w,"commas":cm,"commas_per_100w":round(100*cm/w,2),"chars":len(cap),"hashtags":re.findall(r'#\w+',cap),"critic_note":"Candidate b won. Both drafts ran about 1,900 characters and the critic cut b to the band.","move_note":"Opens on who the tool was built for and who it was used on, climbs to the second catch, closes on the count no source gives."})
import ledger_check
from pathlib import Path
W=ledger_check.windows(Path('knowledge/carousel/CAPTION_CRAFT.md').read_text()); print(W)
prev=[x for x in c['entries'] if x['date']<D]
for f,k in(('opening_move','opening_moves_recent'),('structure','structures_recent'),('closing_move','closing_moves_recent')):
    if f in W: c[k]=[x.get(f) for x in prev[-W[f]:]]
save('captions',c); print(no,w,cm,len(cap))
