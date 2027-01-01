const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const [n,w,h] of [['d',1280,1600],['m',390,1600]]){const p=await b.newPage({viewport:{width:w,height:h}});
for(const [k,u] of [['art','articles/2026-12-31/index.html'],['home','index.html']]){await p.goto('http://127.0.0.1:8977/'+u,{waitUntil:'load'});await p.waitForTimeout(800);await p.screenshot({path:`out/2026-12-31/tmp/pg_${k}_${n}.png`});}}
await b.close()})()
