import re,html,sys
t=sys.stdin.read(); t=re.sub(r'(?s)<(script|style).*?</\1>',' ',t); print(re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',t))))
