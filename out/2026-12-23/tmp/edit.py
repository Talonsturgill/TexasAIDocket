import json,sys
P="ledger/docket.json"
def load():
    d=json.load(open(P)); return d,{i["id"]:i for i in d["items"]}
def save(d): open(P,"w").write(json.dumps(d,indent=1,ensure_ascii=False)+"\n")
def claim(x,text,quote,url,title,stype="primary_official",fetched="2026-12-23"):
    n=max(int(c["id"].rsplit("-c",1)[1]) for c in x["claims"])+1
    c={"id":f'{x["id"]}-c{n}',"text":text,"verbatim_quote":quote,"source_url":url,"source_title":title,"source_type":stype,"fetched":fetched}
    x["claims"].append(c); return c
