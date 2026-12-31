import json,re
p='ledger/docket.json'; d=json.load(open(p)); its=d['items'] if isinstance(d,dict) else d
D='2026-12-30'
for i in its:
    if i['id'] in('tx-2026-0105','tx-2026-0249'):
        for h in i['history']:
            if h['date']==D: print(i['id'],h); h['note']=h['note'].replace('this item','the decision')
    if i['id']=='tx-2026-0057':
        u='https://www.tceq.texas.gov/agency/decisions/hearings/public-meeting-fermi-equipment-holdco-llc-183462-psdtx1704-and-ghgpsdtx271-1'
        i['title']="TCEQ sets a January 4th public meeting in Panhandle on Fermi Equipment Holdco's new air permits"
        i['summary']="The Texas Commission on Environmental Quality will hold a public meeting at 7:00 PM on January 4th, 2027 at the Panhandle High School Auditorium. It concerns proposed new air quality permits for Fermi Equipment Holdco, LLC. The agency had canceled the first meeting set for August 24th, 2026 and said it would be rescheduled. The application covers a state new source review permit plus prevention of significant deterioration and greenhouse gas PSD permits for an electric generation facility. The site is in Carson County in the Texas Panhandle, which sits outside ERCOT."
        i['key_dates'].insert(0,dict(date='2027-01-04',kind='hearing',note='rescheduled public meeting, 7:00 PM Central, Panhandle High School Auditorium'))
        i['public_access'].update(how="Speak at the public meeting at 7:00 PM on January 4th, 2027 at the Panhandle High School Auditorium, 106 W 11th St in Panhandle. Written comments go to the TCEQ Office of the Chief Clerk at P.O. Box 13087 in Austin. Use mail code MC-105 and postal code 78711-3087. Comments may also be filed electronically before the public comment period closes.",url=u)
        t="Public Meeting: Fermi Equipment Holdco, LLC | TCEQ"
        n=len(i['claims'])
        for k,(a,q) in enumerate([("TCEQ will hold a public meeting on the three permits.","The TCEQ will hold a public meeting on Fermi Equipment Holdco, LLC's proposed Air Quality Permit 183462"),("The date and time.","Jan 04, 2027 from 07:00 PM"),("The place.","Panhandle High School Auditorium, 106 W 11th St, Panhandle, 79068, Carson")]):
            i['claims'].append(dict(text=a,verbatim_quote=q,source_url=u,source_title=t,source_type='primary_official',fetched=D,id=f"tx-2026-0057-c{n+1+k}"))
        i['history'].append(dict(date=D,note="The Carson County public meeting is back on. TCEQ posted a new notice for January 4th, 2027 at 7:00 PM at the Panhandle High School Auditorium. The first one, set for August 24th, had been canceled."))
        i['last_verified']=D
s=open(p,encoding='utf8').read(); 
open(p,'w',encoding='utf8').write(json.dumps(d,indent=1,ensure_ascii=False)+('\n' if s.endswith('\n') else ''))
