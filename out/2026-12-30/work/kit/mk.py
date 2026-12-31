T='''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="@@ASSETS@@/fonts/fonts.css"></head><body>
<canvas id="art" width="2160" height="2700"></canvas><div class="tx-site" id="site">texasaidocket.com</div>
<h1 class="hook" id="hook" style="left:80px;top:140px;width:900px">Kit test %s</h1><p class="dek" id="dek" data-follow="16" style="left:80px;width:700px">A flat test shot.</p>
<script src="@@ASSETS@@/js/noise.js"></script><script src="@@ASSETS@@/js/txtype.js"></script><script src="@@ASSETS@@/js/txcolor.js"></script><script src="@@ASSETS@@/js/txpost.js"></script><script src="@@ASSETS@@/js/txdeck.js"></script><script src="@@ASSETS@@/js/txlook.js"></script><script src="@@ASSETS@@/js/deck/2026-12-30-earlysteam-bespoke.js"></script><script src="@@ASSETS@@/js/txlayout.js"></script>
<script type="module">
import * as THREE from '@@ASSETS@@/js/three.module.min.js';import { init } from '@@ASSETS@@/js/txthree.js';import { initKit } from '@@ASSETS@@/js/txkit.js';
window.renderReady=(async()=>{const { TXT, K, gl, W } = await CH.boot(THREE, init, initKit, { kicker:'Test', counter:'01 / 09', src:'c1' });
const fov=%s, from=%s, look=%s;
const R=CH.stage(TXT,gl,W,{fov,near:0.1,far:3000});TXT.frame(R,{fov,from,look});
%s
CH.rig(TXT,R,W,%s,look);
const shot=await TXT.snapshot(R,{stage:false});const cx=CH.develop(shot,gl);CH.seat(cx,{sel:'.hook, .dek'});TXDECK.finish(cx);return true;})();
</script></body></html>'''
A=[('drums',30,[0,14,78],[0,17,0],"TXT.studio(R,Object.assign(CH.studioOpts(),{w:120,d:90,h:70,radius:14}));CH.put(K.make('coke_drum',{cut:true})).position.set(-6.5,0,0);CH.put(K.make('coke_drum',{})).position.set(6.5,0,0);const s=CH.put(K.make('score_lamps',{right:3,of:4,w:9}));s.position.set(0,0,12);",60),
('valve',30,[1.1,1.5,2.4],[0,0.75,0],"TXT.studio(R,CH.studioOpts());CH.put(K.make('gate_valve',{}),true);",5),
('flare',45,[10,1.5,70],[0,30,0],"TXT.sky(R,W);TXT.ground(R,{surface:'grass'});CH.put(K.make('flare_stack',{}));const q=CH.put(K.make('refinery_skyline',{}));q.position.z=-300;",120),
('pipe',35,[10,14,14],[0,0.5,0],"TXT.sky(R,W);TXT.ground(R,{surface:'grass'});CH.put(K.make('jacketed_pipe',{points:[[-8,1,4],[-3,1,4],[-3,1,-3],[3,1,-3],[3,1,4],[9,1,4]],r:0.35,wrap:[0.5,0.8]}));",30)]
for i,(n,f,a,b,c,s) in enumerate(A,1): open(f'out/2026-12-30/work/kit/slides/slide-0{i}.html','w').write(T%(n,f,a,b,c,s))
