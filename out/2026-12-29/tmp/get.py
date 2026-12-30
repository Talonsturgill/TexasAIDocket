import sys,re,html,subprocess
sys.path[:0]=['scripts/shared','scripts/site']
import fetch_doc,crawl_boundary
u,o=sys.argv[1],sys.argv[2]
r=subprocess.run(['python3','scripts/shared/crawl_boundary.py',u],capture_output=True,text=True)
w=None if r.returncode==0 else r.stdout+r.stderr
w=w or fetch_doc.robots_refusal(u)
if w: print('REFUSED',w); sys.exit(3)
r=subprocess.run(['curl','-sSL','-m','60','-A',fetch_doc.user_agent(),'-w','\n%{http_code}',u],capture_output=True,text=True,errors='replace')
b,_,c=r.stdout.rpartition('\n'); open(o,'w').write(b)
t=re.sub(r'<(script|style)\b.*?</\1>','',b,flags=re.S); t=html.unescape(re.sub(r'<[^>]+>','\n',t)); t=re.sub(r'\n\s*\n+','\n',t)
open(o+'.txt','w').write(t); print(c,len(b),len(t))
