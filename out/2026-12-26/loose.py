import json,re,html,subprocess,sys,unicodedata
from concurrent.futures import ThreadPoolExecutor
D=json.load(open("ledger/docket.json"));items=D["items"] if isinstance(D,dict) else D
I={x["id"]:x for x in items}
ids=sys.argv[1:]
def n(s):
    s=html.unescape(s);s=unicodedata.normalize("NFKC",s)
    s=s.translate(str.maketrans({"\u2019":"'","\u2018":"'","\u201c":'"',"\u201d":'"',"\u2013":"-","\u2014":"-","\u00ad":""}))
    s=re.sub(r"\\[nrt]"," ",s);return re.sub(r"[^a-z0-9$%.]+","",s.lower())
urls={c["source_url"] for i in ids for c in I[i]["claims"]}
def get(u):
    r=subprocess.run(["python3","scripts/shared/fetch_doc.py",u],capture_output=True,text=True,timeout=100)
    m=re.findall(r"(out/\S+\.txt)",r.stdout+r.stderr)
    t=open(m[-1],errors="ignore").read() if m else ""
    return u,(r.returncode,t,(r.stdout+r.stderr)[:160].replace("\n"," "))
with ThreadPoolExecutor(8) as ex: P=dict(ex.map(get,urls))
for i in ids:
    print(i,I[i]["status"],"|",I[i]["title"][:90])
    for c in I[i]["claims"]:
        rc,t,o=P[c["source_url"]];q=c["verbatim_quote"]
        ok=n(q) in n(t) if t else None
        print("  ",c["id"].split("-")[-1],rc,"OK" if ok else ("MISSING" if t else "NOTEXT "+o[:110]),"" if ok else q[:160])
