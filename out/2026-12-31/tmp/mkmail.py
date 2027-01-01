import json,re,subprocess,sys
D='out/2026-12-31/tmp/'; R='runs/carousel/2026-12-31/'
t=open(R+'RUN_RECORD.md').read(); b=t.split('gate-status:begin -->')[1]
g={m[1].strip():m[2].strip()+', '+m[3].strip() for m in re.finditer(r'^\| (.+?)\s*\| (PASS|WARN|FAIL|STALE|ABSENT)\s*\| (.*?) \|$',b,re.M)}
json.dump(g,open(D+'gates.json','w'),indent=1)
json.dump(["The deck shipped at 7.524 at the round cap, under the 8.0 bar. The art median is 7.2 and all three judges named slide 4 as the weakest frame.",
"The prompt audit can't read this runner's log format, so whether anything prompted is unmeasured. The no stall hook was armed and refused nothing.",
"CourtListener was not polled and the scanner request counts were not read, because this run has no access to either.",
"December 30th's deck was still owed on five platforms when this run started. Its Reel is being built now and goes out today.",
"Today's deck went out as the photo carousel on every platform but YouTube. Its Reel takes hours of plate rendering, so YouTube waits for it."],open(D+'degraded.json','w'),indent=1)
json.dump([],open(D+'upgrades.json','w'))
open(D+'notes.txt','w').write("""The deck is the state health department's proposal to add an AI disclosure policy to the papers an ambulance service files for a license. Comments close February 1st.

Admitted five items. Texas A&M's tablet printer, the ambulance proposal, the behavior analyst rule, Houston's Copilot pilot and the UTEP and El Paso work. Updated five more. The record holds 429 items.

The first pick was the A&M tablet printer. The repeat check refused it because two December claims files cite the same page. It stays in the record.

Round 1 of the panel found two lines in the web article that said more than their sources. Both were corrected before anything was published.

The main branch's checks were red overnight, which held the merge until this morning. The ask engine's test counted a forecast as an old peak, and PR 750 fixed it.

Nothing was upgraded tonight. Six machine items were queued and two were raised. The weekly machine pass is due and runs at 9 AM Central.
""")
s=json.load(open(R+'score.json'))['weighted_score']
sys.exit(subprocess.call(['python3','scripts/carousel/gmail_draft.py','--run','2026-12-31','--n','112','--title',open(R+'document_title.txt').read().strip(),'--score',str(s),'--gates-file',D+'gates.json','--degraded-file',D+'degraded.json','--upgrades-file',D+'upgrades.json','--notes-file',D+'notes.txt','--out',R+'gmail_payload.json']))
