import sys,re,html
s=open(sys.argv[1],encoding='utf8',errors='replace').read()
s=re.sub(r'(?is)<(script|style|nav|header|footer|svg).*?</\1>',' ',s)
s=re.sub(r'(?i)</(p|div|li|h\d|tr)>|<br[^>]*>','\n',s); s=html.unescape(re.sub(r'<[^>]+>',' ',s))
print(re.sub(r'\n\s*\n+','\n',re.sub(r'[ \t\xa0]+',' ',s)))
