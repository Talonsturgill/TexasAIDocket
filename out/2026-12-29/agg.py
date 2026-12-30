import json
F={k:v for k,v in json.load(open('out/2026-12-29/figures.json')).items() if k!='_note'}
C={c['id']:c for c in json.load(open('out/2026-12-29/claims.json'))['claims']}
A=[]
def q(phrase,slide,val,cid,quote,kind='count'):
    assert quote in C[cid]['quote'],(cid,quote,C[cid]['quote'])
    A.append(dict(phrase=phrase,slide=slide,kind=kind,value=val,claim_ids=[cid],quoted_from=cid,quote=quote))
def m(phrase,slide,val,cids,members=None,basis=None,by=None,kind='count'):
    d=dict(phrase=phrase,slide=slide,kind=kind,value=val,claim_ids=cids,from_claims=cids)
    if members:d['members']=members
    if basis:d['basis']=basis;d['computed_by']=by
    A.append(d)
for p in("Two columns","two columns"): q(p,"slide-04.html",F['columns']['value'],'c27','two columns merged')
m("19,997 research PDFs","slide-05.html",F['pdfs']['value'],['c30'],basis="the study's own sample size, printed 19997 in the quote",by="compute.py pdfs, read from c30"); q("six accessibility tests","slide-05.html",F['criteria']['value'],'c31','six criteria')
q("95 percent used labels","slide-06.html",95,'c36','95% of these papers')
q('three ways','slide-07.html',3,'c24','three output options')
m("four bare rows","slide-08.html",F['months_left']['value'],['c14'],basis="whole calendar months from December 29th, 2026 to April 2027",by="compute.py months_left, from c14")
q("28 academic librarians","slide-09.html",28,'c11','28 academic librarians')
m("19,997 scholarly PDFs","caption.txt",F['pdfs']['value'],['c30'],basis="the study's own sample size, printed 19997 in the quote",by="compute.py pdfs, read from c30"); q("six accessibility criteria","caption.txt",F['criteria']['value'],'c31','six criteria')
m("three official records","first_comment.txt",3,['c1','c19','c29'],['UT News (c1)','UT Enterprise Technology (c19)','Kumar and Wang on arXiv (c29)'])
json.dump(dict(date='2026-12-29',aggregates=A),open('out/2026-12-29/aggregates.json','w'),indent=1)
