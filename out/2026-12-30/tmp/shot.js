const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const R=process.cwd();
for(const [n,w,h] of [['d',1280,900],['p',390,844]]){const p=await b.newPage({viewport:{width:w,height:h}});
for(const [k,u] of [['front','/'],['art','/articles/2026-12-30/']]){await p.goto('http://127.0.0.1:8765'+u,{waitUntil:'load'});await p.waitForTimeout(1200);await p.screenshot({path:`out/2026-12-30/tmp/${k}-${n}.png`,fullPage:k=='art'});
if(k=='art')console.log(n,JSON.stringify(await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=600){scrollTo(0,y);await new Promise(r=>setTimeout(r,60))}return{h:document.body.scrollHeight,sw:document.documentElement.scrollWidth,imgs:[...document.images].map(i=>[i.src.split('/').pop(),i.naturalWidth])}})));}}
await b.close()})()
