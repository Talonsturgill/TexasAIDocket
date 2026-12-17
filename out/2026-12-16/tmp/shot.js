const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});
await p.goto('file://'+process.cwd()+'/docs/articles/2026-12-16/index.html');await p.waitForTimeout(800);
const n=await p.$$eval('img',im=>im.filter(i=>i.complete&&i.naturalWidth>0).length);const t=await p.$$eval('img',im=>im.length);
console.log('imgs ok',n,'of',t);await p.screenshot({path:'out/2026-12-16/tmp/article-phone.png'});await b.close();})();
