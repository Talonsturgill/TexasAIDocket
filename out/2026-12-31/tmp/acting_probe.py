"""Cheap acting estimate: N frame pairs 0.1 s apart, judged by the strict check's own pair test."""
import io, sys, json, time, tempfile
from pathlib import Path
import numpy as np
from PIL import Image
R=Path('/home/user/TexasAIDocket')
for p in ('scripts','scripts/carousel','scripts/shared'): sys.path.insert(0,str(R/p))
import motion_plates as mp, sound_motion_check as sm
render=mp.load_render(); grid=sm.Grid()
end=float(sys.argv[1]); N=int(sys.argv[2]); files=[Path(f) for f in sys.argv[3:]]
ts=[round(0.4+(end-0.7)*i/(N-1),2) for i in range(N)]
with tempfile.TemporaryDirectory(dir=R/'out/2026-12-31/tmp') as tmp, render.sync_playwright() as p:
    b=render.launch_chromium(p)
    for f in files:
        lk=mp.deck_lock(True); lk.__enter__()
        t0=time.time()
        try:
            pg=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=1)
            pg.goto(render.resolve_html(f.resolve(),Path(tmp)).as_uri(),wait_until='load',timeout=90000)
            pg.evaluate("() => document.fonts.ready.then(() => true)")
            pg.evaluate("() => window.renderReady ? Promise.race([window.renderReady,new Promise((_,r)=>setTimeout(()=>r('renderReady timeout'),90000))]):1")
            pg.add_style_tag(content=mp.HIDE)
            pg.evaluate("() => { window.TX_PLATE_RATIO = 1; }")
            def g(t):
                pg.evaluate("(t)=>window.txMotion.frame(t,{words:false})",t)
                im=Image.open(io.BytesIO(pg.screenshot(type='png'))).convert('L').resize((sm.W,sm.H),Image.BICUBIC)
                return np.asarray(im).astype(np.float32)
            k=[]
            for t in ts:
                a=g(t); k.append(sm.classify_pair(a,g(round(t+.1,2)),grid)['kind'])
            pg.evaluate('(t)=>window.txMotion.frame(t,{words:false})',2.15); pg.screenshot(path=str(R/'out/2026-12-31/tmp/rig'/(f.parent.parent.parent.name+'-'+f.stem+'.png')))
            pg.close()
            print(json.dumps({'slide':f.name,'acting':k.count('acting')/len(k),'kinds':dict(zip(map(str,ts),k)),'s':round(time.time()-t0)}),flush=True)
        except Exception as e: print(json.dumps({'slide':f.name,'error':str(e)[:300]}),flush=True)
        lk.__exit__(None,None,None)
    b.close()
