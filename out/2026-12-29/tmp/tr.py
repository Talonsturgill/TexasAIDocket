import json,sys
d=json.load(open(sys.argv[1]))
for k in('tone','concept','accent','continuity_devices','the_one_image'): print(k,':',json.dumps(d.get(k))[:600])
for f in d['frames']: print(f['slide'],'|',f.get('beat'),'|',(f.get('picture') or f.get('subject'))[:750],'| CAM',str(f.get('camera'))[:160],'| FIG',str(f.get('figure') or f.get('figure_and_drawn_parameter'))[:200],'| H:',f.get('headline') or f.get('draft_headline'),'| D:',str(f.get('dek') or f.get('draft_dek'))[:400]);print()
