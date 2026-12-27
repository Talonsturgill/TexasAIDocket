import re,os,json,shutil,glob
O='out/2026-12-26';B='runs/carousel/2026-12-26/briefs'
L=open(f'{O}/plan.py').read().split('\n')
a=next(i for i,l in enumerate(L) if l.startswith('dict(n=7')); b=next(i for i,l in enumerate(L) if l.startswith('dict(n=8')); c=next(i for i,l in enumerate(L) if l.startswith('dict(n=9'))
A=L[a:b];BB=L[b:c]; A[0]=A[0].replace('n=7','n=8',1);BB[0]=BB[0].replace('n=8','n=7',1)
s='\n'.join(L[:a]+BB+A+L[c:]).replace('(1,6,7,9)','(1,6,8,9)')
s=re.sub(r"(dict\(n=1,.*?)c='c1 c16'",r"\1c='c1 c16 c30'",s); s=re.sub(r"(dict\(n=2,.*?)c='c16'",r"\1c='c16 c30'",s)
open(f'{O}/plan.py','w').write(s)
def swp(p,q):
    if os.path.exists(p) and os.path.exists(q): os.rename(p,p+'.t');os.rename(q,p);os.rename(p+'.t',q)
    else: print('missing',p,q)
swp(f'{O}/slides/slide-07.html',f'{O}/slides/slide-08.html'); swp(f'{B}/slide-07.concepts.md',f'{B}/slide-08.concepts.md')
swp(f'{O}/work/notes-07.md',f'{O}/work/notes-08.md'); swp(f'{O}/work/render-07',f'{O}/work/render-08'); swp(f'{O}/critiques/r1-slide-07.json',f'{O}/critiques/r1-slide-08.json')
for n in (7,8):
    p=f'{O}/slides/slide-0{n}.html';t=open(p).read();o=15-n
    t=t.replace(f'frame {o} of 9',f'frame {n} of 9').replace(f'"0{o} / 09"',f'"0{n} / 09"');open(p,'w').write(t)
    for r in (f'{O}/critiques/r1-slide-0{n}.json',):
        d=json.load(open(r)); 
        for k in ('slide','n'): 
            if k in d: d[k]=n if isinstance(d[k],int) else f'0{n}'
        d['_note']=f'written when this frame was number {o}, before the order swap'; json.dump(d,open(r,'w'),indent=1)
    for f in glob.glob(f'{O}/work/render-0{n}/*-0{o}.png'): os.rename(f,f.replace(f'-0{o}.png',f'-0{n}.png'))
    if os.path.exists(f'{O}/work/render-0{n}/.looks-0{o}'): os.rename(f'{O}/work/render-0{n}/.looks-0{o}',f'{O}/work/render-0{n}/.looks-0{n}')
d=json.load(open(f'{O}/copy.json'));S=d['slides'];x,y=S['S7'],S['S8']
for z,n in ((y,7),(x,8)): z.update(n=n,counter=f'0{n} / 09',file=f'slide-0{n}.html')
S['S7'],S['S8']=y,x;json.dump(d,open(f'{O}/copy.json','w'),indent=1,ensure_ascii=False)
t=open(f'{O}/agg.py').read().replace('"slide-07.html"','"slide-08.html"');open(f'{O}/agg.py','w').write(t)
g=open(f'{O}/critiques/gates.md').read()
g=re.sub(r'- slide-07: .*',"- slide-08 (the beach gate, numbered 7 in flow.json and in its critique): the bottom third is empty sand. Either fill it with evidence (tracks, an open padlock, wrack) or seat the type there, centred.",g)
g+="- slide-07 (the mailbox, numbered 8 in flow.json and in its critique): the order changed so it follows the 26 payments.\n- EVERY FRAME: flow.json and the r1 critiques were written before frames 7 and 8 swapped. In them 7 is the gate and 8 is the mailbox. The deck now runs 6 payments, 7 mailbox, 8 gate, 9 hanging pile.\n- slide-06: brighter sea at the horizon and the text wash must not swallow the last ten pilings.\n"
open(f'{O}/critiques/gates.md','w').write(g)
