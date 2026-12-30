import sys, importlib.util, pathlib
from playwright.sync_api import sync_playwright
spec=importlib.util.spec_from_file_location('r','/home/user/TexasAIDocket/.claude/skills/carousel-engine/render.py'); r=importlib.util.module_from_spec(spec); spec.loader.exec_module(r)
src=pathlib.Path(sys.argv[1]); out=pathlib.Path('/home/user/TexasAIDocket/out/2026-12-29/work/bis02/dbg')
html=src.read_text().replace('@@ASSETS@@', r.ASSETS_DIR.as_uri()); dst=out/src.name; dst.write_text(html)
js=open(sys.argv[2]).read()
with sync_playwright() as p:
    b=r.launch_chromium(p); pg=b.new_page(viewport={'width':1080,'height':1350})
    pg.on('console', lambda m: print('C:', m.text[:300]) if 'KIT' not in m.text else None)
    pg.on('pageerror', lambda e: print('E:', e))
    pg.goto(dst.as_uri(), wait_until='load', timeout=90000)
    pg.evaluate("() => window.renderReady")
    res=pg.evaluate(js)
    if len(sys.argv)>3: open(sys.argv[3],"w").write(res)
    else: print(res)
    b.close()
