import sys,re,html
s=sys.stdin.read()
s=re.sub(r'<(script|style|svg|nav|footer)\b.*?</\1>','',s,flags=re.S)
P=re.findall(r'<(?:p|h1|h2|h3|li|time|figcaption)\b[^>]*>(.*?)</(?:p|h1|h2|h3|li|time|figcaption)>',s,re.S)
for p in P:
  t=html.unescape(re.sub(r'<[^>]+>','',p)).strip()
  if len(t)>40: print(t)
