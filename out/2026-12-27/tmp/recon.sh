IFS=' ' read -r j ed p s w <<< "$1"
r=$(timeout 30 python3 scripts/upload_post_rest.py read status --query job_id=$j 2>/dev/null | python3 -c "
import json,sys
try:
  r=json.load(sys.stdin)['response'];x=(r.get('results') or [{}])[0];print(r.get('status'),x.get('success'),x.get('post_url'),(str(x.get('error_message') or ''))[:160])
except Exception as e: print('ERR',e)")
echo "$ed $p $s $w $r"
