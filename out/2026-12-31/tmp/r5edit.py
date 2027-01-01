import json,re,glob
O5="The state proposes adding a policy for telling patients about AI to the papers for an ambulance service license. It's the last of 31 items."
N5="The Department of State Health Services wants ambulance license papers to include a policy for telling patients about AI. It's the last of 31 items."
O9="Comments close 31 days after the January 1st notice. Put Comments on Proposed Rule 26R019 in the subject line. Each fence post is one day."
N9="Comments close 31 days after the January 1st notice. Mail the Rules Coordination Office, P.O. Box 13247, Mail Code 4102, Austin 78711. Name Proposed Rule 26R019. Each fence post is one day."
D='out/2026-12-31/'; R='runs/carousel/2026-12-31/'
for p in [D+'storyboard.md',R+'storyboard.md',D+'copy.json',R+'copy.json',D+'slides/slide-05.html',D+'slides/slide-09.html']+glob.glob(R+'briefs/slide-0[59].md'):
  s=open(p).read(); a=s
  if p.endswith('.json'):
    d=json.loads(s)
    d['slides']['S5']['body']=N5; d['slides']['S9']['body']=N9
    d['slides']['S9']['claims']=['c10','c46','c47']; d['slides']['S9']['cite']='c10 c46 c47'
    s=json.dumps(d,indent=1 if '\n "' in a else 2,ensure_ascii=False)+('\n' if a.endswith('\n') else '')
  else:
    s=s.replace(O5,N5).replace(O9,N9).replace('c10 c46)','c10 c46 c47)').replace("src: 'c10 c46'","src: 'c10 c46 c47'").replace('[c10, c46]','[c10, c46, c47]').replace('c10 c46\n','c10 c46 c47\n')
  print(p,a!=s,s.count(N5),s.count(N9)); open(p,'w').write(s)
p=D+'slides/slide-09.html'; s=open(p).read()
s=s.replace('left:74px; width:540px"','left:74px; width:600px"').replace("height: 150, a: 0.4 }","height: 110, a: 0.22 }"); open(p,'w').write(s)
p=D+'slides/slide-07.html'; s=open(p).read()
s=s.replace("const S = 1.55, SP = 0.262, YT = BTOP - 0.068, YB = BTOP - 0.29;","const S = 1.45, SP = 0.262, YT = BTOP - 0.046, YB = BTOP - 0.302;"); open(p,'w').write(s)
