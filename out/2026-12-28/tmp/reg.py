import re,urllib.request,urllib.parse
from pathlib import Path
UA='TexasAIDocket/1.0 (+https://texasaidocket.com)'
def g(u): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=60).read()
base='https://www.sos.texas.gov/sites/default/files/register/issue-0b49d938-2026-12-25/pdf/1225/'
import subprocess
for n in ['1225prop','1225adop','1225ia']:
    p=Path('out/2026-12-28/tmp/src')/(n+'.pdf'); p.write_bytes(g(base+n+'.pdf'))
    t=subprocess.run(['pdftotext','-layout',str(p),'-'],capture_output=True,text=True).stdout
    p.with_suffix('.txt').write_text(t)
    print(n,len(t))
    for m in re.finditer(r'(?i)artificial intelligence|machine learning|data center|large load|automated decision|\bAI\b|algorithm|autonomous',t):
        print('  ',re.sub(r'\s+',' ',t[max(0,m.start()-90):m.end()+110]))
