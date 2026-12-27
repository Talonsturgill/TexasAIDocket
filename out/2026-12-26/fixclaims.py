import json,re
P='out/2026-12-26/claims.json';d=json.load(open(P));C={c['id']:c for c in d['claims']}
n=lambda s:re.sub(r'\s+',' ',s)
C['c2']['text']="Mayor Peden and Commissioner Ruvalcaba were present. Commissioner Buss was absent."
C['c4']['text']="The city grants SpaceX a 100% abatement of city property tax on its improvements from tax year 2027 through tax year 2036."
C['c5']['text']="The abatement is measured on the appraised value of improvements and tangible personal property."
C['c9']['text']="The yearly payment in lieu of taxes is $15,000,000 beginning in 2028 and rises 3 per cent a year."
C['c10']['text']="The schedule sets payments of $15,000,000 for 2028, $15,450,000 for 2029, $15,913,500 for 2030, $16,390,905 for 2031, $16,882,632 for 2032 and $17,389,111 for 2033."
C['c15']['text']="Under the Chapter 380 agreement the city pays SpaceX a yearly grant beginning with 2027 and ending with 2051. It equals the city property tax assessed and paid on the improvements and equipment."
C['c23']['text']="Nothing in the abatement agreement obligates SpaceX to construct the improvements. Building them is a condition of the abatement."
C['c27']['text']="The site is about 444 acres and lies between Boca Chica Boulevard and the Port of Brownsville."
s=C['c30'];src14=n(open('out/2026-12-26/tmp/src/packet-1214.txt').read());src9=n(open('out/2026-12-26/tmp/src/packet-1209.txt').read())
def add(i,t,q,base,src):
    if src: assert q in src,q
    c=dict(base);c.update(id=i,text=t,quote=q,note='');d['claims'].append(c)
add('c66',"SpaceX's tax team presented 500 permanent jobs at the December 9th meeting.","500 permanent jobs, with hiring preference for Cameron County residents,",s,src14)
add('c67',"SpaceX's tax team presented 5,500 construction jobs at peak.","plus 5,500 construction jobs at peak.",s,src14)
add('c68',"One person spoke in the public comment period on agenda items without a hearing.","One individual addressed the Commission on agenda items not associated with a public hearing:",s,src14)
add('c69',"One person spoke at the public hearing on the abatement guidelines.","The public hearing opened at 7:07 p.m. One individual addressed the Commission:",s,src14)
add('c70',"The abatement agreement also abates 100% of city property tax on SpaceX's equipment.","an abatement of 100% of City ad valorem taxes on the Taxable Value of any Tangible",C['c4'],src9)
add('c71',"Staff told the commission the payments are fixed dollar amounts.","that the payments are fixed dollar amounts,",s,src14)
b=dict(s);b.update(url="https://datacenterdynamics.com/en/news/cameron-county-commissioners-reject-spacex-tax-break-request-for-24bn-texas-data-center",source_type="journalism")
t=n(open([__import__('glob').glob('out/2026-12-26/tmp/src/cameron-county-commissioners-reject*.txt')][0][0]).read())
add('c72',"Data Center Dynamics reports the Cameron County Commission voted on November 17th against another meeting on SpaceX's county tax break request.","on Tuesday (17 November), the Cameron County Commission voted against having another meeting on the proposal,",b,t)
json.dump(d,open(P,'w'),indent=1,ensure_ascii=False)
