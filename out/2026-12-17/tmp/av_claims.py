import json,re,glob
def norm(s): return re.sub(r'\s+',' ',s.replace('\u2019',"'")).strip()
B="https://www.txdmv.gov/sites/default/files/body-files/"
src={'1029':(B+"AV_Program_Report_10292026.pdf",'*10292026*'),'1116':(B+"AV_Program_Report_11162026.pdf",'*11162026*'),
     '1201':(B+"AV_Program_Report_12012026.pdf",'*12012026*'),'1214':(B+"AV_Program_Report_12142026.pdf",'*12142026*'),
     'prog':("https://www.txdmv.gov/AVprogram",'avprogram*'),'chap':(B+"Chap_220_Final_-_Adopt.pdf",'chap_220*')}
T={k:norm(open(glob.glob('out/2026-12-17/tmp/src/'+g+'.txt')[0]).read()) for k,(u,g) in src.items()}
pretty={'1029':'October 29th','1116':'November 16th','1201':'December 1st','1214':'December 14th'}
deck=json.load(open('out/2026-12-17/claims.json')); deck['claims']=[c for c in deck['claims'] if int(c['id'][1:])<100]
new=[]; n=[100]
def add(k,quote,text,title):
    assert norm(quote) in T[k], (k,quote)
    n[0]+=1; cid=f"c{n[0]}"
    new.append({"id":cid,"text":text,"quote":quote,"url":src[k][0],"source_type":"primary_official","retrieved":"2026-12-17","confidence":"high","title":title})
    return cid
for k in ['1029','1116','1201','1214']:
    t=f"TxDMV company and vehicle summary report, data as of {pretty[k]}, 2026"
    mmddyyyy=f"{k[:2]}/{k[2:]}/2026"
    add(k,f"Company and Vehicle Summary Report Data as of: {mmddyyyy}",f"The TxDMV report carries data as of {pretty[k]}, 2026.",t)
    m=re.search(r"Total Companies: (\d+) Total Automated Vehicles: [\d,]+",T[k]); add(k,m.group(0),f"The {pretty[k]} report lists {m.group(1)} authorized companies.",t)
    m=re.search(r"Total Automated Vehicles: ([\d,]+)",T[k]); add(k,m.group(0),f"The {pretty[k]} report lists {m.group(1)} automated vehicles in total.",t)
    m=re.search(r"Tesla Robotaxi, LLC dba Tesla Robotaxi, LLC ([\d,]+)",T[k]); add(k,m.group(0),f"The {pretty[k]} report lists Tesla Robotaxi with {m.group(1)} automated vehicles.",t)
    m=re.search(r"Waymo LLC dba Waymo LLC ([\d,]+)",T[k]); add(k,m.group(0),f"The {pretty[k]} report lists Waymo with {m.group(1)} automated vehicles.",t)
# every other company line of Dec 14
t14="TxDMV company and vehicle summary report, data as of December 14th, 2026"
lines=[("Aurora Operations Inc. dba Aurora 91","Aurora"),("Aurora 91 Avride 344","Avride"),("Bot Auto TX Inc. 13","Bot Auto"),
("Fountainhead Logistics LLC dba Atlas Energy Solutions 38","Atlas Energy Solutions"),("Gatik AI Incorporated 64","Gatik"),
("International Transport Eng 7","International Transport Engineering"),("Kodiak Robotics Inc. 36","Kodiak"),("May Mobility Inc. 22","May Mobility"),
("Mobility Inc. 22 MOIA America 12","MOIA America"),("Nuro Inc. dba Nuro 47","Nuro"),("Nuro 47 PlusAI Inc. 12","PlusAI"),("PlusAI Inc. 12 Stack Opco LLC 31","Stack"),
("Torc Robotics Inc. 32","Torc"),("Volvo Autonomous Solutions US, LLC 1","Volvo Autonomous Solutions"),("Waabi Logistics Inc. 13","Waabi"),("Waymo LLC 1,535 Zoox, Inc. 85","Zoox")]
for q,name in lines:
    num=q.split()[-1]; add('1214',q,f"The December 14th report lists {name} with {num} automated {'vehicle' if num=='1' else 'vehicles'}.",t14)
assert "Volvo" not in T['1201']
pt="TxDMV Automated Motor Vehicle Authorization Program page"
add('prog',"All companies operating automated vehicles commercially on or after May 28, 2026, are required to maintain an active authorization with TxDMV.","All companies running automated vehicles commercially in Texas on or after May 28th, 2026 must hold an active TxDMV authorization.",pt)
add('prog',"No fees are required for an authorization to operate automated vehicles. Authorizations do not expire and are valid until revoked by the department.","The authorization costs no fee and does not expire until the department revokes it.",pt)
add('prog',"The operation of an automated motor vehicle is considered to endanger the public when the operation has resulted, or is likely to result, in serious bodily injury as defined by Section 1.07, Texas Penal Code.","TxDMV treats an automated vehicle operation as endangering the public when it has resulted, or is likely to result, in serious bodily injury.",pt)
add('prog',"The department is unlikely to take administrative enforcement action in cases that do not meet this standard as defined by Texas Penal Code, Section 1.07.","Below that standard, TxDMV says it is unlikely to take administrative enforcement action.",pt)
ct="TxDMV adopted rules, Chapter 220, responses to comments"
add('chap',"including crash history and proof of community stakeholder coordination, and to make information about","The City of Dallas asked TxDMV to require safety documentation including crash history.",ct)
add('chap',"require authorization holders to submit crash history or proof of community stakeholder coordination","TxDMV answered that the Transportation Code does not allow it to require authorization holders to submit crash history.",ct)
ids={c['id'] for c in deck['claims']}
assert not ids & {c['id'] for c in new}
deck['claims']+=new
json.dump(deck,open('out/2026-12-17/claims.json','w'),indent=1,ensure_ascii=False)
print(len(new), new[0]['id'], new[-1]['id'])
json.dump(new,open('out/2026-12-17/tmp/av_new_claims.json','w'),indent=1)
