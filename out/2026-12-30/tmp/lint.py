import sys,re
sys.path[:0]=['scripts/site','scripts/carousel']
import house_style_check as h
t=open(sys.argv[1]).read()
o=h.our_prose(t)
for m in re.finditer(r"\bI\b|\band,",o): print(repr(o[max(0,m.start()-150):m.end()+80]))
for s in re.split(r'(?<=[.?!])\s+|\n+',o):
    if s.count(',')>=1 and len(s.split())>3: print(s.count(','),'|',s.strip()[:300])
