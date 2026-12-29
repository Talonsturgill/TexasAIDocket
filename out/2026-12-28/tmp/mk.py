import sys,os,json
D='out/2026-12-28/work/kit/slides'; os.makedirs(D,exist_ok=True)
scenes={
 1:("K.make('street_sweeper')","[4.8,1.9,9.8]","[0,1.25,0.6]",36,"studio(9)",6),
 2:("K.make('wrong_way_sign')","[1.0,1.7,3.0]","[0.1,1.75,0]",34,"studio(3)",3),
 3:("K.make('ramp_detector')","[1.5,3.4,2.6]","[0,3.6,0]",36,"studio(4)",4),
 4:("K.make('patrol_car')","[4.4,1.3,6]","[0,0.7,0]",32,"studio(7)",5),
 5:("K.make('bicycle')","[2.3,0.9,1.9]","[0,0.52,0]",34,"studio(2)",2),
 6:("K.make('grackle',{headYaw:0.5})","[0.5,0.2,0.5]","[0,0.13,0]",32,"studio(0.5)",0.5),
 7:("(()=>{const c=K.make('wall_clock',{hour:2,minute:0});c.position.y=0.3;return c})()","[0.2,0.35,0.9]","[0,0.3,0]",34,"studio(0.6)",0.6),
 8:("(()=>{const g=new THREE.Group();g.add(K.make('lineup_wall'));const c=K.make('bicycle');c.position.set(1,0,1);g.add(c);return g})()","[2,1.5,9]","[0,1.6,0]",36,"studio(16)",10),
 9:("K.make('index_drawer',{count:97})","[0.45,0.42,0.62]","[0,0.04,0.02]",28,"studio(0.6)",0.5)}
for n,(mk,fr,lk,fov,st,size) in scenes.items():
    k=float(st[7:-1])
    open(f'{D}/slide-0{n}.html','w').write(f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="@@ASSETS@@/fonts/fonts.css"></head><body>
<canvas id="art" width="2160" height="2700"></canvas><div class="tx-site" id="site">texasaidocket.com</div>
<h1 class="hook" id="hook">Kit test {n}</h1>
<script>window.FIG={{}};</script>
'''+''.join(f'<script src="@@ASSETS@@/js/{j}.js"></script>\n' for j in ['noise','txtype','txcolor','txpost','txdeck','txlook','deck/2026-12-28-rampwatch-bespoke','txlayout'])+f'''<script type="module">
import * as THREE from '@@ASSETS@@/js/three.module.min.js';
import {{ init }} from '@@ASSETS@@/js/txthree.js';
import {{ initKit }} from '@@ASSETS@@/js/txkit.js';
window.renderReady=(async()=>{{
 const {{TXT,K,gl,W}}=await CH.boot(THREE,init(THREE),initKit,{{kicker:"Kit",counter:"0{n} / 09",src:"c1",fit:{{min:80,max:90,maxLines:2}}}});
 const R=CH.stage(TXT,gl,W,{{fov:{fov},near:0.01,far:600}}); TXT.frame(R,{{fov:{fov},from:{fr},look:{lk}}});
 TXT.studio(R,Object.assign(CH.studioOpts(),{{w:{k*6},d:{k*5},h:{k*2.6},radius:{k*0.5}}}));
 TXT.deckRig(R,CH.rigSpec(W,{size*1.6},4096),Object.assign(CH.rigOpts([0,{size*0.15},0],{{distance:{size*5},shadowFar:{size*14},normalBias:{size*0.0008}}}),{{light:{{az:-48,el:34}}}}));
 const o={mk}; TXT.add(R,o); 
 const shot=await TXT.snapshot(R,{{stage:false}}); const dbg=document.title=JSON.stringify(CH._dbg||0),cx=CH.develop(shot,gl); CH.seat(cx,{{sel:'.hook'}}); TXDECK.finish(cx);
}})();
</script></body></html>''')
