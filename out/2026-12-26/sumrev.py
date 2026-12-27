import re,collections
T=open("out/2026-12-26/reverify.log").read()
sec=None;D=collections.OrderedDict()
lines=T.split("\n");i=0
while i<len(lines):
    l=lines[i]
    if re.match(r"  [A-Z]",l): sec=l.strip()[:60]; print("SEC",sec)
    m=re.match(r"    (tx-\S+)\s+(\S+)$",l)
    if m:
        why=lines[i+1].strip()[:70];url=lines[i+2].strip()[:150]
        D.setdefault((m[1],why.replace("not requested. The crawl boundary refuses it: ","BOUND "),url),[]).append(m[2].split("-")[-1]);i+=2
    i+=1
last=None
for (it,why,url),c in D.items():
    if it!=last: print(it);last=it
    print("   ",",".join(c),"|",why,"|",url)
