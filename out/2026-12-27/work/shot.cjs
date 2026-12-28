const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const go=async(u,w,h,o,full)=>{const p=await b.newPage({viewport:{width:w,height:h}});await p.goto('file:///home/user/TexasAIDocket/docs/'+u);await p.waitForTimeout(800);
 const bad=await p.evaluate(()=>{document.querySelectorAll('img').forEach(i=>i.loading='eager');return new Promise(r=>setTimeout(()=>r([document.images.length,[...document.images].filter(i=>!i.complete||!i.naturalWidth).map(i=>i.src)]),2500))});console.log(u,w,JSON.stringify(bad).slice(0,400));
 await p.screenshot({path:'out/2026-12-27/work/'+o,fullPage:!!full});await p.close();};
await go('index.html',1280,900,'p1.png');await go('articles/2026-12-27/index.html',1280,1600,'p2.png');await go('articles/2026-12-27/index.html',390,844,'p3.png');await b.close();})();
