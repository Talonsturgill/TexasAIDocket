import json,urllib.request,urllib.error
from concurrent.futures import ThreadPoolExecutor
D='2026-12-28'
raw=open('ledger/docket.json').read(); d=json.loads(raw); items=d['items'] if isinstance(d,dict) else d
I={i['id']:i for i in items}
UA="TexasAIDocket/1.0 re-verification (+https://texasaidocket.com)"
def code(h):
    try: return urllib.request.urlopen(urllib.request.Request(f'https://{h}/robots.txt',headers={'User-Agent':UA}),timeout=25).status
    except urllib.error.HTTPError as e: return e.code
    except Exception as e: return 'no answer'
hs=sorted({h for i in items if i.get('unreachable') for h in i['unreachable']['hosts']})
with ThreadPoolExecutor(8) as ex: C=dict(zip(hs,ex.map(code,hs)))
R={r[0]:r for r in json.load(open('out/2026-12-28/tmp/remeasure.json'))}
print(C)
opened=[]
for i in items:
    u=i.get('unreachable')
    if not u: continue
    parts=[];ok=True
    for h in u['hosts']:
        rb=R[h][2]
        refuses= rb is not None and any(not all(v[:2]) for v in rb.values())
        if refuses: parts.append(f"{h} still refuses this project in robots.txt")
        elif C[h]!=200: parts.append(f"{h} answered {C[h]} to the project's agent on robots.txt" if C[h]!='no answer' else f"{h} gave no answer to the project's agent")
        else: ok=False; opened.append((i['id'],h))
    if ok:
        u['checked']=D; u['note']+=f" Re-measured {D}, "+", and ".join(parts)+". Nothing was routed around."
print('OPEN?',opened)
def note(id,t,stamp=False,checked=False):
    h=I[id]['history']
    if h and h[-1]['date']==D: h[-1]['note']=t
    else: h.append({'date':D,'note':t})
    if stamp: I[id]['last_verified']=D
note('tx-2026-0044',"Angelina County's minutes still carry the resolution asking lawmakers for authority over data centers. The two news accounts of the vote are closed to rereading.")
note('tx-2026-0046',"Carson County's phased abatement with Fermi America reads as it did in the cooperative's account and the federal filing. One local news account is closed to rereading.")
note('tx-2026-0061',"San Marcos still shows data centers as ineligible citywide on the city's own page. One news account of the split vote is closed to rereading.")
note('tx-2026-0071',"The comptroller's file on the Terafab school tax limitation is unchanged. The governor's announcement is closed to rereading, so the grant rests on its earlier reading.")
note('tx-2026-0092',"Both matched awards, to UT San Antonio and to Texas A&M, are still listed by the National Science Foundation as made.")
note('tx-2026-0128',"The account of Brownsville considering a pause on data centers still reads the same. The city's own page is closed to rereading.")
note('tx-2026-0171',"The Tribune still carries the governor's directive on the water use survey as described. The governor's own release is closed to rereading.")
note('tx-2026-0419',"The final order is unchanged, and the certification duty for court filings is still set to begin with the new year.")
note('tx-2026-0438',"SEG Solar's announcement of the Tomball factory reads the same. The plant is still a plan rather than a building.")
note('tx-2026-0437',"HHSC's program sheet still lists the application window as open, with the same close date and the same membership rule for networks.",True)
note('tx-2026-0032',"Killeen's posted agenda still lists the permit hearing as described. One news account of the commission's vote is closed to rereading.",True)
note('tx-2026-0027',"Taylor's signed council minutes and its agenda packet still show the amended Compal agreement approved without dissent.",True)
note('tx-2026-0028',"The Community Impact account of Hays County's water protection resolution still reads as quoted. A second account is closed to rereading.",True)
note('tx-2026-0203',"Taylor's own project page still lists the setbacks, noise limits and cooling rules as quoted, and a news account still reports the council's approval. The city's earlier notice is no longer posted.")
note('tx-2026-0225',"The company release on the Grand Prairie machining cell could not be reread. The state construction filing and Hadrian's own page still read as quoted.")
note('tx-2026-0170',"Whether Hays County adopted a policy on AI in surveillance is still unconfirmed.")
note('tx-2026-0042',"Young County's action on the Project Saltworks application is still unconfirmed.")
for id,t in {'tx-2026-0088':"The Brazos County assignment of the RELLIS data center agreement rests on its earlier reading, because the county site stays closed to rereading.",
'tx-2026-0036':"Guadalupe County's vote to end its plate reader contract rests on its earlier reading.",
'tx-2026-0043':"Archer County's denial of the tax abatement rests on its earlier reading.",
'tx-2026-0045':"The Lubbock County resolution rests on its earlier reading.",
'tx-2026-0055':"Conroe's vote on the plate reader ballot question rests on its earlier reading.",
'tx-2026-0073':"The two House hearings rest on their earlier reading.",
'tx-2026-0097':"The state's AI training requirement rests on its earlier reading.",
'tx-2026-0113':"The state technology agency's account of how it is carrying out the new laws rests on its earlier reading.",
'tx-2026-0180':"Leander's decision to stop paying for its plate reader contract rests on its earlier reading.",
'tx-2026-0029':"The Williamson County grant to Compal rests on its earlier reading.",
'tx-2026-0181':"The Houston oil producer's stake in an AI vendor rests on its earlier reading."}.items(): note(id,t)
ind=1 if raw.startswith('{\n "') or raw.startswith('[\n {') else 2
open('ledger/docket.json','w').write(json.dumps(d,indent=ind,ensure_ascii=False)+('\n' if raw.endswith('\n') else ''))
