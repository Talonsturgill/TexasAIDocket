import sys,re
n=int(sys.argv[1]);r=[int(x) for x in sys.argv[2:6]]
L=open('out/2026-12-22/storyboard.md').read().split('\n');cur=None;i=0
while i<len(L):
    m=re.match(r"slide: (\d)$",L[i])
    if m: cur=int(m.group(1))
    if cur==n and L[i]=='  rect:':
        for k in range(4): L[i+1+k]='  - %d'%r[k]
        break
    i+=1
open('out/2026-12-22/storyboard.md','w').write('\n'.join(L))
